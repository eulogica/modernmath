(sec-locally-presentable-categories)=
# Locally presentable categories

A category is locally presentable if it has all colimits and if its objects are built, by filtered colimits, from a set of objects that are small in the sense of presentability. For example, the category of groups is locally presentable, because every group is a filtered colimit of finitely presented groups.

Many categories of sets with algebraic structure, all categories of presheaves on small categories, and all categories of sheaves of sets on small sites are locally presentable. The page shows that they are complete, that they are reflective subcategories of categories of presheaves, and that adjoint functors between them are recognised by the colimits and limits that they preserve.

This page contains the following statements.

* {prf:ref}`def-locally-presentable` describes locally presentable and accessible categories.
* {prf:ref}`prop-canonical-presentation` presents each object as a canonical colimit of presentable objects.
* {prf:ref}`thm-presentable-detecting-set` characterises locally presentable categories by detecting sets.
* {prf:ref}`cor-raising-index` changes the regular cardinal and shows that every object is presentable.
* {prf:ref}`thm-locally-presentable-embedding` embeds a locally presentable category in a category of presheaves.
* {prf:ref}`thm-locally-presentable-transfer` transfers local presentability along adjoint functors.
* {prf:ref}`thm-locally-presentable-functor-category` describes categories of functors.
* {prf:ref}`thm-orthogonality-reflective` describes subcategories defined by orthogonality conditions.
* {prf:ref}`thm-locally-presentable-characterisation` characterises locally presentable categories among reflective subcategories of categories of presheaves.
* {prf:ref}`thm-locally-presentable-adjoint` is the adjoint functor theorem for locally presentable categories.
* {prf:ref}`ex-locally-presentable` describes some categories that are locally presentable and some that are not.

In what follows, $\kappa$ is a regular cardinal. The notions of $\kappa$-filtered colimits, $\kappa$-small colimits, $\kappa$-accessible functors, and $\kappa$-presentable objects are those of [](#sec-presentable-objects). For a locally small category $\mathcal C$, let $\mathcal C_\kappa$ be the full subcategory of the $\kappa$-presentable objects.

:::{prf:definition} Locally presentable and accessible categories
:label: def-locally-presentable

A locally small category $\mathcal C$ is *$\kappa$-accessible* if it has all small $\kappa$-filtered colimits and there is a set $\mathcal G$ of $\kappa$-presentable objects such that every object of $\mathcal C$ is the colimit of a small $\kappa$-filtered diagram of objects of $\mathcal G$. It is *locally $\kappa$-presentable* if it is $\kappa$-accessible and cocomplete. A category is *accessible*, or *locally presentable*, if it is
$\kappa$-accessible, or locally $\kappa$-presentable, for some regular cardinal $\kappa$. It is *locally finitely presentable* if it is locally $\aleph_0$-presentable.
:::

:::{prf:proposition} Canonical presentations
:label: prop-canonical-presentation

Let $\mathcal C$ be a $\kappa$-accessible category, with a set $\mathcal G$ as in {prf:ref}`def-locally-presentable`.

1. An object is $\kappa$-presentable if and only if it is a retract of an element of $\mathcal G$. The category $\mathcal C_\kappa$ is equivalent to a small category.
1. If $X$ is the colimit of a small $\kappa$-filtered diagram $(Y_j)_{j\in\mathcal J}$ of $\kappa$-presentable objects with the colimit cone $(\lambda_j)_j$, then the functor $\mathcal J\to\mathcal C_\kappa/X$ with $j\mapsto(Y_j,\lambda_j)$ is final. Here $\mathcal C_\kappa/X$ is the category of the pairs $(K,u)$ of a $\kappa$-presentable object $K$ and a morphism $u\colon K\to X$.
1. For every object $X$ the category $\mathcal C_\kappa/X$ is $\kappa$-filtered, and $X$ is the colimit of the diagram $(K,u)\mapsto K$ on it. So the inclusion $\mathcal C_\kappa\to\mathcal C$ is dense, and $\mathcal G$ is detecting.

:::

:::{prf:proof}
(1) A $\kappa$-presentable object is a retract of an element of $\mathcal G$, and retracts of $\kappa$-presentable objects are $\kappa$-presentable, by {prf:ref}`prop-presentable-closure`. By {prf:ref}`prop-split-idempotent` a retract $K$ of $G$ is determined up to isomorphism by the idempotent $ir$ of $G$, where $i\colon K\to G$ and $r\colon G\to K$ satisfy $ri=1_K$. As $\mathcal C$ is locally small, the elements of $\mathcal G$ have only a set of idempotents. So a set of
objects contains a representative of every isomorphism class of $\mathcal C_\kappa$, and the full subcategory on it is small and equivalent to $\mathcal C_\kappa$.

(2) We verify the two conditions of {prf:ref}`thm-final-functor-filtered`. Let $(K,u)$ be an object of $\mathcal C_\kappa/X$. By {prf:ref}`prop-presentable-factorisation` the morphism $u$ factors as $\lambda_jg$, and $g$ is a morphism from $(K,u)$ to $(Y_j,\lambda_j)$. Two morphisms $g,g'\colon(K,u)\to(Y_j,\lambda_j)$ satisfy $\lambda_jg=u=\lambda_jg'$, so they have the same composite with $Y_j\to Y_k$ for some morphism $j\to k$.

(3) Every object $X$ is the colimit of a diagram as in the second part. So $\mathcal C_\kappa/X$ is $\kappa$-filtered by {prf:ref}`prop-kappa-filtered-constructions`. The morphisms $u$, for $(K,u)$ in $\mathcal C_\kappa/X$, form a cone under the diagram $(K,u)\mapsto K$, whose restriction along the final functor $\mathcal J\to\mathcal C_\kappa/X$ is the colimit cone $(\lambda_j)_j$. By {prf:ref}`thm-final-functor-colimits`, applied after replacing $\mathcal C_\kappa$ by an equivalent small
category, it is a colimit cone. This means that the inclusion is dense.

Let $f\colon X\to Y$ be a morphism such that composition with $f$ is a bijection $\mathcal C(G,X)\to\mathcal C(G,Y)$ for all $G\in\mathcal G$. The corresponding map for a retract of $G$ is a retract of this bijection, so composition with $f$ is also a bijection $\mathcal C(K,X)\to\mathcal C(K,Y)$ for all $\kappa$-presentable objects $K$. By {prf:ref}`prop-dense-characterisation` the functor that sends $X$ to the presheaf $\mathcal C(-,X)$ on a small category equivalent to
$\mathcal C_\kappa$ is fully faithful. It sends $f$ to an isomorphism, so $f$ is an isomorphism.
:::

:::{prf:theorem} Local presentability and detecting sets
:label: thm-presentable-detecting-set

For a cocomplete locally small category $\mathcal C$ the following conditions are equivalent.

1. The category $\mathcal C$ is locally $\kappa$-presentable.
1. There is a set of $\kappa$-presentable objects of $\mathcal C$ such that every object is the colimit of a small diagram of elements of this set.
1. The category $\mathcal C$ has a detecting set of $\kappa$-presentable objects.

:::

:::{prf:proof}
The first condition implies the second. Assume the second for a set $\mathcal G$, and let $f\colon X\to Y$ be a morphism such that composition with $f$ is a bijection $\mathcal C(G,X)\to\mathcal C(G,Y)$ for all $G\in\mathcal G$. If $Z$ is the colimit of a small diagram $(G_i)_i$ of elements of $\mathcal G$, then $\mathcal C(Z,-)\cong\lim_i\mathcal C(G_i,-)$ by {prf:ref}`prop-representables-preserve-limits`. So composition with $f$ is a bijection $\mathcal C(Z,X)\to\mathcal C(Z,Y)$ for every
object $Z$, and $f$ is an isomorphism by {prf:ref}`cor-yoneda-embedding`. Hence $\mathcal G$ is detecting.

Let $\mathcal G$ be a detecting set of $\kappa$-presentable objects. We construct a set $\overline{\mathcal G}$ of $\kappa$-presentable objects that contains $\mathcal G$ and a colimit of every $\kappa$-small diagram of its elements. For ordinals $\alpha\leq\kappa$ define sets $\mathcal G_\alpha$ by transfinite recursion ({prf:ref}`thm-transfinite-induction`). Let $\mathcal G_0=\mathcal G$. Let $\mathcal G_{\alpha+1}$ consist of the elements of $\mathcal G_\alpha$ and of one colimit of every functor to $\mathcal C$ with
values in $\mathcal G_\alpha$ on a category whose objects and whose morphisms form $\kappa$-small subsets of $\kappa$. For a limit ordinal $\alpha$ let $\mathcal G_\alpha$ be the union of the preceding sets. By {prf:ref}`prop-presentable-closure` all these objects are $\kappa$-presentable. Let $\overline{\mathcal G}=\mathcal G_\kappa$. Every $\kappa$-small category is isomorphic to one of these categories. The $\kappa$-small set of the objects of a $\kappa$-small diagram in
$\mathcal G_\kappa$ lies in $\mathcal G_\alpha$ for some $\alpha<\kappa$, because $\kappa$ is regular. So $\overline{\mathcal G}$ contains a colimit of the diagram.

Let $\mathcal A$ be the full subcategory of $\mathcal C$ on $\overline{\mathcal G}$. It is small, it has $\kappa$-small colimits, and the inclusion into $\mathcal C$ preserves them. For an object $X$ of $\mathcal C$ let $\mathcal A/X$ be the category of the pairs $(K,u)$ with $K$ in $\mathcal A$ and $u\colon K\to X$. It has $\kappa$-small colimits by {prf:ref}`prop-comma-limits`, so it is $\kappa$-filtered by {prf:ref}`prop-kappa-filtered-constructions`. Let $X'$ be the colimit of the diagram
$(K,u)\mapsto K$ on $\mathcal A/X$, with the colimit cone $(\iota_{(K,u)})$, and let $c\colon X'\to X$ be the morphism with $c\,\iota_{(K,u)}=u$. It suffices to show that $c$ is an isomorphism, and for this that composition with $c$ is a bijection $\mathcal C(G,X')\to\mathcal C(G,X)$ for all $G\in\mathcal G$.

It is surjective, because $g\colon G\to X$ is the composite $c\,\iota_{(G,g)}$. Let $g,g'\colon G\to X'$ satisfy $cg=cg'$. By {prf:ref}`prop-presentable-factorisation` there are an object $(K,u)$ of $\mathcal A/X$ and morphisms $h,h'\colon G\to K$ with $g=\iota_{(K,u)}h$ and $g'=\iota_{(K,u)}h'$. Then $uh=cg=cg'=uh'$. Let $q\colon K\to K'$ be a coequaliser of $h$ and $h'$ in $\mathcal A$. There is $u'\colon K'\to X$ with $u'q=u$, and $q$ is a morphism from $(K,u)$ to $(K',u')$. So
$\iota_{(K,u)}=\iota_{(K',u')}q$ and $g=\iota_{(K',u')}qh=\iota_{(K',u')}qh'=g'$.
:::

:::{prf:corollary} Larger cardinals
:label: cor-raising-index

1. If $\mathcal C$ is locally $\kappa$-presentable and $\lambda\geq\kappa$ is a regular cardinal, then $\mathcal C$ is locally $\lambda$-presentable.
1. Every object of an accessible category is presentable. For every set of objects of an accessible category there is a regular cardinal $\lambda$ such that all of them are $\lambda$-presentable.

:::

:::{prf:proof}
(1) The $\kappa$-presentable objects are $\lambda$-presentable, so a detecting set of $\kappa$-presentable objects satisfies the third condition of {prf:ref}`thm-presentable-detecting-set` for $\lambda$.

(2) Let $\mathcal C$ be $\kappa$-accessible, and let $X$ be the colimit of a small diagram of $\kappa$-presentable objects indexed by $\mathcal J$. If $\lambda\geq\kappa$ is a regular cardinal such that $\mathcal J$ is $\lambda$-small, then $X$ is $\lambda$-presentable by {prf:ref}`prop-presentable-closure`. By {prf:ref}`thm-successor-cardinal-regular` there is a regular cardinal that is large enough for all the elements of a given set of objects.
:::

:::{prf:theorem} Embedding in a category of presheaves
:label: thm-locally-presentable-embedding

Let $\mathcal C$ be a locally $\kappa$-presentable category, and let $\mathcal A$ be a small full subcategory of $\mathcal C_\kappa$ that contains an object of every isomorphism class of $\mathcal C_\kappa$. Then $\mathcal A$ has all $\kappa$-small colimits. The functor

$$
N\colon\mathcal C\to\mathbf{Set}^{\mathcal A^{\mathrm{op}}},\qquad NX=\mathcal C(-,X)|_{\mathcal A},
$$

is fully faithful, has a left adjoint, and preserves small $\kappa$-filtered colimits. A presheaf on $\mathcal A$ is isomorphic to a presheaf of the form $NX$ if and only if it sends $\kappa$-small colimits in $\mathcal A$ to limits of sets. In particular, $\mathcal C$ is complete and well-powered.
:::

:::{prf:proof}
By {prf:ref}`prop-presentable-closure` the $\kappa$-presentable objects are closed under $\kappa$-small colimits in $\mathcal C$. So $\mathcal A$ has $\kappa$-small colimits, and its inclusion into $\mathcal C$ preserves them.

The inclusion $\mathcal A\to\mathcal C$ is dense by {prf:ref}`prop-canonical-presentation`, so $N$ is fully faithful by {prf:ref}`prop-dense-characterisation`. It has a left adjoint by {prf:ref}`thm-free-cocompletion`, because $\mathcal C$ is cocomplete. It preserves $\kappa$-filtered colimits because the objects of $\mathcal A$ are $\kappa$-presentable and colimits of presheaves are computed at each object. The presheaf $NX$ sends $\kappa$-small colimits in $\mathcal A$ to limits, because $\mathcal C(-,X)$ does
({prf:ref}`prop-representables-preserve-limits`).

Conversely, let $P$ be a presheaf on $\mathcal A$ that sends $\kappa$-small colimits to limits. Let $(a_i,x_i)_i$ be a $\kappa$-small diagram in the category of elements $\int P$, and let $a$ be the colimit of the objects $a_i$ in $\mathcal A$. The elements $x_i$ form an element of $\lim_iPa_i\cong Pa$. So there is $x\in Pa$ that is mapped to $x_i$ by the coprojection $a_i\to a$ for every $i$, and $(a,x)$ is the nadir of a cone under the diagram. Hence $\int P$ is $\kappa$-filtered. By {prf:ref}`thm-density`, $P$ is the colimit
of the representable presheaves $\mathcal A(-,a)=Na$ over $\int P$. Let $X$ be the colimit in $\mathcal C$ of the objects $a$ over $\int P$. Since $N$ preserves $\kappa$-filtered colimits, $P\cong NX$.

So $\mathcal C$ is equivalent to a reflective subcategory of a category of presheaves, which is complete by {prf:ref}`ex-limits` and {prf:ref}`prop-limits-functor-categories`. By {prf:ref}`def-reflective-subcategory`, $\mathcal C$ is complete. It has a detecting set by {prf:ref}`prop-canonical-presentation`, so it is well-powered by {prf:ref}`thm-detecting-well-powered`.
:::

:::{prf:theorem} Transfer along an adjunction
:label: thm-locally-presentable-transfer

Let $\mathcal C$ be a locally $\kappa$-presentable category and $\mathcal D$ a cocomplete locally small category. Let $R\colon\mathcal D\to\mathcal C$ be a conservative and $\kappa$-accessible functor that has a left adjoint. Then $\mathcal D$ is locally $\kappa$-presentable.
:::

:::{prf:proof}
Let $L$ be the left adjoint and let $\mathcal G$ be a detecting set of $\kappa$-presentable objects of $\mathcal C$. The objects $LG$ with $G\in\mathcal G$ are $\kappa$-presentable by {prf:ref}`thm-presentable-adjunctions`. Let $f\colon X\to Y$ be a morphism of $\mathcal D$ such that composition with $f$ is a bijection $\mathcal D(LG,X)\to\mathcal D(LG,Y)$ for all $G\in\mathcal G$. Then composition with $Rf$ is a bijection $\mathcal C(G,RX)\to\mathcal C(G,RY)$ for all $G$, so $Rf$ is an isomorphism, and so is $f$. By
{prf:ref}`thm-presentable-detecting-set`, $\mathcal D$ is locally $\kappa$-presentable.
:::

:::{prf:theorem} Categories of functors
:label: thm-locally-presentable-functor-category

Let $\mathcal C$ be a locally $\kappa$-presentable category and $\mathcal A$ a small category. The category $\mathcal C^{\mathcal A}$ of functors $\mathcal A\to\mathcal C$ is locally $\kappa$-presentable. In particular, the category of presheaves on a small category is locally finitely presentable, and representable presheaves are finitely presentable.
:::

:::{prf:proof}
The category $\mathcal C^{\mathcal A}$ is locally small, because $\mathcal A$ is small, and it is cocomplete, with colimits computed at each object, by {prf:ref}`prop-limits-functor-categories`. For objects $a$ of $\mathcal A$ and $G$ of $\mathcal C$ let $a\cdot G\colon\mathcal A\to\mathcal C$ be the functor that sends $b$ to the coproduct of copies of $G$ indexed by the set $\mathcal A(a,b)$. A natural transformation $a\cdot G\Rightarrow X$ is a natural transformation $\mathcal A(a,-)\Rightarrow\mathcal C(G,X-)$, so by the Yoneda lemma

$$
\mathcal C^{\mathcal A}(a\cdot G,X)\cong\mathcal C(G,Xa),
$$

naturally in $X$. If $G$ is $\kappa$-presentable, then so is $a\cdot G$, because $X\mapsto Xa$ preserves colimits. Let $\mathcal G$ be a detecting set of $\kappa$-presentable objects of $\mathcal C$. A morphism $X\to Y$ of $\mathcal C^{\mathcal A}$ is an isomorphism if and only if all its components are. So the objects $a\cdot G$ with $G\in\mathcal G$ form a detecting set, and {prf:ref}`thm-presentable-detecting-set` applies.

A set with one element is a finitely presentable detector of the category of sets, so this category is locally finitely presentable. For the category $\mathcal A^{\mathrm{op}}$ and the set $G$ with one element, $a\cdot G$ is the presheaf represented by $a$.
:::

:::{prf:theorem} Subcategories defined by orthogonality
:label: thm-orthogonality-reflective

Let $\mathcal C$ be a locally presentable category and $\mathcal S$ a set of morphisms of $\mathcal C$. An object $X$ of $\mathcal C$ is *$\mathcal S$-local* if for every $s\colon A\to B$ in $\mathcal S$ composition with $s$ is a bijection $\mathcal C(B,X)\to\mathcal C(A,X)$. The full subcategory of the $\mathcal S$-local objects is reflective in $\mathcal C$ and locally presentable. If $\mathcal C$ is locally $\kappa$-presentable and the domains and codomains of the elements of $\mathcal S$ are $\kappa$-presentable, then this subcategory is closed under
small $\kappa$-filtered colimits in $\mathcal C$, and it is locally $\kappa$-presentable.
:::

:::{prf:proof}
By {prf:ref}`cor-raising-index` there is a regular cardinal $\kappa$ such that $\mathcal C$ is locally $\kappa$-presentable and the domains and codomains of the elements of $\mathcal S$ are $\kappa$-presentable. Let $\mathcal L$ be the full subcategory of the $\mathcal S$-local objects.

For a small diagram $(X_i)_i$ in $\mathcal L$ the map $\mathcal C(B,\lim_iX_i)\to\mathcal C(A,\lim_iX_i)$ is the limit of the bijections $\mathcal C(B,X_i)\to\mathcal C(A,X_i)$. So $\mathcal L$ is closed under small limits in $\mathcal C$, which is complete by {prf:ref}`thm-locally-presentable-embedding`. Hence $\mathcal L$ is complete, and its inclusion into $\mathcal C$ is continuous. In the same way, $\mathcal L$ is closed under small $\kappa$-filtered colimits, because the functors $\mathcal C(A,-)$ and $\mathcal C(B,-)$ preserve them.

For $s\colon A\to B$ in $\mathcal S$ let $\nabla_s\colon B\sqcup_AB\to B$ be the morphism from the pushout of $s$ and $s$ with both components $1_B$. Let $\mathcal I$ be the set of the morphisms $s$ and $\nabla_s$ for $s\in\mathcal S$, and let $1$ be the terminal object. The morphism $X\to1$ has the right lifting property with respect to $s$ if and only if every morphism $A\to X$ factors through $s$. It has this property with respect to $\nabla_s$ if and only if any two morphisms $g,g'\colon B\to X$ with $gs=g's$ are equal. So $X$ is
$\mathcal S$-local if and only if $X\to1$ belongs to $\operatorname{rlp}(\mathcal I)$.

By {prf:ref}`cor-raising-index` there is a regular cardinal $\lambda$ such that the domains of all elements of $\mathcal I$ are $\lambda$-presentable. As an ordered set, $\lambda$ is $\lambda$-directed. So $\mathcal I$ permits the small object argument in the sense of {prf:ref}`def-permits-small-object-argument`. By {prf:ref}`thm-small-object-argument`, for every object $X$ of $\mathcal C$ the morphism $X\to1$ factors as $X\to X^*\to1$, where $i\colon X\to X^*$ belongs to $\operatorname{llp}(\operatorname{rlp}(\mathcal I))$ and $X^*\to1$ to
$\operatorname{rlp}(\mathcal I)$. So $X^*$ is $\mathcal S$-local. If $Z$ is $\mathcal S$-local, then every morphism $X\to Z$ factors through $i$, because $Z\to1$ belongs to $\operatorname{rlp}(\mathcal I)$. So the inclusion $\mathcal L\to\mathcal C$ satisfies the solution set condition, with the one morphism $i$ for $X$. By {prf:ref}`thm-general-adjoint-functor` it has a left adjoint.

By {prf:ref}`def-reflective-subcategory`, $\mathcal L$ is cocomplete. Its inclusion into $\mathcal C$ is fully faithful, hence conservative, and it is $\kappa$-accessible, because $\mathcal L$ is closed under $\kappa$-filtered colimits. So $\mathcal L$ is locally $\kappa$-presentable by {prf:ref}`thm-locally-presentable-transfer`.
:::

:::{prf:theorem} Characterisations of locally presentable categories
:label: thm-locally-presentable-characterisation

For a category $\mathcal C$ the following conditions are equivalent.

1. The category $\mathcal C$ is locally $\kappa$-presentable.
1. There is a small category $\mathcal A$ with $\kappa$-small colimits such that $\mathcal C$ is equivalent to the category of the presheaves on $\mathcal A$ that send $\kappa$-small colimits in $\mathcal A$ to limits of sets.
1. There is a small category $\mathcal A$ such that $\mathcal C$ is equivalent to a reflective subcategory of the category of presheaves on $\mathcal A$ that is closed under small $\kappa$-filtered colimits.

:::

:::{prf:proof}
The first condition implies the second by {prf:ref}`thm-locally-presentable-embedding`. Let $\mathcal A$ be as in the second condition. The category of presheaves on $\mathcal A$ is locally $\kappa$-presentable by {prf:ref}`thm-locally-presentable-functor-category` and {prf:ref}`cor-raising-index`. For a functor $D\colon\mathcal I\to\mathcal A$ on a $\kappa$-small category consider the canonical morphism of presheaves

$$
s_D\colon\mathrm{colim}_i\,\mathcal A(-,Di)\to\mathcal A(-,\mathrm{colim}_iDi).
$$

By the Yoneda lemma, composition with $s_D$ is the map $P(\mathrm{colim}_iDi)\to\lim_iP(Di)$ for a presheaf $P$. So the presheaves in the second condition are the local objects for the morphisms $s_D$, where $D$ runs through a set of functors that contains every one up to isomorphism. The domain and the codomain of $s_D$ are $\kappa$-presentable, by {prf:ref}`thm-locally-presentable-functor-category` and {prf:ref}`prop-presentable-closure`. So the third condition holds by {prf:ref}`thm-orthogonality-reflective`.

The third condition implies the first by {prf:ref}`thm-locally-presentable-transfer`, since a reflective subcategory of a cocomplete category is cocomplete, and its inclusion is conservative.
:::

:::{prf:theorem} Adjoint functor theorem for locally presentable categories
:label: thm-locally-presentable-adjoint

Let $F\colon\mathcal C\to\mathcal D$ be a functor between locally presentable categories.

1. The functor $F$ has a right adjoint if and only if it is cocontinuous.
1. The functor $F$ has a left adjoint if and only if it is continuous and accessible.

:::

:::{prf:proof}
By {prf:ref}`thm-adjoints-preserve-limits` the conditions on colimits and limits are necessary.

(1) Let $F$ be cocontinuous, let $\mathcal C$ be locally $\kappa$-presentable, and let $\mathcal A$ and $N$ be as in {prf:ref}`thm-locally-presentable-embedding`. Let $d$ be an object of $\mathcal D$. The functors $\mathcal D(F-,d)$ and $\mathcal C(-,X)$, for an object $X$ of $\mathcal C$, send colimits in $\mathcal C$ to limits. So the restriction of $\mathcal D(F-,d)$ to $\mathcal A$ is isomorphic to $NX$ for an object $X$ of $\mathcal C$. Every object $Z$ of $\mathcal C$ is the colimit of the objects $K$ over
the category $\mathcal A/Z$, by {prf:ref}`prop-canonical-presentation`. So the bijections $\mathcal C(K,X)\cong\mathcal D(FK,d)$, natural in $K$, give bijections

$$
\mathcal C(Z,X)\cong\lim_{(K,u)}\mathcal C(K,X)\cong\lim_{(K,u)}\mathcal D(FK,d)\cong\mathcal D(FZ,d).
$$

They are natural in $Z$, because a morphism $Z\to Z'$ induces a functor $\mathcal A/Z\to\mathcal A/Z'$ that is compatible with the projections to $\mathcal A$. So $\mathcal D(F-,d)$ is representable for every $d$. By {prf:ref}`prop-category-of-elements` and the dual of {prf:ref}`prop-adjoint-universal-arrows`, $F$ has a right adjoint.

(2) Let $L$ be a left adjoint of $F$. By {prf:ref}`prop-canonical-presentation` the category $\mathcal D$ has a detecting set $\mathcal G$ of presentable objects. By {prf:ref}`cor-raising-index` there is a regular cardinal $\lambda$ such that the elements of $\mathcal G$ and the objects $LG$, for $G\in\mathcal G$, are $\lambda$-presentable. So $F$ is $\lambda$-accessible by {prf:ref}`thm-presentable-adjunctions`.

Conversely, let $F$ be continuous and accessible. The category $\mathcal C$ is complete by {prf:ref}`thm-locally-presentable-embedding`. Let $d$ be an object of $\mathcal D$. By {prf:ref}`cor-raising-index` there is a regular cardinal $\mu$ such that $\mathcal C$ is locally $\mu$-presentable, $F$ is $\mu$-accessible, and $d$ is $\mu$-presentable. Let $\mathcal G$ be a set of $\mu$-presentable objects of $\mathcal C$ as in {prf:ref}`def-locally-presentable`. An object $X$ of $\mathcal C$ is the colimit of a small $\mu$-filtered
diagram $(G_j)_j$ of elements of $\mathcal G$, and $FX$ is the colimit of the objects $FG_j$. So every morphism $d\to FX$ factors through some $FG_j\to FX$. Hence the set of all morphisms $d\to FG$ with $G\in\mathcal G$ satisfies the solution set condition for $d$, and $F$ has a left adjoint by {prf:ref}`thm-general-adjoint-functor`.
:::

:::{prf:example} Categories that are locally presentable and categories that are not
:label: ex-locally-presentable

1. The forgetful functors to sets from groups, abelian groups, rings, and modules over a ring are monadic ({prf:ref}`ex-monadic-functors`). So they have left adjoints and are conservative. They preserve filtered colimits by {prf:ref}`ex-filtered-categories`, and the categories are cocomplete by {prf:ref}`prop-monadic-properties`. So these categories are locally finitely presentable by {prf:ref}`thm-locally-presentable-transfer`.
1. Let $(\mathcal C,J)$ be a site whose underlying category is small. The sheaves of sets on it are the local objects, in the category of presheaves on $\mathcal C$, for the inclusions of the covering sieves in the representable presheaves ({prf:ref}`def-sheaf-on-site`). So by {prf:ref}`thm-orthogonality-reflective` they form a reflective subcategory, as in {prf:ref}`thm-associated-sheaf`, and this category is locally presentable, as {prf:ref}`prop-topos-properties` says.
1. An ordered set $E$, viewed as a category, is locally presentable if and only if it is a complete lattice. A cocomplete ordered set is a complete lattice ({prf:ref}`ex-limits`). Conversely, let $\kappa$ be a regular cardinal with $\kappa>|E|$. A $\kappa$-directed subset of $E$ has fewer than $\kappa$ elements, so it has an upper bound in itself, which is its greatest element. Hence all elements of $E$ are $\kappa$-presentable. The ordered set $E$ is locally finitely presentable if and only if, moreover, every element is the
   least upper bound of a directed set of finitely presentable elements.
1. The opposite of the category of sets is cocomplete, but not locally presentable. The set $2=\{0,1\}$ is not presentable in it. To see this, let $\kappa$ be a regular cardinal and $A$ a set with at least $\kappa$ elements. The set $2^A$ is the limit in $\mathbf{Set}$ of the sets $2^{A_0}$ for the $\kappa$-small subsets $A_0$ of $A$, with the restrictions of maps. In $\mathbf{Set}^{\mathrm{op}}$ this is a $\kappa$-filtered colimit. If $2$ were $\kappa$-presentable in $\mathbf{Set}^{\mathrm{op}}$, then every map $2^A\to2$ would factor through some
   $2^{A_0}$. The map that sends the constant map $0$ to $1$ and all other maps to $0$ does not, because $A_0\neq A$. By {prf:ref}`cor-raising-index` the category $\mathbf{Set}^{\mathrm{op}}$ is not even accessible.

:::

% history

Kelly refers to Gabriel and Ulmer for the study of locally finitely presentable categories, and generalises results of theirs to enriched categories (Introduction of {cite}`Kelly1982`). The definition there is that the category is cocomplete and has a strong generator of finitely presentable objects, as in the third condition of {prf:ref}`thm-presentable-detecting-set`. The main theorem describes the finitely presentable objects, the canonical presentations, the embedding in a category of presheaves, and its image, and it is
followed by the characterisations by detecting sets and by reflective subcategories, by the generalisation to a regular cardinal, and by the two parts of the adjoint functor theorem (Theorem (7.2), (7.3), (7.4), (7.8), and (7.9) of {cite}`Kelly1982`). The page follows this section, in the case of ordinary categories, with a direct proof that the comparison of an object with its canonical colimit is an isomorphism.

Riehl defines locally presentable categories by the second condition of {prf:ref}`thm-presentable-detecting-set` and sketches a proof of the adjoint functor theorem (Definition 4.7.16 and Theorem 4.7.17 of {cite}`Riehl2016`). The proof for left adjoints here uses the same solution set condition. For right adjoints Riehl uses the special adjoint functor theorem, and the page uses the embedding in presheaves instead.

% formalisation-note

In Mathlib, locally presentable and accessible categories are defined by Joël Riou in `Mathlib/CategoryTheory/Presentable/LocallyPresentable.lean`, on the basis of `CardinalFilteredPresentation.lean` in the same directory. The files `Dense.lean`, `StrongGenerator.lean`, `Presheaf.lean`, `Adjunction.lean`, and `OrthogonalReflection.lean` there treat canonical presentations, strong generators, categories of presheaves, transfer along adjunctions, and local objects. The links do not cover
{prf:ref}`thm-locally-presentable-embedding`, {prf:ref}`thm-locally-presentable-characterisation`, and {prf:ref}`ex-locally-presentable`.
