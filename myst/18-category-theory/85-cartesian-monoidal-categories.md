(sec-cartesian-monoidal-categories)=
# Cartesian monoidal categories

A monoidal category is Cartesian if the tensor product of two objects is their product and the unit object is a terminal object. In such a category every morphism can be copied and deleted: every object has a diagonal and a morphism to the unit object, and these are natural. This property distinguishes Cartesian monoidal categories among all symmetric monoidal categories.

For example, sets with the Cartesian product and spaces with the product topology form Cartesian monoidal categories, but vector spaces with the tensor product do not. In a Cartesian monoidal category the braiding is determined by the products, and every functor between Cartesian monoidal categories is compatible with the tensor products in one direction.

This page contains the following statements.

* {prf:ref}`def-cartesian-monoidal-category` introduces Cartesian and semicartesian monoidal categories, and {prf:ref}`prop-cartesian-monoidal-categories-basic` contains the projections and the braiding.
* {prf:ref}`thm-functors-of-cartesian-monoidal-categories` describes functors between Cartesian monoidal categories.
* {prf:ref}`thm-comonoids-in-cartesian-categories` shows that comonoids are only objects, and {prf:ref}`thm-cartesian-categories-and-comonoids` characterises Cartesian monoidal categories by comonoids.
* {prf:ref}`prop-constructions-of-cartesian-monoidal-categories` contains slice categories, functor categories, and the dual case of coproducts.
* {prf:ref}`ex-cartesian-monoidal-categories` contains sets, ordered sets, and semicartesian categories.

## Projections

:::{prf:definition} Cartesian monoidal category
:label: def-cartesian-monoidal-category

A monoidal category $\mathcal C$ is *semicartesian* if the unit object $I$ is a terminal object. Then we write $!_X\colon X\to I$ for the morphism to the unit object, and

$$
p_{X,Y}=\rho_X(1_X\otimes{!_Y})\colon X\otimes Y\to X,\qquad q_{X,Y}=\lambda_Y({!_X}\otimes1_Y)\colon X\otimes Y\to Y
$$

for the *projections*. The monoidal category $\mathcal C$ is *Cartesian* if it is semicartesian and if $X\otimes Y$ with $p_{X,Y}$ and $q_{X,Y}$ is a product of $X$ and $Y$ for all objects $X$ and $Y$.
:::

The monoidal category that a choice of finite products defines by {prf:ref}`prop-cartesian-tensor-products` is Cartesian. By part (2) of the next proposition every Cartesian monoidal category arises in this way.

:::{prf:proposition} Projections and the braiding
:label: prop-cartesian-monoidal-categories-basic

1. In a semicartesian monoidal category the projections are natural in $X$ and $Y$, and

   $$
   \begin{gathered}
   p_{X,Y\otimes Z}\,\alpha_{X,Y,Z}=p_{X,Y}\,p_{X\otimes Y,Z},\qquad q_{X,Y\otimes Z}\,\alpha_{X,Y,Z}=q_{X,Y}\otimes1_Z,\\
   q_{Y,Z}\,q_{X,Y\otimes Z}\,\alpha_{X,Y,Z}=q_{X\otimes Y,Z},\qquad p_{X,I}=\rho_X,\qquad q_{I,Y}=\lambda_Y.
   \end{gathered}
   $$
1. In a Cartesian monoidal category the associators and the unitors are the canonical isomorphisms between products. So the monoidal structure is that of {prf:ref}`prop-cartesian-tensor-products` for the products $(X\otimes Y,p_{X,Y},q_{X,Y})$ and the terminal object $I$.
1. If $c$ is a braiding of a semicartesian monoidal category, then $p_{Y,X}\,c_{X,Y}=q_{X,Y}$ and $q_{Y,X}\,c_{X,Y}=p_{X,Y}$. A Cartesian monoidal category has exactly one braiding, and this braiding is a symmetry.

:::

:::{prf:proof}
(1) The naturality holds because $!_{Y'}g={!_Y}$ for every morphism $g\colon Y\to Y'$. Since $I$ is terminal, $!_{Y\otimes Z}=\lambda_I({!_Y}\otimes{!_Z})$. The naturality of $\alpha$ and the triangle identity give

$$
\begin{aligned}
p_{X,Y\otimes Z}\,\alpha&=\rho_X(1_X\otimes\lambda_I)\,\alpha_{X,I,I}\,((1_X\otimes{!_Y})\otimes{!_Z})\\
&=\rho_X(\rho_X\otimes1_I)((1_X\otimes{!_Y})\otimes{!_Z})=\rho_X(p_{X,Y}\otimes{!_Z}),
\end{aligned}
$$

and this is $p_{X,Y}\,p_{X\otimes Y,Z}$. We have $\lambda_{Y\otimes Z}\,\alpha_{I,Y,Z}=\lambda_Y\otimes1_Z$ by {prf:ref}`thm-bicategory-unit-coherence` and {prf:ref}`prop-bicategories-and-monoidal-categories`. So $q_{X,Y\otimes Z}\,\alpha=\lambda_{Y\otimes Z}\,\alpha_{I,Y,Z}\,(({!_X}\otimes1_Y)\otimes1_Z)=q_{X,Y}\otimes1_Z$. Composition with $q_{Y,Z}$ gives $q_{X\otimes Y,Z}$ by the naturality. The last two equations hold because $!_I=1_I$.

(2) By (1) the components of the associator and of the unitors are the projections to the factors.

(3) We have $p_{Y,X}\,c_{X,Y}=\rho_Y(1_Y\otimes{!_X})\,c_{X,Y}=\rho_Y\,c_{I,Y}\,({!_X}\otimes1_Y)=\lambda_Y({!_X}\otimes1_Y)=q_{X,Y}$ by {prf:ref}`prop-braiding-equations`, and the other equation is similar. In a Cartesian monoidal category these two equations determine $c_{X,Y}$. Conversely, the morphisms with these components are natural isomorphisms with $c_{Y,X}\,c_{X,Y}=1$. In the two equations of {prf:ref}`def-braided-monoidal-category` both sides have the same components, namely the projections of $X\otimes Y\otimes Z$ in the changed order.
:::

:::{prf:theorem} Functors between Cartesian monoidal categories
:label: thm-functors-of-cartesian-monoidal-categories

Let $\mathcal C$ and $\mathcal D$ be Cartesian monoidal categories, and let $F\colon\mathcal C\to\mathcal D$ be a functor.

1. The functor $F$ has exactly one structure of an oplax monoidal functor. The comparison maps are $d^F={!}\colon F(I)\to I$ and the morphisms $\delta^F_{X,Y}\colon F(X\otimes Y)\to FX\otimes FY$ with the components $F(p_{X,Y})$ and $F(q_{X,Y})$.
1. The functor $F$ has a structure of a strong monoidal functor if and only if it preserves finite products. In this case the structure is unique, and $F$ is braided.
1. Every natural transformation between functors $\mathcal C\to\mathcal D$ that preserve finite products is monoidal.

:::

:::{prf:proof}
(1) Let $(d,\delta)$ be an oplax monoidal structure. Then $d={!}$. By the naturality of $\delta$ and the axiom for the unit

$$
\begin{aligned}
p_{FX,FY}\,\delta_{X,Y}&=\rho_{FX}\,(1\otimes d\,F({!_Y}))\,\delta_{X,Y}\\
&=\rho_{FX}(1\otimes d)\,\delta_{X,I}\,F(1_X\otimes{!_Y})\\
&=F(\rho_X)\,F(1_X\otimes{!_Y})=F(p_{X,Y}),
\end{aligned}
$$

and similarly $q_{FX,FY}\,\delta_{X,Y}=F(q_{X,Y})$. So $\delta$ is unique. Conversely, let $d$ and $\delta$ be given as in (1). They satisfy the axioms, because by {prf:ref}`prop-cartesian-monoidal-categories-basic`(1) both sides of every axiom have the same components. For instance, both sides of the axiom for the associator have the components $F(p_{X,Y}\,p_{X\otimes Y,Z})$, $F(q_{X,Y}\,p_{X\otimes Y,Z})$, and $F(q_{X\otimes Y,Z})$.

(2) A strong monoidal structure is an oplax monoidal structure whose comparison maps are isomorphisms. By (1) there is at most one, and it exists if and only if $F(I)$ is terminal and $F(X\otimes Y)$ with $F(p_{X,Y})$ and $F(q_{X,Y})$ is a product for all $X$ and $Y$. The equation $c_{FX,FY}\,\delta_{X,Y}=\delta_{Y,X}\,F(c_{X,Y})$ holds because both sides have the components $F(q_{X,Y})$ and $F(p_{X,Y})$. So $F$ is braided.

(3) Let $\theta\colon F\Rightarrow G$ be a natural transformation. The morphisms $(\theta_X\otimes\theta_Y)\,\delta^F_{X,Y}$ and $\delta^G_{X,Y}\,\theta_{X\otimes Y}$ have the same components, by the naturality of $\theta$ with respect to the projections. The condition for the unit objects holds because $I$ is terminal.
:::

## Comonoids

:::{prf:theorem} Comonoids in a Cartesian monoidal category
:label: thm-comonoids-in-cartesian-categories

Let $\mathcal C$ be a Cartesian monoidal category. Every object $X$ has exactly one structure of a comonoid. The comultiplication is the diagonal $\Delta_X\colon X\to X\otimes X$ with $p\Delta_X=1_X=q\Delta_X$, and the counit is $!_X$. The comonoid is cocommutative, and every morphism of $\mathcal C$ is a homomorphism of comonoids. So the forgetful functor $\mathrm{Comon}(\mathcal C)\to\mathcal C$ is an isomorphism of categories.
:::

:::{prf:proof}
Let $(X,\Delta,\epsilon)$ be a comonoid. Then $\epsilon={!_X}$, and the laws for the counit say that $p\Delta=\rho_X(1\otimes\epsilon)\Delta=1_X$ and $q\Delta=\lambda_X(\epsilon\otimes1)\Delta=1_X$. Conversely, these equations define a comonoid: all three components of both sides of the coassociative law are $1_X$. By {prf:ref}`prop-cartesian-monoidal-categories-basic`(3) the components of $c_{X,X}\Delta_X$ are $1_X$, so $c_{X,X}\Delta_X=\Delta_X$. For $f\colon X\to Y$ the morphisms $\Delta_Yf$ and $(f\otimes f)\Delta_X$ have both components equal to $f$.
:::

:::{prf:theorem} Characterisation by comonoids
:label: thm-cartesian-categories-and-comonoids

Let $\mathcal C$ be a symmetric monoidal category with the symmetry $c$. The following conditions are equivalent.

1. The monoidal category $\mathcal C$ is Cartesian.
1. The forgetful functor from the category of cocommutative comonoids in $\mathcal C$ to $\mathcal C$ is an equivalence of categories.
1. Every object $X$ has a structure $(\Delta_X,\epsilon_X)$ of a comonoid such that every morphism of $\mathcal C$ is a homomorphism of comonoids and such that $\Delta_{X\otimes Y}=(1_X\otimes c_{X,Y}\otimes1_Y)(\Delta_X\otimes\Delta_Y)$ for all $X$ and $Y$.

Moreover, the category of cocommutative comonoids in an arbitrary symmetric monoidal category is a Cartesian monoidal category with the tensor product of comonoids.
:::

:::{prf:proof}
The last statement is the dual of {prf:ref}`thm-coproducts-of-commutative-monoids`. The projections there are $p$ and $q$, because the counit of a comonoid is its morphism to the terminal comonoid $I$.

(1)$\Rightarrow$(2). This is {prf:ref}`thm-comonoids-in-cartesian-categories`.

(2)$\Rightarrow$(3). Every object $X$ of $\mathcal C$ is isomorphic to the underlying object of a cocommutative comonoid. By the dual of {prf:ref}`prop-monoid-objects-basic`(2) we can transport the structure to $X$. Since the forgetful functor is full, every morphism is a homomorphism for these structures. In particular $1_{X\otimes Y}$ is a homomorphism from $X\otimes Y$ with the chosen structure to the tensor product of the comonoids $X$ and $Y$. So the two structures on $X\otimes Y$ are equal.

(3)$\Rightarrow$(1). The morphism $\epsilon_I\colon I\to I$ is a homomorphism, so $\epsilon_I\epsilon_I=\epsilon_I$. The law for the counit gives $1_I=\lambda_I(\epsilon_I\otimes1_I)\Delta_I=\epsilon_I\lambda_I\Delta_I$. Hence $\epsilon_I=\epsilon_I\epsilon_I\lambda_I\Delta_I=\epsilon_I\lambda_I\Delta_I=1_I$. If $f\colon X\to I$ is a morphism, then $f=\epsilon_If=\epsilon_X$. So $I$ is terminal, and $!_X=\epsilon_X$.

Let $f\colon Z\to X$ and $g\colon Z\to Y$ be morphisms. Then $h=(f\otimes g)\Delta_Z$ satisfies $p_{X,Y}h=\rho_X(f\otimes\epsilon_Yg)\Delta_Z=f\rho_Z(1\otimes\epsilon_Z)\Delta_Z=f$ and similarly $q_{X,Y}h=g$. For the uniqueness, we omit the associators and unitors and compute

$$
\begin{aligned}
(p_{X,Y}\otimes q_{X,Y})\Delta_{X\otimes Y}&=(1_X\otimes\epsilon_Y\otimes\epsilon_X\otimes1_Y)(1_X\otimes c_{X,Y}\otimes1_Y)(\Delta_X\otimes\Delta_Y)\\
&=(1_X\otimes\epsilon_X\otimes\epsilon_Y\otimes1_Y)(\Delta_X\otimes\Delta_Y)=1_{X\otimes Y}.
\end{aligned}
$$

So every $h\colon Z\to X\otimes Y$ satisfies $h=(p\otimes q)\Delta_{X\otimes Y}h=(ph\otimes qh)\Delta_Z$, and it is determined by $ph$ and $qh$.
:::

:::{prf:proposition} Slices, functor categories, and coproducts
:label: prop-constructions-of-cartesian-monoidal-categories

1. Let $\mathcal C$ be a category with pullbacks and let $S$ be an object. The slice category $\mathcal C/S$ is a Cartesian monoidal category with the tensor product $X\times_SY$ and the unit object $1_S$. For every morphism $f\colon T\to S$ the base change $f^*\colon\mathcal C/S\to\mathcal C/T$ is a strong monoidal functor. So it sends monoids in $\mathcal C/S$ to monoids in $\mathcal C/T$.
1. If $\mathcal C$ is a Cartesian monoidal category, then so is the category of functors $\mathcal J\to\mathcal C$ with the tensor product $(F\otimes G)(j)=F(j)\otimes G(j)$, for every category $\mathcal J$.
1. If $\mathcal C$ is a Cartesian monoidal category, then so is every full subcategory that contains all terminal objects of $\mathcal C$ and, with $X$ and $Y$, all products of $X$ and $Y$ in $\mathcal C$.
1. Let $\mathcal C$ be a category with finite coproducts. Then $\mathcal C$ is a symmetric monoidal category with the tensor product $X\amalg Y$ and with an initial object as unit object.

:::

:::{prf:proof}
(1) The object $1_S$ is terminal in $\mathcal C/S$ by {prf:ref}`prop-slice-basic`, and by {prf:ref}`thm-slice-limits` the fibre product is the product in $\mathcal C/S$. So {prf:ref}`prop-cartesian-tensor-products` gives the monoidal structure. The functor $f^*$ is a right adjoint by {prf:ref}`prop-base-change`, so it preserves products, and {prf:ref}`thm-functors-of-cartesian-monoidal-categories`(2) shows that it is strong monoidal. The last statement is {prf:ref}`thm-monoidal-functors-preserve-monoids`.

(2) Limits in functor categories are formed pointwise by {prf:ref}`prop-limits-functor-categories`, and the projections of the monoidal structure are given by the projections in $\mathcal C$.

(3) A product in $\mathcal C$ of objects of the subcategory that lies in the subcategory is a product there.

(4) The category $\mathcal C^{\mathrm{op}}$ has finite products. So it has the monoidal structure of {prf:ref}`prop-cartesian-tensor-products`, which is Cartesian and symmetric by {prf:ref}`prop-cartesian-monoidal-categories-basic`(3), and we take the opposite monoidal category.
:::

In the third part of {prf:ref}`prop-constructions-of-cartesian-monoidal-categories` it suffices that the subcategory contains $I$ and, with $X$ and $Y$, the product $X\otimes Y$.

Monoids in a category with finite coproducts are comonoids in the opposite category, which has finite products. So by the dual of {prf:ref}`thm-comonoids-in-cartesian-categories`, for the tensor product $X\amalg Y$ every object $X$ has exactly one structure of a monoid, given by the codiagonal $X\amalg X\to X$, and the forgetful functor $\mathrm{Mon}(\mathcal C)\to\mathcal C$ is an isomorphism of categories.

:::{prf:example} Sets, ordered sets, and distances
:label: ex-cartesian-monoidal-categories

1. The categories of sets, of topological spaces, of groups, and of small categories are Cartesian monoidal categories with their products. The comonoid structure on a set $X$ is given by $x\mapsto(x,x)$ and by the map to a point.
1. An ordered set with finite meets, regarded as a category, is a Cartesian monoidal category with the tensor product $x\wedge y$. Its unit object is the greatest element.
1. The set $[0,\infty]$ with one morphism $a\to b$ if $a\geq b$ and with the tensor product $a+b$ is a semicartesian symmetric monoidal category, because $0$ is terminal. It is not Cartesian, since the product of $a$ and $b$ is $\max(a,b)$.
1. Let $\mathcal C$ be a monoidal category. The slice category $\mathcal C/I$ is a semicartesian monoidal category with the tensor product $(X,f)\otimes(Y,g)=(X\otimes Y,\lambda_I(f\otimes g))$.
1. Let $R$ be a commutative ring. The monoidal category of $R$-modules with the tensor product is semicartesian only if $R=0$, because the zero module is terminal. The commutative $R$-algebras have the tensor product as their coproduct by {prf:ref}`thm-coproducts-of-commutative-monoids`. So the opposite of the category of commutative $R$-algebras is a Cartesian monoidal category with $A\otimes_RB$ as tensor product.

:::

% history

Selinger's survey describes categories with finite products as symmetric monoidal categories with natural morphisms for copying and erasing and gives a graphical language for them (Section 6.1 of {cite}`Selinger2011`). Fritz calls it well known that every object of a Cartesian monoidal category has a unique structure of a comonoid (Remark 2.4 of {cite}`Fritz2020`) and that natural comonoid structures on all objects of a symmetric monoidal category make the monoidal structure Cartesian (Remark 10.13 of {cite}`Fritz2020`). Gerhold, Lachs, and Schürmann study tensor categories whose unit object is initial, with inclusions $X\to X\otimes Y$ and $Y\to X\otimes Y$, and use them for notions of independence in non-commutative probability (Section 3 of {cite}`GerholdLachsSchuermann2022`). They note that the relation between inclusions and an initial unit object was known to specialists and that they know of no earlier reference (Remark 3.6 of {cite}`GerholdLachsSchuermann2022`).

% formalisation-note

In Mathlib, Cartesian and semicartesian monoidal categories are in `Mathlib/CategoryTheory/Monoidal/Cartesian/Basic.lean` by Kim Morrison, Simon Hudon, Adam Topaz, and Robin Carlier. The comonoids are in `Mathlib/CategoryTheory/Monoidal/Cartesian/Comon_.lean` by Kim Morrison, and slice categories are in `Mathlib/CategoryTheory/Monoidal/Cartesian/Over.lean` by Andrew Yang. The links do not cover {prf:ref}`thm-cartesian-categories-and-comonoids`, and of {prf:ref}`ex-cartesian-monoidal-categories` they cover only the small categories and the ordered sets.
