(sec-gabriel-popescu-theorem)=
# The Gabriel–Popescu theorem and embeddings into modules

The Gabriel–Popescu theorem describes every Grothendieck category as a full subcategory of a category of modules. If $G$ is a generator and $R$ is its ring of endomorphisms, then the functor $\mathrm{Hom}(G,-)$ to the right $R$-modules is full and faithful, and it has an exact left adjoint. With projective generators one also obtains the Freyd–Mitchell embedding theorem, by which every small abelian category has a full, faithful, and exact functor to a category of modules.

This page contains the following statements.

* {prf:ref}`thm-tensor-products-with-an-object` constructs the left adjoint $-\otimes_RG$ of the functor $\mathrm{Hom}(G,-)$.
* {prf:ref}`lem-monomorphisms-and-tensor-products-with-a-generator` and {prf:ref}`thm-gabriel-popescu` are the Gabriel–Popescu theorem and its main step.
* {prf:ref}`cor-grothendieck-categories-as-reflective-subcategories` characterises Grothendieck categories, and {prf:ref}`cor-injective-objects-and-gabriel-popescu` is about injective objects.
* {prf:ref}`thm-projective-generators-and-modules` treats projective generators, and {prf:ref}`cor-categories-of-modules` characterises the categories of modules.
* {prf:ref}`thm-embedding-into-modules` constructs embeddings into modules from the opposite of a Grothendieck category. Together with ind-objects it gives a proof of the Freyd–Mitchell embedding theorem ({prf:ref}`thm-freyd-mitchell`).
* {prf:ref}`cor-embedding-of-sets-of-objects` is the version for sets of objects of a large abelian category.
* {prf:ref}`ex-gabriel-popescu` contains examples.

Throughout, categories are locally small. Let $G$ be an object of a preadditive category $\mathcal A$, and let $R=\mathcal A(G,G)$ be its ring of endomorphisms, with the composition as multiplication. For every object $X$ the abelian group $\mathcal A(G,X)$ is a right $R$-module with the action $x\cdot r=x\circ r$. We obtain an additive functor

$$
h_G\colon\mathcal A\to\mathrm{Mod}(R),\qquad X\mapsto\mathcal A(G,X),
$$

to the category of right $R$-modules, with $h_G(G)=R$. For an object $X$ and a set $I$ let $X^{(I)}$ be the coproduct of copies of $X$ indexed by $I$. A generator of an abelian category is an object $G$ such that for every subobject $U\neq X$ of an object $X$ there is a morphism $G\to X$ that does not factor through $U$ ({prf:ref}`def-grothendieck-axioms`). If $\mathcal A$ has small coproducts, then $G$ is a generator if and only if the morphism $G^{(\mathcal A(G,X))}\to X$ with the components $x\in\mathcal A(G,X)$ is an epimorphism for every object $X$. It is also equivalent that $h_G$ is faithful, which means that $G$ is a separator.

## The Gabriel–Popescu theorem

:::{prf:theorem} Tensor products with an object
:label: thm-tensor-products-with-an-object

Let $\mathcal A$ be an additive category with small colimits, let $G$ be an object of $\mathcal A$, and let $R=\mathcal A(G,G)$. The functor $h_G$ has a left adjoint

$$
-\otimes_RG\colon\mathrm{Mod}(R)\to\mathcal A .
$$

It is additive and preserves colimits, and $R^{(I)}\otimes_RG\cong G^{(I)}$ for every set $I$. If $R^{(J)}\xrightarrow{a}R^{(I)}\to M\to0$ is an exact sequence of modules, then $M\otimes_RG$ is the cokernel of the morphism $G^{(J)}\to G^{(I)}$ that corresponds to $a$.
:::

:::{prf:proof}
For a set $I$ there are bijections, natural in $X$,

$$
\mathrm{Hom}_R(R^{(I)},h_G(X))\cong\mathcal A(G,X)^I\cong\mathcal A(G^{(I)},X).
$$

So the functor $\mathrm{Hom}_R(M,h_G(-))$ is representable for $M=R^{(I)}$. By the Yoneda lemma every homomorphism $a\colon R^{(J)}\to R^{(I)}$ induces a morphism $a'\colon G^{(J)}\to G^{(I)}$. Every module $M$ has a presentation $R^{(J)}\xrightarrow{a}R^{(I)}\to M\to0$. Then $\mathrm{Hom}_R(M,h_G(X))$ is the kernel of the map $\mathcal A(G^{(I)},X)\to\mathcal A(G^{(J)},X)$ given by $a'$, and so it is represented by the cokernel of $a'$. By {prf:ref}`prop-adjoint-universal-arrows` the functor $h_G$ has a left adjoint. A left adjoint preserves colimits, and it is additive by {prf:ref}`prop-additive-adjoint-functors`.
:::

:::{prf:lemma} Submodules of $\mathrm{Hom}(G,X)$
:label: lem-monomorphisms-and-tensor-products-with-a-generator

Let $\mathcal A$ be a Grothendieck category with a generator $G$, and let $R=\mathcal A(G,G)$. Let $M$ be a right $R$-module and $f\colon M\to h_G(X)$ an injective homomorphism. The corresponding morphism $f'\colon M\otimes_RG\to X$ is a monomorphism.
:::

:::{prf:proof}
Let $R^{(I)}\to M$ be a surjective homomorphism, and let $(m_i)_{i\in I}$ be the images of the basis elements. Let $p\colon G^{(I)}\to M\otimes_RG$ be the induced epimorphism. We show that $\ker p=\ker(f'p)$. Since $p$ is an epimorphism, it follows that $f'$ is a monomorphism.

The object $G^{(I)}$ is the union of the directed family of the subobjects $G^{(F)}$ for the finite subsets $F$ of $I$. By AB 5) ({prf:ref}`thm-equivalent-forms-of-ab5`) it suffices that $\ker p\cap G^{(F)}=\ker(f'p)\cap G^{(F)}$ for all finite $F$. Let $v\colon G\to G^{(F)}$ be a morphism with $f'pv=0$. It has components $r_i\in R$ for $i\in F$. The morphism $f'p$ has the components $f(m_i)\colon G\to X$. So $0=f'pv=\sum_{i\in F}f(m_i)r_i=f\bigl(\sum_{i\in F}m_ir_i\bigr)$. Because $f$ is injective, $\sum_{i\in F}m_ir_i=0$ in $M$. The composite $pv$ corresponds under the adjunction to the homomorphism $R\to R^{(F)}\to M$ with $1\mapsto\sum_{i\in F}m_ir_i=0$, and so $pv=0$. As $G$ is a generator, $\ker(f'p)\cap G^{(F)}$ is contained in $\ker p$.
:::

:::{prf:theorem} Gabriel–Popescu theorem
:label: thm-gabriel-popescu

Let $\mathcal A$ be a Grothendieck category with a generator $G$, and let $R=\mathcal A(G,G)$.

1. The functor $h_G\colon\mathcal A\to\mathrm{Mod}(R)$ is full and faithful. The counit $h_G(X)\otimes_RG\to X$ is an isomorphism for every object $X$.
1. The functor $-\otimes_RG\colon\mathrm{Mod}(R)\to\mathcal A$ is exact.

:::

:::{prf:proof}
(1) The counit corresponds to the identity of $h_G(X)$. So it is a monomorphism by {prf:ref}`lem-monomorphisms-and-tensor-products-with-a-generator`. By the triangle identities, every morphism $x\colon G\to X$ factors through the counit, because it is an element of $h_G(X)$. As $G$ is a generator, the counit is an epimorphism. A right adjoint functor is full and faithful if and only if the counit is an isomorphism.

(2) The functor preserves cokernels. So it suffices to show that it maps an injective homomorphism $K\to M$ to a monomorphism. Let $R^{(I)}\to M$ be a surjective homomorphism, let $L$ be the inverse image of $K$ in $P=R^{(I)}$, and let $N$ be the kernel of $P\to M$. We have $N\subseteq L$, and $K=L/N$. Suppose that $L\otimes_RG\to P\otimes_RG$ is a monomorphism. The objects $K\otimes_RG$ and $M\otimes_RG$ are the quotients of $L\otimes_RG$ and $P\otimes_RG$ by the images of $N\otimes_RG$. The image in $L\otimes_RG$ is mapped isomorphically to the image in $P\otimes_RG$. So $K\otimes_RG\to M\otimes_RG$ is a monomorphism.

It remains to consider submodules $L$ of $P=R^{(I)}$. For a finite subset $F$ of $I$ let $L_F=L\cap R^{(F)}$. The homomorphism $L_F\to R^{(F)}=h_G(G^{(F)})$ is injective. By {prf:ref}`lem-monomorphisms-and-tensor-products-with-a-generator` the morphism $L_F\otimes_RG\to G^{(F)}$ is a monomorphism. The morphism $L\otimes_RG\to P\otimes_RG$ is the filtered colimit of these morphisms, because $-\otimes_RG$ preserves colimits. Filtered colimits in $\mathcal A$ are exact. So it is a monomorphism.
:::

:::{prf:corollary} Characterisation of Grothendieck categories
:label: cor-grothendieck-categories-as-reflective-subcategories

A category is a Grothendieck category if and only if it is equivalent to a full reflective subcategory of a category of modules over a ring whose reflector is exact.
:::

:::{prf:proof}
For a Grothendieck category $\mathcal A$ let $\mathcal D$ be the full subcategory of the modules that are isomorphic to $h_G(X)$ for an object $X$ of $\mathcal A$. By {prf:ref}`thm-gabriel-popescu` $\mathcal A$ is equivalent to $\mathcal D$, and the inclusion of $\mathcal D$ has the exact left adjoint $M\mapsto h_G(M\otimes_RG)$. Conversely, a full reflective subcategory with an exact reflector is a Grothendieck category by {prf:ref}`thm-constructions-of-grothendieck-categories`, and so is every category that is equivalent to it by {prf:ref}`thm-basic-properties-of-grothendieck-categories`(5).
:::

The reflector induces an equivalence of $\mathcal A$ with a quotient of $\mathrm{Mod}(R)$ by a Serre class. This is explained on [](#sec-serre-classes).

:::{prf:corollary} Injective objects as modules
:label: cor-injective-objects-and-gabriel-popescu

Let $\mathcal A$ be a Grothendieck category with a generator $G$, and let $R=\mathcal A(G,G)$. An object $X$ of $\mathcal A$ is injective if and only if the $R$-module $h_G(X)$ is injective.
:::

:::{prf:proof}
Let $X$ be injective. The functor $\mathrm{Hom}_R(-,h_G(X))\cong\mathcal A(-\otimes_RG,X)$ is the composite of two exact functors, and so $h_G(X)$ is injective. Conversely, let $h_G(X)$ be injective, and let $Y\to Z$ be a monomorphism in $\mathcal A$. The homomorphism $h_G(Y)\to h_G(Z)$ is injective. So every homomorphism $h_G(Y)\to h_G(X)$ extends to $h_G(Z)$. As $h_G$ is full and faithful, every morphism $Y\to X$ extends to $Z$.
:::

## Projective generators

An object $P$ of an abelian category $\mathcal A$ is projective if the functor $\mathcal A(P,-)$ is exact ({prf:ref}`def-projective-injective`). If $\mathcal A$ has small coproducts, a projective object $P$ is *small* if $\mathcal A(P,-)$ preserves small coproducts.

:::{prf:theorem} Projective generators
:label: thm-projective-generators-and-modules

Let $\mathcal A$ be an abelian category with a projective generator $P$, and let $R=\mathcal A(P,P)$.

1. The functor $h_P\colon\mathcal A\to\mathrm{Mod}(R)$ is exact and faithful.
1. If there is an epimorphism $P\to X$, then the map $\mathcal A(X,Y)\to\mathrm{Hom}_R(h_P(X),h_P(Y))$ is bijective for every object $Y$ of $\mathcal A$.
1. If $\mathcal A$ has small coproducts and $P$ is small, then $h_P$ is an equivalence of categories.

:::

:::{prf:proof}
(1) The functor is exact because $P$ is projective, and it is faithful because $P$ is a generator.

(2) Let $p\colon P\to X$ be an epimorphism with the kernel $K$, and let $\varphi\colon h_P(X)\to h_P(Y)$ be a homomorphism. The element $q=\varphi(p)$ is a morphism $P\to Y$. For $r\in h_P(K)\subseteq R$ we have $qr=\varphi(p)r=\varphi(pr)=0$. As $P$ is a generator, $q$ is zero on $K$. So there is a morphism $f\colon X\to Y$ with $fp=q$. Every element $x$ of $h_P(X)$ is of the form $pr$ with $r\in R$, because $P$ is projective. So $\varphi(x)=\varphi(p)r=qr=fpr=fx$, and $\varphi=h_P(f)$. The map is injective by (1).

(3) By {prf:ref}`thm-tensor-products-with-an-object` the functor $h_P$ has a left adjoint $T=-\otimes_RP$. It preserves small coproducts, since $P$ is small, and it is exact. So $h_PT$ and the identity functor of $\mathrm{Mod}(R)$ are right exact functors that preserve small coproducts. The unit $M\to h_P(T(M))$ is an isomorphism for $M=R$, and so for free modules, and by a presentation of $M$ and the five lemma for all modules $M$. For an object $X$ the composite of the unit of $h_P(X)$ with the image $h_P(\varepsilon_X)$ of the counit is the identity. So $h_P(\varepsilon_X)$ is an isomorphism. Because $h_P$ is exact and faithful, the kernel and the cokernel of $\varepsilon_X$ are zero, and $\varepsilon_X$ is an isomorphism.
:::

:::{prf:corollary} Categories of modules
:label: cor-categories-of-modules

A category is equivalent to the category of right modules over a ring if and only if it is an abelian category with small coproducts and a small projective generator.
:::

:::{prf:proof}
The right module $R$ is a small projective generator of $\mathrm{Mod}(R)$, since $\mathrm{Hom}_R(R,-)$ is isomorphic to the forgetful functor. The converse is {prf:ref}`thm-projective-generators-and-modules`(3).
:::

## Embeddings into categories of modules

:::{prf:theorem} Embedding the opposite of a Grothendieck category
:label: thm-embedding-into-modules

Let $\mathcal A$ be a Grothendieck category, and let $S$ be a set of objects of $\mathcal A$. There are a ring $R$ and an exact and faithful functor $H\colon\mathcal A^{\mathrm{op}}\to\mathrm{Mod}(R)$ such that the map

$$
\mathcal A(Y,X)\to\mathrm{Hom}_R(H(X),H(Y))
$$

is bijective for every $X\in S$ and every object $Y$ of $\mathcal A$.
:::

:::{prf:proof}
By {prf:ref}`cor-injective-coseparator` there is an injective coseparator $E$ in $\mathcal A$. For every $X\in S$ the morphism $X\to E^{\mathcal A(X,E)}$ with the components $f\in\mathcal A(X,E)$ is a monomorphism. Let $I$ be the disjoint union of the sets $\mathcal A(X,E)$ for $X\in S$, together with one further element. The product $E^I$ exists by {prf:ref}`thm-basic-properties-of-grothendieck-categories`(3). It is injective, and it is a coseparator. For every $X\in S$ there is a monomorphism $X\to E^I$. So $P=E^I$ is a projective generator of $\mathcal A^{\mathrm{op}}$, because in an abelian category a separator is a generator. In $\mathcal A^{\mathrm{op}}$ there are epimorphisms $P\to X$ for $X\in S$. The functor $H=h_P$ has the stated properties by {prf:ref}`thm-projective-generators-and-modules`.
:::

The Freyd–Mitchell embedding theorem ({prf:ref}`thm-freyd-mitchell`) follows, because the opposite of a small abelian category is a full subcategory of a Grothendieck category of ind-objects with an exact inclusion functor ({prf:ref}`thm-ind-objects-of-an-abelian-category`).

:::{prf:corollary} Embedding of sets of objects
:label: cor-embedding-of-sets-of-objects

Let $S$ be a set of objects of an abelian category $\mathcal A$. There are a small full subcategory $\mathcal B$ of $\mathcal A$ that contains $S$, is abelian, and has an exact inclusion functor, a ring $R$, and a full, faithful, and exact functor $\mathcal B\to\mathrm{Mod}(R)$.
:::

:::{prf:proof}
Let $S_0=S\cup\{0\}$. If $S_n$ is a set of objects, let $S_{n+1}$ be the union of $S_n$ and a set that contains a direct sum of any two objects of $S_n$ and a kernel and a cokernel of each morphism between objects of $S_n$. This is a set because $\mathcal A$ is locally small. Let $\mathcal B$ be the full subcategory with the set of objects $\bigcup_nS_n$. Every finite direct sum of objects of $\mathcal B$, and every kernel and cokernel of a morphism of $\mathcal B$, is isomorphic to an object of $\mathcal B$. So $\mathcal B$ is abelian and its inclusion functor is exact by {prf:ref}`thm-full-abelian-subcategories`. The last assertion is {prf:ref}`thm-freyd-mitchell`.
:::

So a statement about a diagram in an abelian category that is indexed by a set can be proved in a category of modules, if its hypotheses and its conclusions are about the exactness of sequences, the commutativity of diagrams, and the existence of morphisms between objects that are constructed by kernels, cokernels, and finite direct sums. Statements about infinite products and coproducts are not of this kind, because the embedding does not preserve them in general.

:::{prf:example} Gabriel–Popescu embeddings
:label: ex-gabriel-popescu

1. Let $S$ be a ring and $n\ge1$. The module $S^n$ is a small projective generator of $\mathrm{Mod}(S)$, and its ring of endomorphisms is the ring $M_n(S)$ of matrices. So $\mathrm{Mod}(S)$ and $\mathrm{Mod}(M_n(S))$ are equivalent.
1. The group $G=\mathbb Z\oplus\mathbb Z/2$ is a generator of $\mathbf{Ab}$ that is not projective. The functor $h_G$ is full and faithful by {prf:ref}`thm-gabriel-popescu`, but it is not exact, because the epimorphism $\mathbb Z\to\mathbb Z/2$ is not mapped to a surjective homomorphism. So it is not an equivalence of categories.
1. The category of torsion abelian groups has no projective objects except $0$ ({prf:ref}`ex-grothendieck-categories`). So it is not equivalent to a category of modules. It is a full reflective subcategory of modules over the ring of endomorphisms of $\bigoplus_{n\ge1}\mathbb Z/n$ by {prf:ref}`thm-gabriel-popescu`.
1. The group $\mathbb Z^{(\mathbb N)}$ is a projective generator of $\mathbf{Ab}$ that is not small. Let $R$ be its ring of endomorphisms. By {prf:ref}`thm-gabriel-popescu` the functor $\mathrm{Hom}(\mathbb Z^{(\mathbb N)},-)$ from $\mathbf{Ab}$ to $\mathrm{Mod}(R)$ is full and faithful, and it is exact. But it does not preserve infinite coproducts, and it is not an equivalence.

:::

% history

For the theorem on Grothendieck categories the Stacks Project refers to the work of Popescu and Gabriel. This page follows the proof given there, which goes back to a presentation by Kuhn (Tag 0F5R of {cite}`StacksProject`). Beke uses the theorem to show that Grothendieck categories are the locally presentable abelian categories with exact filtered colimits (Proposition 3.10 of {cite}`Beke2000`).

That a cocomplete abelian category with a small projective generator is a category of modules is an exercise in Freyd's book, which deduces Pontryagin's duality between discrete and compact abelian groups from it (Exercises 4-F and 4-G of {cite}`Freyd1964`). The theorem on full embeddings for projective generators is credited there to Mitchell, and the book ends with the theorem that every small abelian category has a full and exact embedding into a category of modules (Theorems 4.44 and 7.34 of {cite}`Freyd1964`). The proof in the book embeds the small category into the opposite of its category of left exact functors to abelian groups. By {prf:ref}`thm-ind-objects-of-an-abelian-category` this is the category of ind-objects that is used here.

% formalisation-note

In Mathlib, the Gabriel–Popescu theorem is in the file `Mathlib/CategoryTheory/Abelian/GrothendieckCategory/ModuleEmbedding/GabrielPopescu.lean`, and the embedding of the opposite of a Grothendieck category is in the file `Opposite.lean` of the same directory. The theorem of Freyd and Mitchell is in `Mathlib/CategoryTheory/Abelian/FreydMitchell.lean`. All three are by Markus Himmel. The proof of the first theorem follows a short proof by Mitchell, and the third uses ind-objects, for which the documentation refers to the book of Kashiwara and Schapira. The links do not cover the equivalence for a small projective generator, the converse direction of the characterisation of Grothendieck categories, and the version for sets of objects of an abelian category.
