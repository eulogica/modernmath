(sec-grothendieck-categories)=
# Grothendieck categories

A Grothendieck category is an abelian category with small colimits and a generator in which filtered colimits are exact. Categories of modules and categories of sheaves of abelian groups are examples. In such a category every object is a subobject of an injective object, in a functorial way, and every object has an injective envelope. Moreover all small limits exist, and every functor that preserves colimits has a right adjoint.

This page contains the following statements.

* {prf:ref}`thm-basic-properties-of-grothendieck-categories` and {prf:ref}`cor-adjoints-between-grothendieck-categories` are about subobjects, limits, and adjoint functors.
* {prf:ref}`thm-constructions-of-grothendieck-categories` shows that categories of functors, modules, and sheaves are Grothendieck categories, and {prf:ref}`thm-ind-objects-of-an-abelian-category` treats the ind-objects of an abelian category.
* {prf:ref}`thm-morphisms-into-kappa-filtered-colimits` is about morphisms into $\kappa$-filtered colimits.
* {prf:ref}`thm-baer-criterion-in-grothendieck-categories` is Baer's criterion for injective objects. It is used in {prf:ref}`thm-functorial-injective-embeddings` on functorial embeddings into injective objects, which has {prf:ref}`cor-injective-coseparator` on coseparators and derived functors.
* {prf:ref}`def-essential-extension` and {prf:ref}`thm-injective-envelopes` are about injective envelopes.
* {prf:ref}`ex-grothendieck-categories` contains examples and counterexamples.

Throughout, $\mathcal A$ is a Grothendieck category ({prf:ref}`def-grothendieck-axioms`) with a generator $G$. So for every object $X$ and every subobject $U\neq X$ there is a morphism $G\to X$ that does not factor through $U$. All categories are locally small. Subobjects are denoted as on [](#sec-exact-colimits), and we use the equivalent forms of the axiom AB 5) in {prf:ref}`thm-equivalent-forms-of-ab5`. An object $I$ is injective ({prf:ref}`def-projective-injective`) if every morphism $U\to I$ from a subobject $U$ of an object $X$ extends to $X$. This means that the functor $\mathcal A(-,I)$ is exact.

## Subobjects, limits, and adjoint functors

:::{prf:theorem} Basic properties of Grothendieck categories
:label: thm-basic-properties-of-grothendieck-categories

Let $\mathcal A$ be a Grothendieck category with a generator $G$.

1. The generator $G$ is a separator. For every object $X$ the morphism $\coprod_{g\in\mathcal A(G,X)}G\to X$ with the components $g$ is an epimorphism.
1. The subobjects of an object $X$ form a set. A subobject $U$ is determined by the set of the morphisms $G\to X$ that factor through $U$.
1. All small limits exist in $\mathcal A$. In particular, $\mathcal A$ satisfies AB 3*).
1. Small coproducts in $\mathcal A$ are exact.
1. A category that is equivalent to $\mathcal A$ is a Grothendieck category.

:::

:::{prf:proof}
(1) Let $f\colon X\to Y$ be a nonzero morphism. Its kernel is different from $X$. So there is a morphism $g\colon G\to X$ that does not factor through the kernel, and $fg\neq0$. The image of the morphism from the coproduct is a subobject of $X$ through which all morphisms $G\to X$ factor, and so it is $X$.

(2) Let $U$ and $V$ be subobjects of $X$ through which the same morphisms from $G$ factor. Every morphism $G\to U$ factors through $U\cap V$. So $U\cap V=U$, and in the same way $U\cap V=V$. So the subobjects of $X$ correspond to certain subsets of the set $\mathcal A(G,X)$.

(3) Let $I$ be a set. The category $\mathcal A^I$ has small colimits. The diagonal functor $\mathcal A\to\mathcal A^I$ preserves them. By {prf:ref}`thm-special-adjoint-functor` for the opposite categories, it has a right adjoint, which is the product. The assumptions of the theorem hold because $\mathcal A$ has small colimits and a separator, and because the quotient objects of an object form a set, by (2) and {prf:ref}`thm-subobjects-and-quotient-objects`. As $\mathcal A$ also has kernels, it has all small limits.

(4) This is {prf:ref}`thm-ab5-implies-ab4`.

(5) The addition of morphisms is transported along the equivalence, and so the category is additive. By {prf:ref}`thm-transfer-of-abelian-categories`(3) it is abelian, and an equivalence preserves colimits, exactness, and generators.
:::

:::{prf:corollary} Adjoint functors and representable functors
:label: cor-adjoints-between-grothendieck-categories

Let $\mathcal A$ be a Grothendieck category.

1. A functor from $\mathcal A$ to a locally small category has a right adjoint if and only if it preserves small colimits.
1. A functor $\mathcal A^{\mathrm{op}}\to\mathbf{Set}$ is representable if and only if it maps small colimits in $\mathcal A$ to limits of sets.

:::

:::{prf:proof}
(1) A left adjoint preserves colimits. The converse is {prf:ref}`thm-special-adjoint-functor` for the opposite categories, whose assumptions hold by {prf:ref}`thm-basic-properties-of-grothendieck-categories`.

(2) Representable functors have this property. Conversely, regard the given functor $F$ as a functor $\mathcal A\to\mathbf{Set}^{\mathrm{op}}$ that preserves small colimits. By (1) it has a right adjoint $R$. Then

$$
F(X)\cong\mathbf{Set}(\{*\},F(X))=\mathbf{Set}^{\mathrm{op}}(F(X),\{*\})\cong\mathcal A(X,R\{*\}).
$$

:::

## Constructions

:::{prf:theorem} Categories of functors, modules, and sheaves
:label: thm-constructions-of-grothendieck-categories

Let $\mathcal A$ be a Grothendieck category with a generator $G$.

1. For every small category $\mathcal J$ the category of functors $\mathcal J\to\mathcal A$ is a Grothendieck category.
1. A full reflective subcategory $\mathcal D$ of $\mathcal A$ whose reflector $L$ preserves kernels is a Grothendieck category, and $L(G)$ is a generator of it.
1. For every small $k$-linear category $\mathcal C$, where $k$ is a commutative ring, the category of modules over $\mathcal C$ is a Grothendieck category. The direct sum of the representable modules is a generator. In particular, the categories of left and of right modules over a ring are Grothendieck categories.
1. For every small category with a Grothendieck topology, the category of sheaves of abelian groups is a Grothendieck category.

:::

:::{prf:proof}
(1) The category is abelian by {prf:ref}`thm-categories-of-functors-are-abelian`, small colimits are formed at every object of $\mathcal J$, and filtered colimits are exact by {prf:ref}`thm-exact-colimits-in-functor-and-sheaf-categories`. For an object $j$ of $\mathcal J$ let $G_j$ be the functor $i\mapsto\coprod_{u\in\mathcal J(j,i)}G$. A natural transformation $G_j\to F$ is the same thing as a morphism $G\to F(j)$, which is the component of the transformation at $j$, restricted to the summand of $1_j$. Let $F'$ be a subfunctor of $F$ with $F'\neq F$. There are an object $j$ with $F'(j)\neq F(j)$ and a morphism $G\to F(j)$ that does not factor through $F'(j)$. The corresponding transformation $G_j\to F$ does not factor through $F'$. So $\coprod_jG_j$ is a generator.

(2) The category $\mathcal D$ is abelian by {prf:ref}`thm-transfer-of-abelian-categories`, it has small colimits, and filtered colimits are exact by {prf:ref}`thm-exact-colimits-in-functor-and-sheaf-categories`(2). Let $U$ be a subobject in $\mathcal D$ of an object $X$ of $\mathcal D$ with $U\neq X$. The inclusion functor $\mathcal D\to\mathcal A$ preserves limits, and so $U$ is a subobject of $X$ in $\mathcal A$ and different from $X$. There is a morphism $G\to X$ that does not factor through $U$. The corresponding morphism $L(G)\to X$ does not factor through $U$.

(3) Kernels, cokernels, and colimits of modules are formed at every object of $\mathcal C$ ({prf:ref}`thm-category-of-modules-over-a-linear-category`). Filtered colimits of $k$-modules are exact. By the Yoneda lemma a morphism $h_X\to M$ is an element of $M(X)$. So the argument for the generator is the same as in (1).

(4) This follows from (1) and (2), because the sheaves form a full reflective subcategory of the category of presheaves, and the reflector preserves kernels.
:::

:::{prf:theorem} Ind-objects of an abelian category
:label: thm-ind-objects-of-an-abelian-category

Let $\mathcal C$ be a small abelian category. The category $\mathrm{Ind}(\mathcal C)$ is a Grothendieck category. The Yoneda functor $y\colon\mathcal C\to\mathrm{Ind}(\mathcal C)$ is full, faithful, and exact, and the set of the objects $yC$ is separating. The category $\mathrm{Ind}(\mathcal C)$ is equivalent to the category of the left exact additive functors $\mathcal C^{\mathrm{op}}\to\mathbf{Ab}$.
:::

:::{prf:proof}
By {prf:ref}`thm-ind-limits` and {prf:ref}`thm-ind-colimits` the category $\mathrm{Ind}(\mathcal C)$ has finite limits and small colimits, $y$ preserves finite limits and finite colimits, and small filtered colimits commute with finite limits. So $y0$ is a zero object. Let $P=\mathrm{colim}_iyC_i$ and $Q=\mathrm{colim}_jyD_j$ be filtered colimits. The morphism $P\sqcup Q\to P\times Q$ is the colimit of the isomorphisms $y(C_i\oplus D_j)\to yC_i\times yD_j$, because finite products commute with filtered colimits. So it is an isomorphism, and $\mathrm{Ind}(\mathcal C)$ is semiadditive. In the same way, the endomorphism of $P\oplus P$ with the matrix $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ is a filtered colimit of isomorphisms. So the category is additive by {prf:ref}`thm-addition-from-biproducts`.

Let $f\colon P\to Q$ be a morphism. By {prf:ref}`lem-ind-parallel-morphisms` it is the colimit of morphisms $y\varphi_k$ over a small filtered category, for a natural family of morphisms $\varphi_k\colon C_k\to D_k$ of $\mathcal C$. Because filtered colimits commute with kernels and cokernels, and $y$ preserves them, the canonical morphism $\mathrm{coim}(f)\to\mathrm{im}(f)$ is the colimit of the morphisms $y\bar\varphi_k$. These are isomorphisms. So $\mathrm{Ind}(\mathcal C)$ is abelian. Filtered colimits are exact, because they commute with kernels.

If $u\neq v$ are morphisms $P\to Q$ of ind-objects, then there is a morphism $yC\to P$ that is an element $a\in P(C)$ with $u(a)\neq v(a)$. So the objects $yC$ form a separating set, and the coproduct of all $yC$ is a separator. A separator is a generator in an abelian category. Indeed, if $U\neq X$ is a subobject, then there is a morphism from the separator to $X$ whose composite with the nonzero morphism $X\to X/U$ is not zero.

By {prf:ref}`thm-ind-left-exact` the ind-objects are the functors $\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ that map finite colimits in $\mathcal C$ to limits. Such a functor $F$ preserves finite products, so it maps the commutative group object $C$ of $\mathcal C^{\mathrm{op}}$ to a commutative group. This makes $F$ an additive functor to $\mathbf{Ab}$, and natural transformations become homomorphisms. A functor to $\mathbf{Ab}$ is left exact if and only if its composite with $\mathbf{Ab}\to\mathbf{Set}$ preserves finite limits. This gives the last assertion.
:::

## Injective objects

A small category $\mathcal J$ is *$\kappa$-filtered*, for a regular cardinal $\kappa$, if every diagram in $\mathcal J$ with fewer than $\kappa$ morphisms has a cocone ({prf:ref}`def-kappa-filtered`). An example is a regular cardinal $\kappa$ with its order.

:::{prf:theorem} Morphisms into $\kappa$-filtered colimits
:label: thm-morphisms-into-kappa-filtered-colimits

Let $X$ be an object of $\mathcal A$, and let $\kappa$ be a regular cardinal that is larger than the number of subobjects of $X$. Let $\mathcal J$ be a small $\kappa$-filtered category and $F\colon\mathcal J\to\mathcal A$ a functor.

1. The map $\mathrm{colim}_j\,\mathcal A(X,F(j))\to\mathcal A(X,\mathrm{colim}\,F)$ is injective.
1. If all morphisms $F(u)$ are monomorphisms, then this map is bijective.

:::

:::{prf:proof}
(1) Let $x\colon X\to F(j)$ be a morphism whose composite with $\iota_j\colon F(j)\to\mathrm{colim}\,F$ is zero. By {prf:ref}`thm-kernels-of-morphisms-into-filtered-colimits` $X$ is the union of the subobjects $x^{-1}(\ker F(u))=\ker(F(u)x)$, for the morphisms $u$ with source $j$. There are fewer than $\kappa$ different subobjects among them. We choose a morphism $u$ for each of them. Because $\mathcal J$ is $\kappa$-filtered, there is a morphism $v$ with source $j$ that factors through all chosen morphisms. So $\ker(F(v)x)$ contains all these subobjects. Hence it is $X$, and $F(v)x=0$.

(2) By {prf:ref}`thm-kernels-of-morphisms-into-filtered-colimits`(2) the objects $F(j)$ are subobjects of $L=\mathrm{colim}\,F$ with the union $L$. Let $x\colon X\to L$. Then $X$ is the union of the subobjects $x^{-1}(F(j))$. As before, there is an object $j$ for which $x^{-1}(F(j))$ contains all the others. So it is $X$, and $x$ factors through $F(j)$.
:::

:::{prf:theorem} Baer's criterion
:label: thm-baer-criterion-in-grothendieck-categories

Let $G$ be a generator of $\mathcal A$. An object $I$ of $\mathcal A$ is injective if and only if for every subobject $U$ of $G$ every morphism $U\to I$ extends to a morphism $G\to I$.
:::

:::{prf:proof}
An injective object has the stated property. Conversely, suppose that $I$ has the property. Let $U$ be a subobject of $X$ and let $f\colon U\to I$ be a morphism. The pairs $(V,g)$ of a subobject $V$ of $X$ with $U\le V$ and an extension $g\colon V\to I$ of $f$ are ordered by extension. A chain $(V_i,g_i)$ of such pairs has an upper bound, because $\sum_iV_i=\mathrm{colim}_iV_i$ by {prf:ref}`thm-equivalent-forms-of-ab5`(2). By Zorn's lemma there is a maximal pair $(V,g)$.

Suppose that $V\neq X$. There is a morphism $h\colon G\to X$ that does not factor through $V$. Let $W=h^{-1}(V)$ and let $h'\colon W\to V$ be the restriction of $h$. By assumption the morphism $gh'\colon W\to I$ extends to a morphism $e\colon G\to I$. The object $V'=V+h(G)$ is the cokernel of the morphism $W\to V\oplus G$ with the components $h'$ and $-1$, where $-1$ stands for the negative of the inclusion, because $W$ is the pullback of $V\to X$ and $h$. So $g$ and $e$ define a morphism $V'\to I$ that extends $g$. This contradicts the maximality, because $V'\neq V$. So $V=X$.
:::

The following theorem is a functorial form of {prf:ref}`thm-grothendieck-injectives`.

:::{prf:theorem} Functorial injective embeddings
:label: thm-functorial-injective-embeddings

Let $\mathcal A$ be a Grothendieck category. There are a functor $E\colon\mathcal A\to\mathcal A$ and a natural transformation $\eta\colon1\to E$ such that, for every object $X$ of $\mathcal A$, the object $E(X)$ is injective and $\eta_X\colon X\to E(X)$ is a monomorphism.
:::

:::{prf:proof}
Let $G$ be a generator, and let $\kappa$ be a regular cardinal that is larger than the number of subobjects of $G$. So $\kappa$ is also larger than the number of subobjects of every subobject $U$ of $G$. For an object $X$ let $S(X)$ be the set of the pairs $(U,f)$ of a subobject $U$ of $G$ and a morphism $f\colon U\to X$. We define $M(X)$ as the pushout

$$
\begin{array}{ccc}
\coprod_{(U,f)\in S(X)}U&\longrightarrow&X\\
\downarrow&&\downarrow\\
\coprod_{(U,f)\in S(X)}G&\longrightarrow&M(X)
\end{array}
$$

in which the upper morphism has the components $f$, and the morphism on the left is the coproduct of the inclusions. The morphism on the left is a monomorphism by {prf:ref}`thm-ab5-implies-ab4`, and so $X\to M(X)$ is a monomorphism by {prf:ref}`thm-abelian-properties`(5). A morphism $x\colon X\to Y$ gives a map $S(X)\to S(Y)$ with $(U,f)\mapsto(U,xf)$, and so $M$ is a functor and $X\to M(X)$ is a natural transformation. By construction every morphism $U\to X$ from a subobject $U$ of $G$ extends to a morphism $G\to M(X)$.

We define functors $M_\alpha$ for the ordinals $\alpha\le\kappa$ by $M_0(X)=X$, $M_{\alpha+1}(X)=M(M_\alpha(X))$, and $M_\alpha(X)=\mathrm{colim}_{\beta<\alpha}M_\beta(X)$ for limit ordinals $\alpha$. By induction and {prf:ref}`thm-kernels-of-morphisms-into-filtered-colimits`(2) all morphisms $M_\beta(X)\to M_\alpha(X)$ for $\beta\le\alpha$ are monomorphisms. Let $E(X)=M_\kappa(X)$. The ordered set $\kappa$ is $\kappa$-filtered, because $\kappa$ is regular. So by {prf:ref}`thm-morphisms-into-kappa-filtered-colimits` every morphism $U\to E(X)$ from a subobject $U$ of $G$ factors through $M_\alpha(X)$ for some $\alpha<\kappa$. Hence it extends to a morphism $G\to M_{\alpha+1}(X)\to E(X)$. By {prf:ref}`thm-baer-criterion-in-grothendieck-categories` the object $E(X)$ is injective.
:::

:::{prf:corollary} Injective coseparators and derived functors
:label: cor-injective-coseparator

Let $\mathcal A$ be a Grothendieck category.

1. The category $\mathcal A$ has an injective object $E$ that is a coseparator. For every nonzero object $X$ there is a nonzero morphism $X\to E$.
1. Every left exact functor from $\mathcal A$ to an abelian category has right derived functors, and the groups $\mathrm{Ext}^n(X,Y)$ are sets for all objects $X$ and $Y$ of $\mathcal A$.

:::

:::{prf:proof}
(1) Let $G$ be a generator. By {prf:ref}`thm-functorial-injective-embeddings` there is a monomorphism from the coproduct $\coprod_UG/U$ over all subobjects $U$ of $G$ to an injective object $E$. Let $f\colon X\to Y$ be a nonzero morphism. There is a morphism $g\colon G\to X$ with $fg\neq0$. The image of $fg$ is a subobject of $Y$ that is isomorphic to $G/U$ for a subobject $U$ of $G$. The nonzero monomorphism $G/U\to E$ extends to a morphism $h\colon Y\to E$, and $hfg\neq0$. So $hf\neq0$.

(2) By {prf:ref}`thm-functorial-injective-embeddings` every object has an injective resolution. So right derived functors exist by {prf:ref}`thm-higher-derived-functors`, and $\mathrm{Ext}^n(X,Y)$ is the cohomology of the complex $\mathcal A(X,I^\bullet)$ for an injective resolution $I^\bullet$ of $Y$, by {prf:ref}`thm-ext-by-resolutions`.
:::

## Injective envelopes

:::{prf:definition} Essential extension and injective envelope
:label: def-essential-extension

Let $X$ be a subobject of an object $Y$ of an abelian category. The object $Y$ is an *essential extension* of $X$ if $U\cap X\neq0$ for every nonzero subobject $U$ of $Y$. An *injective envelope* of $X$ is an essential extension $E$ of $X$ that is an injective object.
:::

If $Y$ is an essential extension of $X$, then a morphism $f\colon Y\to Z$ is a monomorphism as soon as its restriction to $X$ is a monomorphism, because then the kernel of $f$ has zero intersection with $X$.

:::{prf:theorem} Existence and uniqueness of injective envelopes
:label: thm-injective-envelopes

Let $X$ be an object of a Grothendieck category $\mathcal A$.

1. The object $X$ has an injective envelope $E(X)$.
1. Let $E$ and $E'$ be injective envelopes of $X$. There is an isomorphism $E\to E'$ that is the identity on $X$.
1. The object $X$ is injective if and only if every essential extension $Y$ of $X$ is equal to $X$.

:::

:::{prf:proof}
(3) Let $X$ be injective and let $Y$ be an essential extension of $X$. There is a morphism $r\colon Y\to X$ that is the identity on $X$. Its kernel has zero intersection with $X$, and so it is zero. So $r$ is an isomorphism, and $Y=X$. The converse follows from the proof of (1).

(1) Let $X$ be a subobject of an injective object $I$, by {prf:ref}`thm-functorial-injective-embeddings`. Let $(E_i)$ be a chain of subobjects of $I$ that are essential extensions of $X$. If $U$ is a nonzero subobject of $\sum_iE_i$, then $U=\sum_i(U\cap E_i)$ by AB 5). So $U\cap E_i\neq0$ for some $i$, and hence $U\cap X\neq0$. So the union of the chain is an essential extension of $X$. By Zorn's lemma there is a maximal subobject $E$ of $I$ that is an essential extension of $X$.

By AB 5) and Zorn's lemma there is also a maximal subobject $C$ of $I$ with $C\cap E=0$. The morphism $E\to I/C$ is a monomorphism, and $I/C$ is an essential extension of its image. Indeed, a nonzero subobject of $I/C$ is of the form $V/C$ with $C<V$. So $V\cap E\neq0$ by the maximality of $C$, and the image of $V\cap E$ in $I/C$ is not zero. As $I$ is injective, the inclusion $E\to I$ extends to a morphism $h\colon I/C\to I$, and $h$ is a monomorphism, because its restriction to $E$ is one. Its image is an essential extension of $E$, and so it is an essential extension of $X$. It contains $E$. By the maximality of $E$ the image is $E$. So $E\to I/C$ is an isomorphism, and $I=E\oplus C$. A direct summand of an injective object is injective. So $E$ is an injective envelope of $X$. If $X$ has no essential extension except $X$, then $E=X$, and $X$ is injective.

(2) Because $E'$ is injective, there is a morphism $f\colon E\to E'$ that is the identity on $X$. It is a monomorphism, since $E$ is an essential extension of $X$. So $f(E)$ is an injective subobject of $E'$, and $E'$ is an essential extension of $f(E)$, because $f(E)$ contains $X$. By the first part of the proof of (3) $f(E)=E'$.
:::

:::{prf:example} Grothendieck categories
:label: ex-grothendieck-categories

1. In $\mathbf{Ab}$ the group $\mathbb Z$ is a generator, and the injective objects are the divisible groups. The group $\mathbb Q$ is the injective envelope of $\mathbb Z$, since every nonzero subgroup of $\mathbb Q$ contains a nonzero integer. The Prüfer group $\mathbb Z[1/p]/\mathbb Z$ is the injective envelope of $\mathbb Z/p$, and $\mathbb Q/\mathbb Z$ is an injective coseparator.
1. The torsion abelian groups form a Grothendieck category with the generator $\bigoplus_{n\ge1}\mathbb Z/n$. The only projective object is $0$. Indeed, a projective object is a direct summand of a direct sum of finite cyclic groups, and so it is itself a direct sum of cyclic groups of prime power order. But $\mathbb Z/p^k$ is not projective for $k\ge1$, because the epimorphism $\mathbb Z/p^{k+1}\to\mathbb Z/p^k$ does not split.
1. The category $\mathbf{Ab}^{\mathrm{op}}$ satisfies AB 4) and has a generator, by {prf:ref}`cor-injective-coseparator` for $\mathbf{Ab}$. It is not a Grothendieck category, because it does not satisfy AB 5) ({prf:ref}`ex-exact-colimits`).
1. The finitely generated abelian groups form an abelian category with the generator $\mathbb Z$ that is not a Grothendieck category, because it does not have infinite coproducts. Its category of ind-objects is equivalent to $\mathbf{Ab}$. Indeed, every abelian group is the filtered colimit of its finitely generated subgroups. A finitely generated abelian group $A$ is finitely presented, and so $\mathrm{Hom}(A,-)$ preserves filtered colimits.

:::

% history

Grothendieck proved in 1957 that an abelian category with a generator that satisfies AB 5) has enough injective objects, by a construction that repeats a pushout along all subobjects of the generator transfinitely often (Section 1.10 of {cite}`Grothendieck1957`). The paper uses it to define the cohomology of sheaves by derived functors. The Stacks Project gives this construction in a functorial form (Tag 079H of {cite}`StacksProject`).

Gabriel's thesis develops the theory of these categories, under the name of categories with generators and exact inductive limits. It contains injective envelopes, for which it refers to Eckmann and Schopf in the case of modules, the category of left exact functors on a small abelian category, and the theory of quotient categories (Chapitres II and III of {cite}`Gabriel1962`). Freyd's book of 1964 defines a Grothendieck category as a complete, well-powered abelian category with the property AB 5), so that a generator is an additional condition there (Section 5.2, p. 111 of {cite}`Freyd1964`). It proves the existence of injective envelopes with a generator in three ways, and notes that the generator is necessary (Section 6.2, pp. 126–131 of {cite}`Freyd1964`).

% formalisation-note

In Mathlib, Grothendieck categories are in the directory `Mathlib/CategoryTheory/Abelian/GrothendieckCategory`. The definition is by Paul Reichert, and the existence of enough injective objects is by Joël Riou. The proof in Mathlib shows that every monomorphism is a transfinite composite of pushouts of the inclusions of subobjects of the generator, and then it applies the small object argument. The theorem that the ind-objects of a small abelian category form a Grothendieck category is by Markus Himmel. The comparison of ind-objects with left exact functors is stated in Mathlib for functors with values in sets. The links do not cover injective envelopes, and the constructions of {prf:ref}`thm-constructions-of-grothendieck-categories` are there only for sheaves and for modules.
