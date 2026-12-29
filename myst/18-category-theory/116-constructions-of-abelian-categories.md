(sec-constructions-of-abelian-categories)=
# Constructions of abelian categories

An abelian category can be recognised by properties that do not mention the addition of morphisms: finite products and coproducts, kernels and cokernels, and the condition that all monomorphisms are kernels and all epimorphisms are cokernels. The addition is then a consequence. Many abelian categories are obtained from known ones, as opposite categories, categories of functors, subcategories that are closed under kernels and cokernels, and reflective subcategories with an exact reflector.

This page contains the following statements.

* {prf:ref}`def-normal-category` and {prf:ref}`thm-normal-categories-are-abelian` contain the characterisation without addition, and {prf:ref}`prop-criterion-for-abelian-categories` is a criterion for additive categories.
* {prf:ref}`thm-subobjects-and-quotient-objects` and {prf:ref}`prop-kernels-in-the-opposite-category` are about the duality of subobjects and quotient objects, and about kernels and images in the opposite category.
* {prf:ref}`thm-categories-of-functors-are-abelian` is about functors with values in an abelian category.
* {prf:ref}`thm-full-abelian-subcategories` is about full subcategories, and {prf:ref}`thm-transfer-of-abelian-categories` is about reflective subcategories and equivalences.
* {prf:ref}`ex-constructions-of-abelian-categories` contains examples from algebra.

Abelian categories are defined in {prf:ref}`def-abelian-category`. The *canonical morphism* of a morphism $f$ is the morphism $\bar f\colon\mathrm{coim}(f)\to\mathrm{im}(f)$ of that definition.

## Abelian categories without addition

:::{prf:definition} Categories with normal monomorphisms and epimorphisms
:label: def-normal-category

Let $\mathcal C$ be a category with a zero object. The *kernel* of a morphism $f\colon A\to B$ is the equaliser of $f$ and $0$, and its *cokernel* is the coequaliser of $f$ and $0$. A monomorphism is *normal* if it is a kernel of some morphism, and an epimorphism is *normal* if it is a cokernel of some morphism. On this page a *normal category* is a category with a zero object in which every two objects have a product and a coproduct, every morphism has a kernel and a cokernel, and all monomorphisms and all epimorphisms are normal.
:::

This definition contains no addition. The opposite category of a normal category is normal.

:::{prf:lemma} Kernels and cokernels in a normal category
:label: lem-kernels-in-a-normal-category

Let $\mathcal C$ be a normal category.

1. Every monomorphism is a kernel of its cokernel, and every epimorphism is a cokernel of its kernel.
1. Every two morphisms $f,g\colon A\to B$ have an equaliser and a coequaliser.
1. A morphism is a monomorphism if and only if its kernel is $0$, and an epimorphism if and only if its cokernel is $0$.
1. A morphism that is a monomorphism and an epimorphism is an isomorphism.

:::

:::{prf:proof}
In all parts it is enough to prove the first assertion, because the other one is dual.

(1) Let $m\colon A\to B$ be a kernel of $g$, and let $c$ be a cokernel of $m$. Then $cm=0$. Since $gm=0$, we have $g=hc$ for a morphism $h$. If $cx=0$, then $gx=0$, and hence $x$ factors uniquely through $m$.

(2) The morphisms $(1,f)$ and $(1,g)$ from $A$ to $A\times B$ are monomorphisms, because their composites with the projection to $A$ are the identity. Let $(1,g)$ be a kernel of $h$, and let $k\colon K\to A$ be a kernel of $h(1,f)$. For a morphism $x\colon X\to A$ we have $h(1,f)x=0$ if and only if $(x,fx)=(1,g)y$ for some $y$. The last equation means that $y=x$ and $fx=gx$. So $k$ is an equaliser of $f$ and $g$.

(3) A monomorphism has the kernel $0$. Let $f$ be a morphism with kernel $0$, and let $fu=fv$. Let $q$ be a coequaliser of $u$ and $v$, so that $f=f'q$. The epimorphism $q$ is a cokernel of a morphism $h$. Then $fh=f'qh=0$, and so $h=0$. Hence $q$, as a cokernel of a zero morphism, is an isomorphism, and $u=v$.

(4) Let $f$ be a monomorphism and an epimorphism, and let $f$ be a kernel of $g$. Then $gf=0$ gives $g=0$. A kernel of a zero morphism is an isomorphism.
:::

:::{prf:theorem} Normal categories are abelian
:label: thm-normal-categories-are-abelian

Let $\mathcal C$ be a normal category. There is exactly one addition on the sets of morphisms of $\mathcal C$ that makes $\mathcal C$ a preadditive category. With this addition $\mathcal C$ is an abelian category. Conversely, every abelian category is normal.
:::

:::{prf:proof}
Let $A$ and $B$ be objects, and let $c\colon A\sqcup B\to A\times B$ be the canonical morphism, with $cs_1=(1,0)$ and $cs_2=(0,1)$. Let $r_1=p_1c$ and $r_2=p_2c$. These are the morphisms $A\sqcup B\to A$ with $r_1s_1=1$ and $r_1s_2=0$, and $A\sqcup B\to B$ with $r_2s_1=0$ and $r_2s_2=1$. If $xs_2=0$, then $x=xs_1r_1$, since both sides have the same composites with $s_1$ and $s_2$. So $r_1$ is a cokernel of $s_2$. As $s_2$ is a monomorphism, it is a kernel of $r_1$ by {prf:ref}`lem-kernels-in-a-normal-category`(1). Let $k$ be a kernel of $c$. Then $r_1k=0$, so $k=s_2l$, and $l=r_2s_2l=r_2k=0$. So $k=0$, and $c$ is a monomorphism by {prf:ref}`lem-kernels-in-a-normal-category`(3). The dual argument shows that $c$ is an epimorphism. So $c$ is an isomorphism, and $\mathcal C$ is semiadditive ({prf:ref}`def-semiadditive-category`).

By {prf:ref}`thm-addition-from-biproducts` there is a unique compatible addition, which makes the sets of morphisms commutative monoids. Let $e=\begin{pmatrix}1&1\\0&1\end{pmatrix}\colon A\oplus A\to A\oplus A$. So $es_1=s_1$, $es_2=s_1+s_2$, $p_1e=p_1+p_2$, and $p_2e=p_2$. If $ek=0$, then $p_2k=0$ and $p_1k=p_1k+p_2k=0$, and hence $k=0$. If $xe=0$, then $xs_1=0$ and $xs_2=xs_1+xs_2=0$, and hence $x=0$. So $e$ is a monomorphism and an epimorphism by {prf:ref}`lem-kernels-in-a-normal-category`(3), and an isomorphism by part (4) of the lemma. By {prf:ref}`thm-addition-from-biproducts`(2) the category is additive.

Let $f\colon A\to B$ be a morphism, let $c$ be a cokernel of $f$, let $i\colon I\to B$ be a kernel of $c$, and let $f=ip$. We show that $p$ is an epimorphism. Let $j\colon J\to I$ be a kernel of a cokernel of $p$, so that $p=jp'$. The monomorphism $ij$ is a kernel of a morphism $h$, and $hf=hijp'=0$. So $h$ factors through $c$, and hence $hi=0$. So $i$ factors through $ij$, and it follows that $j$ has a right inverse. As $j$ is a monomorphism, it is an isomorphism. So the cokernel of $p$ is $0$, and $p$ is an epimorphism. It is a cokernel of its kernel, which is also the kernel of $f$, because $i$ is a monomorphism. Hence $p$ is the coimage of $f$, and the canonical morphism is an isomorphism.

The converse is contained in {prf:ref}`thm-abelian-properties`(4).
:::

:::{prf:proposition} A criterion for abelian categories
:label: prop-criterion-for-abelian-categories

Let $\mathcal A$ be an additive category. The following conditions are equivalent.

1. The category $\mathcal A$ is abelian.
1. For every morphism $f\colon A\to B$ there are a kernel $k\colon K\to A$ and a cokernel $c\colon B\to C$ of $f$, and a factorisation $f=ip$ for which $p$ is a cokernel of $k$ and $i$ is a kernel of $c$.
1. Every morphism has a kernel and a cokernel, every monomorphism is a kernel of its cokernel, and every epimorphism is a cokernel of its kernel.

:::

:::{prf:proof}
If $k$ and $c$ are a kernel and a cokernel of $f$, then the canonical morphism $\bar f$ is an isomorphism if and only if there is a factorisation as in (2). So (1) and (2) are equivalent. By {prf:ref}`thm-abelian-properties`(4), (1) implies (3). An additive category that satisfies (3) is normal. So it is abelian by {prf:ref}`thm-normal-categories-are-abelian`, where the addition is the given one because of its uniqueness.
:::

## Duality

:::{prf:theorem} Subobjects and quotient objects
:label: thm-subobjects-and-quotient-objects

Let $X$ be an object of an abelian category $\mathcal A$. A *quotient object* of $X$ is an isomorphism class of epimorphisms $X\to Q$, that is, a subobject of $X$ in $\mathcal A^{\mathrm{op}}$. The maps that take a subobject to its cokernel and a quotient object to its kernel are inverse bijections between the subobjects of $X$ in $\mathcal A$ and the subobjects of $X$ in $\mathcal A^{\mathrm{op}}$, and they reverse the order. In particular, the subobjects of $X$ and the quotient objects of $X$ form lattices, and each of them is isomorphic to the other one with the reversed order.
:::

:::{prf:proof}
The maps are inverse to each other by {prf:ref}`thm-abelian-properties`(4). Let $m\colon U\to X$ and $m'\colon U'\to X$ be monomorphisms with the cokernels $c$ and $c'$. If $m=m'u$, then $c'm=0$, and so $c'=vc$ for a morphism $v$. This says that $X\xrightarrow{c}X/U$ contains $X\xrightarrow{c'}X/U'$ as subobjects in $\mathcal A^{\mathrm{op}}$. The other direction is dual. The subobjects form a lattice by {prf:ref}`prop-subobject-lattice`, because $\mathcal A$ has pullbacks, images, and finite coproducts.
:::

:::{prf:proposition} Kernels and images in the opposite category
:label: prop-kernels-in-the-opposite-category

Let $\mathcal A$ be an abelian category, and let $f\colon A\to B$ be a morphism of $\mathcal A$. We write $f^{\mathrm{op}}\colon B\to A$ for the corresponding morphism of the abelian category $\mathcal A^{\mathrm{op}}$. The kernel of $f^{\mathrm{op}}$ is the cokernel of $f$, the cokernel of $f^{\mathrm{op}}$ is the kernel of $f$, and the image of $f^{\mathrm{op}}$ is isomorphic to the image of $f$. A sequence $A\to B\to C$ is exact in $\mathcal A$ if and only if $C\to B\to A$ is exact in $\mathcal A^{\mathrm{op}}$.
:::

:::{prf:proof}
The first two assertions follow from the definitions. So the image of $f^{\mathrm{op}}$ is the coimage of $f$, which is isomorphic to the image of $f$. Let $f\colon A\to B$ and $g\colon B\to C$ with $gf=0$. The sequence is exact if and only if the image of $f$ is the kernel of $g$. By {prf:ref}`thm-subobjects-and-quotient-objects` this holds if and only if $B\to\mathrm{coker}(f)$ and $B\to\mathrm{coim}(g)$ are the same quotient object, and this means that the sequence of the opposite morphisms is exact.
:::

## Functors and subcategories

:::{prf:theorem} Functors with values in an abelian category
:label: thm-categories-of-functors-are-abelian

Let $\mathcal A$ be an abelian category and let $\mathcal J$ be a small category.

1. The category of functors $\mathcal J\to\mathcal A$ is abelian. Kernels, cokernels, images, and finite direct sums are formed at every object of $\mathcal J$.
1. A sequence $F\to G\to H$ of functors is exact if and only if the sequences $F(j)\to G(j)\to H(j)$ are exact for all objects $j$ of $\mathcal J$. So the evaluation functors $F\mapsto F(j)$ are exact.
1. If $\mathcal J$ is preadditive, then the same statements hold for the full subcategory of additive functors $\mathcal J\to\mathcal A$. The inclusion functor is exact.

:::

:::{prf:proof}
Natural transformations are added at every object of $\mathcal J$. By {prf:ref}`prop-limits-functor-categories` limits and colimits of functors are formed at every object. This holds in particular for kernels, cokernels, and finite direct sums. So the canonical morphism of a natural transformation $\alpha$ has the components $\bar\alpha_j=\overline{\alpha_j}$, and these are isomorphisms. This proves (1), and (2) follows, since the image of a transformation is formed at every object.

(3) Let $\alpha\colon F\to G$ be a natural transformation of additive functors, with the kernel $K$. The map $\mathcal J(i,j)\to\mathcal A(Ki,Kj)$ is additive, because its composite with the injective map $\mathcal A(Ki,Kj)\to\mathcal A(Ki,Fj)$ is the additive map $u\mapsto F(u)\kappa_i$, where $\kappa$ is the transformation $K\to F$. The dual argument applies to the cokernel, and direct sums of additive functors are additive. So the additive functors form an additive category in which kernels and cokernels are the same as for all functors.
:::

:::{prf:theorem} Full abelian subcategories
:label: thm-full-abelian-subcategories

Let $\mathcal A$ be an abelian category, and let $\mathcal B$ be a nonempty full subcategory of $\mathcal A$. The following conditions are equivalent.

1. The category $\mathcal B$ is abelian, and the inclusion functor $\mathcal B\to\mathcal A$ is exact.
1. For all objects $A$ and $B$ and every morphism $f\colon A\to B$ of $\mathcal B$, a direct sum $A\oplus B$, a kernel of $f$, and a cokernel of $f$, formed in $\mathcal A$, are isomorphic to objects of $\mathcal B$.

:::

:::{prf:proof}
Suppose (1). Exact functors preserve kernels and cokernels, and they are additive, so they preserve direct sums. So kernels, cokernels, and direct sums in $\mathcal B$ are also those in $\mathcal A$.

Suppose (2). The kernel of an identity of $\mathcal B$ is a zero object, and so $\mathcal B$ contains a zero object up to isomorphism. As $\mathcal B$ is full, a direct sum, a kernel, or a cokernel in $\mathcal A$ that belongs to $\mathcal B$ is also one in $\mathcal B$. So $\mathcal B$ is additive and has kernels and cokernels. The image and the coimage of a morphism of $\mathcal B$ are obtained by two such steps, so they are the same in $\mathcal B$ and in $\mathcal A$. Hence the canonical morphism is an isomorphism, and $\mathcal B$ is abelian. The inclusion preserves kernels and cokernels, and so it is exact.
:::

:::{prf:theorem} Transfer of abelian categories
:label: thm-transfer-of-abelian-categories

Let $\mathcal A$ be an abelian category.

1. Let $\mathcal D$ be an additive category, let $R\colon\mathcal D\to\mathcal A$ be a functor, and let $L\colon\mathcal A\to\mathcal D$ be an additive functor that preserves kernels and cokernels, with $LR\cong1_{\mathcal D}$. Then $\mathcal D$ is an abelian category, and $L$ is exact. For a morphism $f$ of $\mathcal D$, a kernel of $f$ is $L(\ker Rf)$, and a cokernel of $f$ is $L(\mathrm{coker}\,Rf)$.
1. Let $\mathcal D$ be a full reflective subcategory of $\mathcal A$ for which the reflector $L\colon\mathcal A\to\mathcal D$ preserves kernels. Then $\mathcal D$ is abelian, the reflector is exact, and the inclusion functor is left exact.
1. If $\mathcal D$ is an additive category and there is an equivalence of categories between $\mathcal D$ and $\mathcal A$, then $\mathcal D$ is abelian.

:::

:::{prf:proof}
(1) Let $f$ be a morphism of $\mathcal D$. The functor $L$ maps a kernel and a cokernel of $Rf$ to a kernel and a cokernel of $LRf$, and $LRf$ is isomorphic to $f$. So $\mathcal D$ has kernels and cokernels. The canonical morphism of $LRf$ is the image under $L$ of the canonical morphism of $Rf$, because $L$ preserves kernels and cokernels. So it is an isomorphism. Hence $\mathcal D$ is abelian. An additive functor that preserves kernels and cokernels is exact.

(2) The subcategory $\mathcal D$ is additive, because it is closed under finite limits up to isomorphism. Let $R$ be the inclusion functor. The counit $LR\to1$ is an isomorphism, because $\mathcal D$ is a full reflective subcategory. The left adjoint $L$ preserves all colimits by {prf:ref}`thm-adjoints-preserve-limits`. So it preserves cokernels and finite direct sums, and it is additive. So (1) applies. The right adjoint $R$ preserves limits, and so it is left exact.

(3) An equivalence preserves limits and colimits, and it is an additive functor because it preserves finite direct sums. So (1) applies.
:::

:::{prf:example} Abelian categories from algebra
:label: ex-constructions-of-abelian-categories

1. Let $\mathcal C$ be a small $k$-linear category. A right module over $\mathcal C$ is the same as an additive functor $\mathcal C^{\mathrm{op}}\to\mathbf{Ab}$, because $r\in k$ acts on $M(X)$ by $M(r1_X)$. So the category of right modules over $\mathcal C$ is abelian by {prf:ref}`thm-categories-of-functors-are-abelian`(3), as in {prf:ref}`thm-category-of-modules-over-a-linear-category`. For a category with one object this is the category of modules over a ring.
1. Let $R$ be a right Noetherian ring. Submodules, quotient modules, and finite direct sums of finitely generated right $R$-modules are finitely generated. So the finitely generated right $R$-modules form an abelian category by {prf:ref}`thm-full-abelian-subcategories`. In the same way the torsion abelian groups and the finite abelian groups form abelian categories.
1. The free abelian groups of finite rank form an additive category in which all morphisms have kernels and cokernels. The cokernel of $f\colon A\to B$ in this category is the quotient of $B/f(A)$ by its torsion subgroup. The multiplication by $2$ on $\mathbb Z$ is a monomorphism and an epimorphism of this category, and it is not an isomorphism. So the category is not abelian.
1. Let $\mathcal C$ be a small category with a Grothendieck topology. The abelian sheaves form a full reflective subcategory of the category of functors $\mathcal C^{\mathrm{op}}\to\mathbf{Ab}$, and the reflector preserves kernels. So {prf:ref}`thm-transfer-of-abelian-categories`(2) shows again that they form an abelian category, as in {prf:ref}`thm-abelian-sheaves-site`. The inclusion functor is not exact in general, because the cokernel of a morphism of sheaves is the sheaf associated with the cokernel of presheaves.

:::

% history

Freyd's book of 1964 defines abelian categories by the conditions of {prf:ref}`def-normal-category`, without an addition, and constructs the addition from the axioms (Chapter 2 of {cite}`Freyd1964`). The appendix of the book discusses the origin of this idea (Appendix of {cite}`Freyd1964`). Grothendieck's definition of 1957 starts from an additive category and requires the canonical morphism from the coimage to the image to be an isomorphism (Section 1.4 of {cite}`Grothendieck1957`). The Stacks Project proves the transfer of the property to a category $\mathcal D$ by a left exact functor $L$ with a right adjoint $R$ and an isomorphism $LR\cong1$, and uses it for categories of sheaves (Lemma 12.7.4 of {cite}`StacksProject`).

% formalisation-note

In Mathlib, the construction of the addition is in `Mathlib/CategoryTheory/Abelian/NonPreadditive.lean`, by Markus Himmel, and abelian categories are in `Mathlib/CategoryTheory/Abelian/Basic.lean`. The files `Opposite.lean`, `Subobject.lean`, `FunctorCategory.lean`, `Subcategory.lean`, and `Transfer.lean` of the same directory contain the other constructions. The links do not cover categories of additive functors. {prf:ref}`thm-full-abelian-subcategories` has no link, because its sufficient condition is an instance without a name in `Subcategory.lean`, by Justus Springer.
