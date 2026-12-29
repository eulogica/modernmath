(sec-closed-monoidal-categories)=
# Closed monoidal categories

A monoidal category is closed if the tensor product with every object has a right adjoint. The right adjoint sends an object to an object of morphisms in the category itself, the internal hom. The set of maps between two sets, the module of linear maps between two modules, and the implication in a Heyting algebra are internal homs.

In a closed monoidal category the category is enriched in itself, and the internal homs satisfy the usual rules for sets of maps, such as the exchange of a map in two variables with a map to a set of maps. A Cartesian closed category is the case where the tensor product is the product.

This page contains the following statements.

* {prf:ref}`def-closed-monoidal-category` introduces closed monoidal categories, and {prf:ref}`prop-internal-hom-basic` contains the rules for internal homs.
* {prf:ref}`prop-closed-monoidal-categories-and-limits` contains the compatibility with limits and colimits and the case of a braided category.
* {prf:ref}`thm-closed-category-self-enriched` enriches a closed monoidal category in itself.
* {prf:ref}`thm-closed-functor-categories` constructs internal homs in functor categories.
* {prf:ref}`prop-transport-of-closed-structures` contains equivalences and subcategories, and {prf:ref}`prop-cartesian-closed-zero-object` shows that a Cartesian closed category with a zero object is trivial.
* {prf:ref}`ex-closed-monoidal-categories` contains sets, modules, bimodules, and ordered sets.

In what follows, $\mathcal C$ is a monoidal category with the structural isomorphisms $\alpha$, $\lambda$, and $\rho$ and with the unit object $I$. For sets of morphisms we assume that $\mathcal C$ is locally small.

## Internal homs

:::{prf:definition} Closed monoidal category
:label: def-closed-monoidal-category

The monoidal category $\mathcal C$ is *closed* if for every object $Y$ the functor $X\mapsto X\otimes Y$ has a right adjoint. The right adjoint is denoted by $Z\mapsto[Y,Z]$, and $[Y,Z]$ is called the *internal hom* from $Y$ to $Z$. The counit is the *evaluation* $\mathrm{ev}\colon[Y,Z]\otimes Y\to Z$. So for every morphism $f\colon X\otimes Y\to Z$ there is exactly one morphism $\hat f\colon X\to[Y,Z]$ with $f=\mathrm{ev}\,(\hat f\otimes1_Y)$.

The monoidal category $\mathcal C$ is *biclosed* if also all functors $Y\mapsto X\otimes Y$ have right adjoints.
:::

If the tensor product is the Cartesian product, then a closed monoidal category is a Cartesian closed category as in {prf:ref}`def-cartesian-closed-category`, and $[Y,Z]=Z^Y$. The property in the definition is also called right closed or left closed.

:::{prf:proposition} Rules for internal homs
:label: prop-internal-hom-basic

Let $\mathcal C$ be a closed monoidal category.

1. There is exactly one way to make $(Y,Z)\mapsto[Y,Z]$ a functor $\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal C$ for which the bijection $\mathcal C(X\otimes Y,Z)\cong\mathcal C(X,[Y,Z])$ is natural in $X$, $Y$, and $Z$.
1. The map $f\mapsto\widehat{f\lambda_Y}$ is a bijection $\mathcal C(Y,Z)\cong\mathcal C(I,[Y,Z])$, natural in $Y$ and $Z$.
1. The morphism $\hat\rho_Z\colon Z\to[I,Z]$ is an isomorphism, natural in $Z$.
1. There are isomorphisms $[X\otimes Y,Z]\cong[X,[Y,Z]]$, natural in $X$, $Y$, and $Z$, that induce the bijection $\mathcal C((W\otimes X)\otimes Y,Z)\cong\mathcal C(W\otimes(X\otimes Y),Z)$ given by $\alpha$.

:::

:::{prf:proof}
(1) For a morphism $g\colon Y'\to Y$ let $[g,Z]\colon[Y,Z]\to[Y',Z]$ be the morphism that corresponds to $\mathrm{ev}(1\otimes g)\colon[Y,Z]\otimes Y'\to Z$. By the Yoneda lemma it is the unique morphism for which the bijection is natural in $Y$. By the uniqueness it is functorial, and it commutes with the morphisms $[Y,h]$, because the bijection is natural in $Z$.

(2) This is the composite of the bijections $\mathcal C(Y,Z)\cong\mathcal C(I\otimes Y,Z)\cong\mathcal C(I,[Y,Z])$.

(3) The map $\mathcal C(X,Z)\to\mathcal C(X,[I,Z])$ that is given by composition with $\hat\rho_Z$ is the composite of $f\mapsto f\rho_X=\rho_Z(f\otimes1_I)$ and of the bijection $\mathcal C(X\otimes I,Z)\cong\mathcal C(X,[I,Z])$. So it is bijective for all $X$, and the Yoneda lemma applies.

(4) We have natural bijections

$$
\begin{aligned}
\mathcal C(W,[X\otimes Y,Z])&\cong\mathcal C(W\otimes(X\otimes Y),Z)\cong\mathcal C((W\otimes X)\otimes Y,Z)\\
&\cong\mathcal C(W\otimes X,[Y,Z])\cong\mathcal C(W,[X,[Y,Z]]),
\end{aligned}
$$

and the Yoneda lemma applies again.
:::

:::{prf:proposition} Limits, colimits, and braidings
:label: prop-closed-monoidal-categories-and-limits

Let $\mathcal C$ be a closed monoidal category.

1. The functors $X\mapsto X\otimes Y$ preserve all colimits, and the functors $Z\mapsto[Y,Z]$ preserve all limits.
1. Let $\mathcal C$ be braided. Then $\mathcal C$ is biclosed, and the tensor product preserves colimits in each variable. For every object $Z$ the functor $[-,Z]\colon\mathcal C^{\mathrm{op}}\to\mathcal C$ preserves all limits, so it sends colimits in $\mathcal C$ to limits in $\mathcal C$.

:::

:::{prf:proof}
(1) Left adjoints preserve colimits and right adjoints preserve limits by {prf:ref}`thm-adjoints-preserve-limits`.

(2) The braiding is a natural isomorphism from $Y\mapsto X\otimes Y$ to $Y\mapsto Y\otimes X$, so the first functor has the right adjoint $Z\mapsto[X,Z]$ and preserves colimits. There are natural bijections

$$
\mathcal C(X,[Y,Z])\cong\mathcal C(X\otimes Y,Z)\cong\mathcal C(Y\otimes X,Z)\cong\mathcal C(Y,[X,Z]).
$$

So the functor $[-,Z]\colon\mathcal C^{\mathrm{op}}\to\mathcal C$ is a right adjoint of $[-,Z]^{\mathrm{op}}\colon\mathcal C\to\mathcal C^{\mathrm{op}}$, and it preserves limits by {prf:ref}`thm-adjoints-preserve-limits`. Limits in $\mathcal C^{\mathrm{op}}$ are colimits in $\mathcal C$.
:::

:::{prf:theorem} A closed category is enriched in itself
:label: thm-closed-category-self-enriched

Let $\mathcal C$ be a closed monoidal category. The objects of $\mathcal C$ are the objects of a $\mathcal C$-category with the hom-objects $[X,Y]$. The composition $M\colon[Y,Z]\otimes[X,Y]\to[X,Z]$ and the identities $j_X\colon I\to[X,X]$ correspond to the morphisms

$$
\begin{gathered}
([Y,Z]\otimes[X,Y])\otimes X\xrightarrow{\alpha}[Y,Z]\otimes([X,Y]\otimes X)\xrightarrow{1\otimes\mathrm{ev}}[Y,Z]\otimes Y\xrightarrow{\mathrm{ev}}Z,\\
\lambda_X\colon I\otimes X\to X.
\end{gathered}
$$

The bijections of {prf:ref}`prop-internal-hom-basic`(2) are an isomorphism of $\mathcal C$ with the underlying category. In particular $[X,X]$ is a monoid in $\mathcal C$ for every object $X$.
:::

:::{prf:proof}
We omit the associators and unitors, as in {prf:ref}`cor-omission-of-associators`. By definition $\mathrm{ev}(M\otimes1)=\mathrm{ev}(1\otimes\mathrm{ev})$ and $\mathrm{ev}(j_X\otimes1)=1_X$. We compare the morphisms that correspond to the two sides of every axiom. For the associativity,

$$
\begin{aligned}
\mathrm{ev}\,(M(M\otimes1)\otimes1)&=\mathrm{ev}\,(1\otimes\mathrm{ev})(M\otimes1\otimes1)=\mathrm{ev}\,(M\otimes1)(1\otimes1\otimes\mathrm{ev})\\
&=\mathrm{ev}\,(1\otimes\mathrm{ev})(1\otimes1\otimes\mathrm{ev}),\\
\mathrm{ev}\,(M(1\otimes M)\otimes1)&=\mathrm{ev}\,(1\otimes\mathrm{ev})(1\otimes M\otimes1)=\mathrm{ev}\,(1\otimes\mathrm{ev})(1\otimes1\otimes\mathrm{ev}).
\end{aligned}
$$

For the identities, $\mathrm{ev}(M(j_Y\otimes1)\otimes1)=\mathrm{ev}(j_Y\otimes1)\,\mathrm{ev}=\mathrm{ev}$ and $\mathrm{ev}(M(1\otimes j_X)\otimes1)=\mathrm{ev}(1\otimes\mathrm{ev}(j_X\otimes1))=\mathrm{ev}$.

Let $f\colon X\to Y$ and $g\colon Y\to Z$ be morphisms with the corresponding morphisms $f'\colon I\to[X,Y]$ and $g'\colon I\to[Y,Z]$, so that $\mathrm{ev}(f'\otimes1)=f$ and $\mathrm{ev}(g'\otimes1)=g$. Then $\mathrm{ev}(M(g'\otimes f')\otimes1)=\mathrm{ev}(g'\otimes\mathrm{ev}(f'\otimes1))=gf$. So $(gf)'=M(g'\otimes f')$, and $(1_X)'=j_X$. For $X=Y=Z$ the axioms are the laws of a monoid.
:::

## Constructions

:::{prf:theorem} Internal homs in functor categories
:label: thm-closed-functor-categories

Let $\mathcal C$ be a closed monoidal category and let $\mathcal J$ be a category. Let $\mathcal C^{\mathcal J}$ have the tensor product $(F\otimes G)(j)=F(j)\otimes G(j)$.

1. Suppose that for all functors $F,G\colon\mathcal J\to\mathcal C$ and all objects $j$ the end

   $$
   [F,G](j)=\int_{u\colon j\to k}[F(k),G(k)]
   $$

   over the coslice category $j/\mathcal J$ exists. Then there are bijections $\mathcal C^{\mathcal J}(H\otimes F,G)\cong\mathcal C^{\mathcal J}(H,[F,G])$, natural in $H$, so $\mathcal C^{\mathcal J}$ is closed. In particular, if $\mathcal J$ is small and $\mathcal C$ is complete, then $\mathcal C^{\mathcal J}$ is a closed monoidal category.
1. If $\mathcal J$ is a groupoid, then $\mathcal C^{\mathcal J}$ is closed for every closed monoidal category $\mathcal C$, with $[F,G](j)=[F(j),G(j)]$ and $[F,G](u)=[F(u^{-1}),G(u)]$ for $u\colon j\to k$.

:::

:::{prf:proof}
(1) Let $\pi_u\colon[F,G](j)\to[F(k),G(k)]$ be the universal wedge, where $u\colon j\to k$. For $w\colon i\to j$ the morphism $[F,G](w)\colon[F,G](i)\to[F,G](j)$ is determined by $\pi_u\,[F,G](w)=\pi_{uw}$. A natural transformation $t\colon H\Rightarrow[F,G]$ is a family of morphisms $t_u=\pi_ut_j\colon H(j)\to[F(k),G(k)]$ for $u\colon j\to k$ with the following two properties. It is a wedge, that is, $[F(k),G(v)]\,t_u=[F(v),G(l)]\,t_{vu}$ for $v\colon k\to l$. It is natural, that is, $t_u\,H(w)=t_{uw}$ for $w\colon i\to j$. By the second property $t_u=s_k\,H(u)$ for $s_k=t_{1_k}$, and the family $(s_k)_k$ determines $t$. For given morphisms $s_k\colon H(k)\to[F(k),G(k)]$ the family $t_u=s_kH(u)$ has the second property, and it has the first one if and only if

$$
[F(k),G(v)]\,s_k=[F(v),G(l)]\,s_l\,H(v)\colon H(k)\to[F(k),G(l)]
$$

for all $v\colon k\to l$. Let $s'_k\colon H(k)\otimes F(k)\to G(k)$ correspond to $s_k$. The two sides correspond to $G(v)s'_k$ and $s'_l(H(v)\otimes F(v))$. So the condition says that $(s'_k)_k$ is a natural transformation $H\otimes F\Rightarrow G$.

(2) The same computation applies more directly. A family of morphisms $s_k\colon H(k)\to[F(k),G(k)]$ is a natural transformation $H\Rightarrow[F,G]$ if and only if $[F(v^{-1}),G(v)]\,s_k=s_l\,H(v)$ for all $v\colon k\to l$. By composition with the isomorphism $[F(v),G(l)]$ this is the equation above.
:::

The proof of part (1) gives the bijections for two given functors $F$ and $G$ as soon as the ends for this pair exist. If $\mathcal C$ is the category of sets, then part (1) for the category $\mathcal J=\mathcal A^{\mathrm{op}}$ is the construction of exponentials of presheaves in {prf:ref}`thm-presheaf-exponentials`.

:::{prf:proposition} Equivalences and subcategories
:label: prop-transport-of-closed-structures

1. Let $F\colon\mathcal C\to\mathcal D$ be a strong monoidal functor that is an equivalence of categories, and let $G\colon\mathcal D\to\mathcal C$ be a quasi-inverse of $F$. If $\mathcal D$ is closed, then so is $\mathcal C$, with the internal homs $[Y,Z]=G([FY,FZ])$.
1. Let $\mathcal C$ be closed, and let $\mathcal C_0$ be a full subcategory of $\mathcal C$ that contains $I$, that contains $X\otimes Y$ for all $X,Y\in\mathcal C_0$, and that contains $[Y,Z]$ for all $Y,Z\in\mathcal C_0$. Then $\mathcal C_0$ is a closed monoidal category with the internal homs of $\mathcal C$.

:::

:::{prf:proof}
(1) Let $Y$ and $Z$ be objects of $\mathcal C$ and let $E=G([FY,FZ])$, so $FE\cong[FY,FZ]$. The functor $F$ is fully faithful by {prf:ref}`thm-equivalence-criterion`. For every object $X$ of $\mathcal C$ we have the bijections

$$
\begin{aligned}
\mathcal C(X,E)&\cong\mathcal D(FX,FE)\cong\mathcal D(FX,[FY,FZ])\\
&\cong\mathcal D(FX\otimes FY,FZ)\cong\mathcal D(F(X\otimes Y),FZ)\cong\mathcal C(X\otimes Y,Z),
\end{aligned}
$$

which are natural in $X$. So $E$ is an internal hom of $Y$ and $Z$.

(2) The adjunction bijections of $\mathcal C$ restrict to objects of the full subcategory $\mathcal C_0$.
:::

:::{prf:proposition} Cartesian closed categories with a zero object
:label: prop-cartesian-closed-zero-object

Let $\mathcal C$ be a Cartesian closed category in which an initial object is isomorphic to the terminal object. Then for any two objects $X$ and $Y$ there is exactly one morphism $X\to Y$. So $\mathcal C$ is equivalent to the category with one object and one morphism.
:::

:::{prf:proof}
Let $0$ be initial and $1$ terminal, with $0\cong1$. Then $X\cong1\times X\cong0\times X$, and $0\times X$ is initial by {prf:ref}`prop-cartesian-closed-categories`(1). So every object is initial.
:::

In particular, the category of groups and the category of modules over a nonzero ring are not Cartesian closed.

:::{prf:example} Modules, bimodules, and ordered sets
:label: ex-closed-monoidal-categories

1. The category of sets with the Cartesian product is closed, and $[Y,Z]$ is the set of maps $Y\to Z$.
1. Let $R$ be a commutative ring. The category of $R$-modules with the tensor product is closed, and $[M,N]$ is the module $\operatorname{Hom}_R(M,N)$ of linear maps. The monoid $[M,M]$ of {prf:ref}`thm-closed-category-self-enriched` is the algebra of endomorphisms.
1. Let $R$ be a ring. The category of $(R,R)$-bimodules with the tensor product $\otimes_R$ is biclosed. A right adjoint of $M\mapsto M\otimes_RN$ sends $P$ to the bimodule of homomorphisms $N\to P$ of right $R$-modules, and a right adjoint of $N\mapsto M\otimes_RN$ sends $P$ to the bimodule of homomorphisms $M\to P$ of left $R$-modules. In general these two bimodules are different for $M=N$.
1. An ordered set with finite meets, regarded as a category, has the Cartesian tensor product $x\wedge y$. It is closed if and only if for all $y$ and $z$ there is a greatest element $x$ with $x\wedge y\leq z$. If it also has finite joins, then this says that it is a Heyting algebra, and $[y,z]$ is the implication $y\to z$.
1. Let $\mathcal V$ be the set $[0,\infty]$ with one morphism $a\to b$ if $a\geq b$ and with the tensor product $a+b$. It is closed with $[b,c]=\max(c-b,0)$ for $b<\infty$ and with $[\infty,c]=0$.
1. Let $G$ be a group and let $k$ be a field. By {prf:ref}`thm-closed-functor-categories`(2) the category of $k$-linear representations of $G$ is closed, and $[V,W]$ is the space of all linear maps $f\colon V\to W$ with the action $(gf)(v)=g\,f(g^{-1}v)$.

:::

% history

Kelly's book treats closed and biclosed monoidal categories in the first chapter, with sets, modules, bimodules, and ordered sets as examples, and it constructs the enrichment of a closed symmetric monoidal category in itself (Sections 1.5 and 1.6 of {cite}`Kelly2005`). Johnson and Yau give the definition for symmetric monoidal categories (Definition 1.2.33 of {cite}`JohnsonYau2020`). Janelidze and Kelly describe the enrichment in itself as a special case of the category that belongs to a closed action (Section 2 of {cite}`JanelidzeKelly2001`).

% formalisation-note

In Mathlib, closed monoidal categories are in `Mathlib/CategoryTheory/Monoidal/Closed/Basic.lean` by Kim Morrison, Bhavik Mehta, Daniel Carranza, and Joël Riou, and further files of the same folder contain the enrichment by Carranza and Riou and functor categories by Riou, Dagur Asgeirsson, and Antoine Labelle. Mathlib requires that the functors $Y\mapsto X\otimes Y$ have right adjoints. So its internal homs in $\mathcal C$ are the internal homs of this page in the reversed monoidal category $\mathcal C^{\mathrm{rev}}$, and for a braided monoidal category the two notions agree by {prf:ref}`prop-closed-monoidal-categories-and-limits`(2). Of {prf:ref}`ex-closed-monoidal-categories` the links cover only the first part.
