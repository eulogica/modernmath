(sec-exact-colimits)=
# Exactness of colimits

In an abelian category with small colimits, colimits preserve cokernels, but they do not preserve kernels in general. Grothendieck's axioms AB 4) and AB 5) require this for coproducts and for filtered colimits. The axiom AB 5) can also be stated in terms of subobjects: intersections distribute over unions of directed families. It implies AB 4), and it allows arguments that describe an element of a filtered colimit by an element at one stage.

This page contains the following statements.

* {prf:ref}`def-exact-colimits-of-a-shape` and {prf:ref}`prop-exact-colimits-basic` introduce exact colimits of a given shape.
* {prf:ref}`thm-equivalent-forms-of-ab5` contains equivalent forms of the axiom AB 5), and {prf:ref}`thm-kernels-of-morphisms-into-filtered-colimits` describes the kernels of the morphisms into a filtered colimit.
* {prf:ref}`thm-ab5-implies-ab4` derives AB 4) from AB 5).
* {prf:ref}`thm-exact-colimits-and-homology` is about homology, and {prf:ref}`thm-exact-colimits-are-universal` is about pullbacks of colimits.
* {prf:ref}`thm-exact-colimits-in-functor-and-sheaf-categories` passes to categories of functors and to reflective subcategories such as categories of sheaves.
* {prf:ref}`ex-exact-colimits` contains examples from abelian groups.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`). Grothendieck's axioms are stated in {prf:ref}`def-grothendieck-axioms`. For subobjects $U_i$ of an object $X$ we write $\sum_iU_i$ for their union, which exists if $\mathcal A$ has coproducts. It is the image of $\coprod_iU_i\to X$. A family $(U_i)_{i\in I}$ of subobjects of $X$ is *directed* if $I$ is a nonempty ordered set in which any two elements have an upper bound, and $U_i\le U_j$ for $i\le j$. In particular, a nonempty set of subobjects is a directed family, indexed by itself, if any two of its members are contained in a third one.

:::{prf:definition} Exact colimits of a given shape
:label: def-exact-colimits-of-a-shape

Let $\mathcal J$ be a small category such that all functors $\mathcal J\to\mathcal A$ have colimits. The category $\mathcal A$ *has exact colimits of shape $\mathcal J$* if the functor $\mathrm{colim}\colon\mathcal A^{\mathcal J}\to\mathcal A$ is exact. Dually, $\mathcal A$ *has exact limits of shape $\mathcal J$* if $\mathcal A^{\mathrm{op}}$ has exact colimits of shape $\mathcal J^{\mathrm{op}}$.
:::

So $\mathcal A$ satisfies AB 4) if it has exact colimits of shape $\mathcal J$ for all sets $\mathcal J$, considered as categories with only identity morphisms.

:::{prf:proposition} First properties of exact colimits
:label: prop-exact-colimits-basic

Let $\mathcal J$ be a small category such that all functors $\mathcal J\to\mathcal A$ have colimits.

1. The functor $\mathrm{colim}\colon\mathcal A^{\mathcal J}\to\mathcal A$ is right exact. The category $\mathcal A$ has exact colimits of shape $\mathcal J$ if and only if, for every natural transformation $F\to G$ whose components are monomorphisms, $\mathrm{colim}\,F\to\mathrm{colim}\,G$ is a monomorphism.
1. If $\mathcal J$ is finite and has only identity morphisms, then $\mathcal A$ has exact colimits of shape $\mathcal J$.
1. Let $T\colon\mathcal J\to\mathcal J'$ be a final functor to a small category for which $\mathcal A$ has colimits of shape $\mathcal J'$. If $\mathcal A$ has exact colimits of shape $\mathcal J$, then it has exact colimits of shape $\mathcal J'$.

:::

:::{prf:proof}
(1) The functor $\mathrm{colim}$ is left adjoint to the functor that maps an object to the constant functor. So it preserves colimits, and it is right exact. A right exact functor is exact if and only if it preserves monomorphisms, and the monomorphisms of $\mathcal A^{\mathcal J}$ are the natural transformations whose components are monomorphisms ({prf:ref}`thm-categories-of-functors-are-abelian`).

(2) A finite direct sum of monomorphisms is a monomorphism, because finite direct sums are also products.

(3) We have $\mathrm{colim}\,F\cong\mathrm{colim}\,FT$, naturally in $F$. The functor $F\mapsto FT$ is exact, since exactness is tested at every object.
:::

## Filtered colimits

:::{prf:theorem} Equivalent forms of the axiom AB 5)
:label: thm-equivalent-forms-of-ab5

Let $\mathcal A$ be an abelian category with small coproducts. The following conditions are equivalent.

1. The category $\mathcal A$ has exact colimits of shape $\mathcal J$ for every small filtered category $\mathcal J$.
1. For every object $X$ and every directed family $(U_i)$ of subobjects of $X$, the morphism $\mathrm{colim}_iU_i\to X$ is a monomorphism. So $\mathrm{colim}_iU_i=\sum_iU_i$.
1. For every object $X$, every directed family $(U_i)$ of subobjects of $X$, and every subobject $V$ of $X$ we have

   $$
   \Bigl(\sum_iU_i\Bigr)\cap V=\sum_i(U_i\cap V).
   $$
1. For every morphism $f\colon Y\to X$ and every directed family $(U_i)$ of subobjects of $X$ we have $f^{-1}\bigl(\sum_iU_i\bigr)=\sum_if^{-1}(U_i)$.

:::

:::{prf:proof}
An abelian category with small coproducts has all small colimits, because it has cokernels.

*(1) implies (2).* The colimit of a constant functor on a nonempty directed set is its value. We apply (1) to the monomorphisms $U_i\to X$.

*(2) implies (3).* Let $U=\sum_iU_i$. The subobjects $(U_i+V)/V\cong U_i/(U_i\cap V)$ of $X/V$ form a directed family with the union $(U+V)/V\cong U/(U\cap V)$. By (2) the objects $U$ and $U/(U\cap V)$ are the colimits of the $U_i$ and of the $U_i/(U_i\cap V)$. The colimit is a right exact functor, and so

$$
\mathrm{colim}_i(U_i\cap V)\to U\to U/(U\cap V)\to0
$$

is exact. The image of the first morphism is $\sum_i(U_i\cap V)$. So it is equal to $U\cap V$.

*(3) implies (4).* Let $f=me$ with an epimorphism $e\colon Y\to I$ and a monomorphism $m\colon I\to X$. The inverse image under $m$ is the intersection with $I$, and so the assertion for $m$ is (3). The inverse image under $e$ is an isomorphism from the ordered set of subobjects of $I$ to the ordered set of subobjects of $Y$ that contain the kernel of $e$, and so it preserves the unions of nonempty families.

*(4) implies (1).* Let $\mathcal J$ be a small filtered category. First let $F\colon\mathcal J\to\mathcal A$ be a functor with colimit $L$ and morphisms $\iota_j\colon F(j)\to L$. We claim that

$$
\ker\iota_j=\sum_{u}\ker F(u),
$$

where $u$ runs through the morphisms of $\mathcal J$ with source $j$. This is the union of a directed set of subobjects, because $\mathcal J$ is filtered. The union on the right is contained in the left-hand side. Let $S=\coprod_iF(i)$ with the injections $s_i$. Then $L=S/R$, where $R$ is the union of the images $R_v$ of the morphisms $s_i-s_{i'}F(v)\colon F(i)\to S$ for all morphisms $v\colon i\to i'$. For a finite set $D$ of morphisms let $R_D=\sum_{v\in D}R_v$. These subobjects form a directed set with the union $R$. By (4) for the morphism $s_j$ we have $\ker\iota_j=s_j^{-1}(R)=\sum_Ds_j^{-1}(R_D)$. Given $D$, there are an object $k$ and morphisms $w_i\colon i\to k$ for the objects $i$ in the finite set that consists of $j$ and of the sources and targets of the morphisms in $D$, with $w_{i'}v=w_i$ for all $v\colon i\to i'$ in $D$. The morphisms $F(w_i)$ for these $i$, and the zero morphisms for the other $i$, define a morphism $S\to F(k)$ that is zero on $R_D$. Its composite with $s_j$ is $F(w_j)$. So $s_j^{-1}(R_D)$ is contained in $\ker F(w_j)$. This proves the claim.

Now let $\varphi\colon F\to G$ be a natural transformation of functors on $\mathcal J$ whose components are monomorphisms, and let $K$ be the kernel of $\mathrm{colim}\,F\to\mathrm{colim}\,G$. The object $L=\mathrm{colim}\,F$ is the union of the images of the $\iota_j$, and these images form a directed family. By (4) for the inclusion of $K$, the object $K$ is the union of the subobjects $K\cap\mathrm{im}\,\iota_j=\iota_j(\iota_j^{-1}(K))$. The subobject $\iota_j^{-1}(K)$ is the inverse image under $\varphi_j$ of the kernel of $G(j)\to\mathrm{colim}\,G$. By the claim for $G$ and by (4) it is the union of the subobjects $\varphi_j^{-1}(\ker G(u))=\ker(\varphi_{j'}F(u))=\ker F(u)$ for $u\colon j\to j'$. So it is contained in the kernel of $\iota_j$. Hence $K=0$, and (1) follows from {prf:ref}`prop-exact-colimits-basic`(1).
:::

:::{prf:theorem} Morphisms into a filtered colimit
:label: thm-kernels-of-morphisms-into-filtered-colimits

Let $\mathcal A$ satisfy AB 5), let $\mathcal J$ be a small filtered category, and let $F\colon\mathcal J\to\mathcal A$ be a functor with colimit $L$ and morphisms $\iota_j\colon F(j)\to L$.

1. The kernel of $\iota_j$ is the union of the directed set of the kernels of $F(u)$, where $u$ runs through the morphisms with source $j$.
1. If all morphisms $F(u)$ are monomorphisms, then all $\iota_j$ are monomorphisms, and $L$ is the union of the subobjects $F(j)$.
1. If $L=0$ and $F(j)$ is a Noetherian object, then there is a morphism $u$ with source $j$ and $F(u)=0$.

:::

:::{prf:proof}
(1) This was shown in the proof of {prf:ref}`thm-equivalent-forms-of-ab5`. (2) The assertion on the $\iota_j$ follows from (1), and $L$ is always the union of the images of the $\iota_j$. (3) A directed set of subobjects of a Noetherian object has a largest element. So the kernel of $\iota_j$, which is $F(j)$, is equal to $\ker F(u)$ for some $u$.
:::

:::{prf:theorem} AB 5) implies AB 4)
:label: thm-ab5-implies-ab4

1. An abelian category that satisfies AB 5) satisfies AB 4).
1. If $\mathcal A$ has countable coproducts and exact colimits of shape $\mathbb N$, where $\mathbb N$ is the ordered set of the natural numbers, then countable coproducts in $\mathcal A$ are exact.
1. Let $\mathcal A$ satisfy AB 5) and let $(X_i)_{i\in I}$ be a family of objects that has a product. The morphism $\coprod_iX_i\to\prod_iX_i$ whose composite with the injection of $X_i$ and the projection to $X_j$ is $1$ for $i=j$ and $0$ for $i\neq j$ is a monomorphism.

:::

:::{prf:proof}
(1) A coproduct $\coprod_{i\in I}X_i$ is the colimit of the finite direct sums $\bigoplus_{i\in D}X_i$ over the directed set of the finite subsets $D$ of $I$. Finite direct sums are exact by {prf:ref}`prop-exact-colimits-basic`(2). So the coproduct is a composite of two exact functors.

(2) We may suppose that $I=\mathbb N$. The coproduct is the colimit of the direct sums $X_0\oplus\dots\oplus X_n$ over $n\in\mathbb N$, and the argument is the same.

(3) Let $K$ be the kernel. For a finite subset $D$ of $I$ the composite $\bigoplus_{i\in D}X_i\to\prod_{i\in I}X_i\to\prod_{i\in D}X_i$ is an isomorphism. So $K\cap\bigoplus_{i\in D}X_i=0$. By {prf:ref}`thm-equivalent-forms-of-ab5`(3) $K$ is the union of these intersections, and so $K=0$.
:::

## Consequences of exactness

:::{prf:theorem} Exact colimits and homology
:label: thm-exact-colimits-and-homology

Let $\mathcal A$ have exact colimits of shape $\mathcal J$, and let $F_1\xrightarrow{\varphi}F_2\xrightarrow{\psi}F_3$ be natural transformations of functors $\mathcal J\to\mathcal A$ with $\psi\varphi=0$.

1. If the sequences $F_1(j)\to F_2(j)\to F_3(j)$ are exact for all $j$, then $\mathrm{colim}\,F_1\to\mathrm{colim}\,F_2\to\mathrm{colim}\,F_3$ is exact.
1. In general, the homology of $\mathrm{colim}\,F_1\to\mathrm{colim}\,F_2\to\mathrm{colim}\,F_3$ is the colimit of the homology objects of the short complexes $F_1(j)\to F_2(j)\to F_3(j)$. So the homology of a colimit of shape $\mathcal J$ of complexes in $\mathcal A$ is the colimit of their homology.

:::

:::{prf:proof}
In the abelian category $\mathcal A^{\mathcal J}$ the homology is formed at every object of $\mathcal J$, by {prf:ref}`thm-categories-of-functors-are-abelian`. An exact functor commutes with homology ({prf:ref}`thm-exact-functors-and-homology`). We apply this to the functor $\mathrm{colim}$. Colimits of complexes are formed in every degree, and so the last assertion follows.
:::

:::{prf:theorem} Pullbacks of exact colimits
:label: thm-exact-colimits-are-universal

Let $\mathcal J$ be a connected small category such that $\mathcal A$ has exact colimits of shape $\mathcal J$. Let $F\colon\mathcal J\to\mathcal A$ be a functor with colimit $L$ and morphisms $\iota_j\colon F(j)\to L$, and let $f\colon X\to L$ be a morphism.

1. The projections $F(j)\times_LX\to X$ make $X$ a colimit of the functor $j\mapsto F(j)\times_LX$.
1. If $g\colon L\to Y$ is a morphism such that the composites $F(j)\times_LX\to X\xrightarrow{f}L\xrightarrow{g}Y$ are zero for all $j$, then $gf=0$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-squares-and-exact-sequences` the sequences

$$
0\to F(j)\times_LX\to F(j)\oplus X\xrightarrow{(\iota_j\ {-f})}L
$$

are exact, and they are natural in $j$. We take colimits over $\mathcal J$. Because $\mathcal J$ is connected, the colimits of the constant functors with the values $X$ and $L$ are $X$ and $L$. So we obtain the exact sequence

$$
0\to\mathrm{colim}_j(F(j)\times_LX)\to L\oplus X\xrightarrow{(1\ {-f})}L .
$$

The projection from the kernel of the last morphism to $X$ is an isomorphism.

(2) A morphism on the colimit $X$ is zero if its composites with all morphisms $F(j)\times_LX\to X$ are zero.
:::

:::{prf:theorem} Functors and sheaves
:label: thm-exact-colimits-in-functor-and-sheaf-categories

Let $\mathcal J$ be a small category for which $\mathcal A$ has exact colimits of shape $\mathcal J$.

1. For every small category $\mathcal C$ the category of functors $\mathcal C\to\mathcal A$ has exact colimits of shape $\mathcal J$.
1. Let $\mathcal D$ be a full reflective subcategory of $\mathcal A$ whose reflector preserves kernels. Then the abelian category $\mathcal D$ has exact colimits of shape $\mathcal J$.
1. Let $\mathcal C$ be a small category with a Grothendieck topology. The category of sheaves of abelian groups on $\mathcal C$ satisfies AB 5).

:::

:::{prf:proof}
(1) Colimits of functors and exactness are both determined at every object of $\mathcal C$.

(2) The category $\mathcal D$ is abelian by {prf:ref}`thm-transfer-of-abelian-categories`(2). Let $R$ be the inclusion functor and $L$ the reflector. The colimit of a functor $F\colon\mathcal J\to\mathcal D$ is $L(\mathrm{colim}\,RF)$. The functor $R$ is left exact, and $\mathrm{colim}$ and $L$ are exact. So the colimit in $\mathcal D$ is left exact, and {prf:ref}`prop-exact-colimits-basic`(1) applies.

(3) The functor $\mathbf{Ab}\to\mathbf{Set}$ preserves and reflects filtered colimits and finite limits. Filtered colimits commute with finite limits in $\mathbf{Set}$, and so they commute with them in $\mathbf{Ab}$. Hence filtered colimits of abelian groups are exact. So by (1) the category of functors $\mathcal C^{\mathrm{op}}\to\mathbf{Ab}$ has exact filtered colimits. The sheaves form a full reflective subcategory whose reflector preserves kernels, and so (2) applies. Coproducts exist by the same construction, and AB 5) follows from {prf:ref}`thm-equivalent-forms-of-ab5`.
:::

:::{prf:example} Exact and inexact limits and colimits
:label: ex-exact-colimits

1. The category of abelian groups satisfies AB 4*), because a product of surjective maps is surjective. It does not satisfy AB 5*). Let $p$ be a prime number. The limit of the exact sequences $0\to p^n\mathbb Z\to\mathbb Z\to\mathbb Z/p^n\to0$ over $n\in\mathbb N$ is $0\to0\to\mathbb Z\to\mathbb Z_p$, and $\mathbb Z\to\mathbb Z_p$ is not surjective.
1. So the category $\mathbf{Ab}^{\mathrm{op}}$ satisfies AB 4) and does not satisfy AB 5). In terms of {prf:ref}`thm-equivalent-forms-of-ab5`, the dual of condition (3) fails for the subgroups $p^n\mathbb Z$ and $V=q\mathbb Z$ of $\mathbb Z$, where $q$ is a prime different from $p$. The intersection of the subgroups $p^n\mathbb Z+V=\mathbb Z$ is $\mathbb Z$, and $\bigl(\bigcap_np^n\mathbb Z\bigr)+V=q\mathbb Z$.
1. The torsion abelian groups form an abelian category that satisfies AB 5), since direct sums and quotients of torsion groups are torsion groups. The product of a family in this category is the torsion subgroup of its product in $\mathbf{Ab}$. The axiom AB 4*) does not hold. The product of the surjective homomorphisms $\mathbb Z/p^n\to\mathbb Z/p$ for $n\ge1$ is not surjective, because all elements of $\mathbb Z/p^n$ that are mapped to $1\in\mathbb Z/p$ have the order $p^n$, and these orders are not bounded.
1. Pushouts are colimits that are not exact in general. In $\mathbf{Ab}$ let $G$ be the diagram $\mathbb Z\leftarrow\mathbb Z\to0$ with an identity on the left, and let $F$ be its subdiagram $\mathbb Z\leftarrow0\to0$. The pushout of $F$ is $\mathbb Z$, and the pushout of $G$ is $0$.

:::

% history

Grothendieck stated the axioms AB 4) and AB 5) in the form of conditions on monomorphisms and on subobjects (Section 1.5 of {cite}`Grothendieck1957`). Gabriel's thesis states the equivalence of the first three conditions of {prf:ref}`thm-equivalent-forms-of-ab5` for categories with generators and inductive limits (Chapitre I, Section 6, Proposition 6 of {cite}`Gabriel1962`). Freyd's book of 1964 uses the distributivity of intersections over unions of linearly ordered families of subobjects, and mentions the equivalent condition on inverse images (Section 5.2, p. 111 of {cite}`Freyd1964`). In the Stacks Project AB 5) is defined by the exactness of filtered colimits (Tag 079B of {cite}`StacksProject`).

% formalisation-note

In Mathlib, exact colimits of a given shape are in `Mathlib/CategoryTheory/Limits/HasExactLimitsOfShape.lean`, and Grothendieck's axioms are in the directory `Mathlib/CategoryTheory/Abelian/GrothendieckAxioms`. The authors are Dagur Asgeirsson, Isaac Hernando, Markus Himmel, Coleton Kotch, Joël Riou, and Adam Topaz. The axioms are stated there for diagrams whose size is bounded by given universes. For {prf:ref}`thm-equivalent-forms-of-ab5` the links cover only condition (2), for Grothendieck categories, and not the equivalence of the conditions. They do not cover the examples.
