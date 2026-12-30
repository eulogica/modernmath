(sec-additive-monoidal-categories)=
# Additive monoidal categories and colimits

In many monoidal categories the morphisms between two objects form an abelian group or a module, and the tensor product of morphisms is bilinear. Then the tensor product distributes over finite direct sums. More generally, a tensor product that preserves colimits in each variable is compatible with colimits in both variables together.

Modules over a commutative ring, representations of groups, and complexes of abelian groups are examples. The endomorphisms of the unit object form a commutative ring, which acts on all morphisms, and in the category of modules this ring is the ring of scalars. The page also contains a formula for the tensor product of two cokernels, which generalises the formula for the tensor product of two quotients of a ring. An object is flat if the tensor products with it preserve finite limits and finite colimits.

This page contains the following statements.

* {prf:ref}`prop-scalars-of-a-monoidal-category` contains the commutative monoid of endomorphisms of the unit object and its actions.
* {prf:ref}`def-additive-monoidal-category` introduces preadditive and linear monoidal categories, {prf:ref}`prop-additive-monoidal-categories-basic` contains the distributivity, and {prf:ref}`rem-linear-structures-and-scalars` describes linear structures by scalars.
* {prf:ref}`thm-tensor-products-of-colimits` is about tensor products of colimits, and {prf:ref}`thm-tensor-products-of-cokernels` is about tensor products of cokernels.
* {prf:ref}`def-flat-object` and {prf:ref}`prop-flat-objects` treat flat objects.
* {prf:ref}`ex-additive-monoidal-categories` contains modules, quotients of rings, and representations.

In what follows, $\mathcal C$ is a monoidal category with the structural isomorphisms $\alpha$, $\lambda$, and $\rho$ and with the unit object $I$.

## Scalars and bilinear tensor products

:::{prf:proposition} Endomorphisms of the unit object
:label: prop-scalars-of-a-monoidal-category

For $s\in\mathcal C(I,I)$ and $f\colon X\to Y$ let $s\cdot f=\lambda_Y(s\otimes f)\lambda_X^{-1}$ and $f\cdot s=\rho_Y(f\otimes s)\rho_X^{-1}$.

1. The monoid $\mathcal C(I,I)$ is commutative, and $s\cdot t=st=t\cdot s$ for $s,t\in\mathcal C(I,I)$.
1. For all $s,t\in\mathcal C(I,I)$ and all morphisms $f\colon X\to Y$, $g\colon Y\to Z$, and $h\colon X'\to Y'$ we have

   $$
   \begin{gathered}
   1_I\cdot f=f,\qquad(st)\cdot f=s\cdot(t\cdot f),\\
   s\cdot(gf)=(s\cdot g)f=g(s\cdot f),\qquad(s\cdot f)\otimes h=s\cdot(f\otimes h),\\
   (f\cdot s)\otimes h=f\otimes(s\cdot h),\qquad f\otimes(h\cdot s)=(f\otimes h)\cdot s.
   \end{gathered}
   $$
1. If $\mathcal C$ is braided, then $s\cdot f=f\cdot s$ for all $s$ and $f$.

:::

:::{prf:proof}
We use $\lambda_I=\rho_I$, $\lambda_{X\otimes Y}\alpha_{I,X,Y}=\lambda_X\otimes1_Y$, and $\rho_{X\otimes Y}=(1_X\otimes\rho_Y)\alpha_{X,Y,I}$, which hold by {prf:ref}`thm-bicategory-unit-coherence` and {prf:ref}`prop-bicategories-and-monoidal-categories`.

(1) By the naturality of $\lambda$ and $\rho$ we have $\lambda_I(1\otimes t)=t\lambda_I$ and $\lambda_I(s\otimes1)=\rho_I(s\otimes1)=s\rho_I=s\lambda_I$. So $\lambda_I(s\otimes t)\lambda_I^{-1}$ is equal to $\lambda_I(s\otimes1)(1\otimes t)\lambda_I^{-1}=st$ and to $\lambda_I(1\otimes t)(s\otimes1)\lambda_I^{-1}=ts$. So $s\cdot t=st=ts$, and this is also the product $t\cdot s$ of both kinds.

(2) The equations for $1_I\cdot f$, $(st)\cdot f$, and $s\cdot(gf)$ follow from the functoriality of the tensor product and the naturality of $\lambda$. Moreover $s\cdot(f\otimes h)=\lambda_{Y\otimes Y'}\,\alpha\,((s\otimes f)\otimes h)\,\alpha^{-1}\,\lambda_{X\otimes X'}^{-1}=(\lambda_Y\otimes1)((s\otimes f)\otimes h)(\lambda_X^{-1}\otimes1)=(s\cdot f)\otimes h$, and the equation $f\otimes(h\cdot s)=(f\otimes h)\cdot s$ is similar with $\rho$. By the triangle identity

$$
\begin{aligned}
f\otimes(s\cdot h)&=(1_Y\otimes\lambda_{Y'})\,\alpha\,((f\otimes s)\otimes h)\,\alpha^{-1}\,(1_X\otimes\lambda_{X'}^{-1})\\
&=(\rho_Y\otimes1)((f\otimes s)\otimes h)(\rho_X^{-1}\otimes1)=(f\cdot s)\otimes h.
\end{aligned}
$$

(3) By {prf:ref}`prop-braiding-equations` we have $\rho_Y=\lambda_Y\,c_{Y,I}$. So $f\cdot s=\lambda_Y\,c_{Y,I}(f\otimes s)\,c_{X,I}^{-1}\lambda_X^{-1}=\lambda_Y(s\otimes f)\lambda_X^{-1}=s\cdot f$.
:::

:::{prf:definition} Additive monoidal category
:label: def-additive-monoidal-category

A *preadditive monoidal category* is a monoidal category $\mathcal C$ that is preadditive and for which the maps

$$
\mathcal C(X,Y)\times\mathcal C(X',Y')\to\mathcal C(X\otimes X',Y\otimes Y'),\qquad(f,g)\mapsto f\otimes g,
$$

are additive in $f$ and in $g$. It is an *additive monoidal category* if $\mathcal C$ is an additive category. Let $k$ be a commutative ring. The preadditive monoidal category $\mathcal C$ is *$k$-linear* if its groups of morphisms are $k$-modules for which the composition and the maps $(f,g)\mapsto f\otimes g$ are $k$-bilinear.
:::

:::{prf:proposition} Distributivity and faithful functors
:label: prop-additive-monoidal-categories-basic

1. Let $\mathcal C$ be a preadditive monoidal category. The functors $X\otimes-$ and $-\otimes X$ are additive. So they preserve zero objects and finite direct sums, and

   $$
   X\otimes\bigoplus_{i=1}^nY_i\cong\bigoplus_{i=1}^n(X\otimes Y_i),\qquad\Bigl(\bigoplus_{i=1}^nY_i\Bigr)\otimes X\cong\bigoplus_{i=1}^n(Y_i\otimes X).
   $$
1. Let $\mathcal C$ be a preadditive monoidal category, let $\mathcal D$ be a monoidal category that is preadditive, and let $F\colon\mathcal D\to\mathcal C$ be a faithful strong monoidal functor that is additive. Then $\mathcal D$ is a preadditive monoidal category. If moreover $\mathcal C$ is $k$-linear, the groups of morphisms of $\mathcal D$ are $k$-modules with $k$-bilinear composition, and $F$ is $k$-linear on morphisms, then $\mathcal D$ is $k$-linear.

:::

:::{prf:proof}
(1) An additive functor preserves the equations that characterise zero objects and biproducts in {prf:ref}`def-additive-category`.

(2) We have $F(f\otimes g)=\mu^F(Ff\otimes Fg)(\mu^F)^{-1}$, and this expression is additive, or $k$-bilinear, in $f$ and $g$. Since $F$ is faithful, the assertion follows.
:::

:::{prf:remark} Linear structures and scalars
:label: rem-linear-structures-and-scalars

Let $\mathcal C$ be a preadditive monoidal category. By {prf:ref}`prop-scalars-of-a-monoidal-category`(1) the ring $\mathcal C(I,I)$ is commutative. The structures of a $k$-linear monoidal category on $\mathcal C$ correspond to the homomorphisms of rings $\varphi\colon k\to\mathcal C(I,I)$ with $\varphi(r)\cdot f=f\cdot\varphi(r)$ for all $r\in k$ and all morphisms $f$. For a $k$-linear structure let $\varphi(r)=r1_I$. Then $\varphi$ is a homomorphism of rings, and $\varphi(r)\cdot f=\lambda(r1_I\otimes f)\lambda^{-1}=rf$, and similarly $f\cdot\varphi(r)=rf$. So $\varphi$ determines the linear structure. Conversely, for a homomorphism $\varphi$ with the stated property let $rf=\varphi(r)\cdot f$. By {prf:ref}`prop-scalars-of-a-monoidal-category`(2) this gives $k$-modules with a bilinear composition and with $(rf)\otimes h=r(f\otimes h)$, and

$$
f\otimes(rh)=f\otimes(\varphi(r)\cdot h)=(f\cdot\varphi(r))\otimes h=(\varphi(r)\cdot f)\otimes h=r(f\otimes h).
$$

In particular, by {prf:ref}`prop-scalars-of-a-monoidal-category`(3) a braided preadditive monoidal category is $\mathcal C(I,I)$-linear.
:::

## Colimits

:::{prf:theorem} Tensor products of colimits
:label: thm-tensor-products-of-colimits

1. Let $F\colon\mathcal J\to\mathcal C$ and $G\colon\mathcal K\to\mathcal C$ be functors with the colimit cones $x_j\colon F(j)\to X$ and $y_k\colon G(k)\to Y$. Suppose that for every object $Z$ of $\mathcal C$ the functor $-\otimes Z$ preserves the colimit of $F$ and the functor $Z\otimes-$ preserves the colimit of $G$. Then the morphisms $x_j\otimes y_k$ are a colimit cone of the functor $\mathcal J\times\mathcal K\to\mathcal C$ with $(j,k)\mapsto F(j)\otimes G(k)$. So

   $$
   \operatorname*{colim}_{j,k}F(j)\otimes G(k)\cong\operatorname*{colim}_jF(j)\otimes\operatorname*{colim}_kG(k).
   $$
1. If moreover $\mathcal J=\mathcal K$ is small and sifted, then the morphisms $x_j\otimes y_j$ are a colimit cone of the functor $j\mapsto F(j)\otimes G(j)$.
1. Let $\mathcal C$ be braided. Then $X\otimes-$ preserves the colimit of a functor if and only if $-\otimes X$ preserves it, and the same holds for limits.

:::

:::{prf:proof}
(1) Let $(z_{j,k}\colon F(j)\otimes G(k)\to W)$ be a cone. For every $k$ there is a unique morphism $z_k\colon X\otimes G(k)\to W$ with $z_k(x_j\otimes1)=z_{j,k}$ for all $j$. For $v\colon k\to l$ the morphisms $z_l(1\otimes G(v))$ and $z_k$ have the same composites with all $x_j\otimes1$, so they are equal. Hence there is a unique morphism $z\colon X\otimes Y\to W$ with $z(1\otimes y_k)=z_k$ for all $k$. It is the unique morphism with $z(x_j\otimes y_k)=z_{j,k}$ for all $j$ and $k$.

(2) The diagonal functor $\mathcal J\to\mathcal J\times\mathcal J$ is final by {prf:ref}`def-sifted-category`, so the assertion follows from (1) and {prf:ref}`thm-final-functor-colimits`.

(3) The braiding is a natural isomorphism between the functors $X\otimes-$ and $-\otimes X$.
:::

The proof of (1) uses only that the functors $-\otimes G(k)$ preserve the colimit of $F$ and that $X\otimes-$ preserves the colimit of $G$.

:::{prf:theorem} Tensor products of cokernels
:label: thm-tensor-products-of-cokernels

Let $\mathcal C$ be a preadditive monoidal category. As in a category with a zero object, a *cokernel* of $f$ is a coequaliser of $f$ and the zero morphism. Let $q_1\colon Y_1\to Z_1$ be a cokernel of $f_1\colon X_1\to Y_1$, and let $q_2\colon Y_2\to Z_2$ be a cokernel of $f_2\colon X_2\to Y_2$. Suppose that $-\otimes X_2$ and $-\otimes Y_2$ preserve the cokernel of $f_1$, that $Z_1\otimes-$ preserves the cokernel of $f_2$, and that the direct sum $(X_1\otimes Y_2)\oplus(Y_1\otimes X_2)$ exists. Then $q_1\otimes q_2\colon Y_1\otimes Y_2\to Z_1\otimes Z_2$ is a cokernel of the morphism

$$
(X_1\otimes Y_2)\oplus(Y_1\otimes X_2)\to Y_1\otimes Y_2
$$

with the components $f_1\otimes1_{Y_2}$ and $1_{Y_1}\otimes f_2$.
:::

:::{prf:proof}
We have $(q_1\otimes q_2)(f_1\otimes1)=0$ and $(q_1\otimes q_2)(1\otimes f_2)=0$. Let $h\colon Y_1\otimes Y_2\to W$ be a morphism whose composite with the morphism in the statement is $0$, that is, $h(f_1\otimes1_{Y_2})=0$ and $h(1_{Y_1}\otimes f_2)=0$. We have to show that $h$ factors uniquely through $q_1\otimes q_2$. Since $q_1\otimes1_{Y_2}$ is a cokernel of $f_1\otimes1_{Y_2}$, there is a unique morphism $h'\colon Z_1\otimes Y_2\to W$ with $h'(q_1\otimes1_{Y_2})=h$. Then

$$
h'(1_{Z_1}\otimes f_2)(q_1\otimes1_{X_2})=h'(q_1\otimes1_{Y_2})(1_{Y_1}\otimes f_2)=h(1_{Y_1}\otimes f_2)=0.
$$

The morphism $q_1\otimes1_{X_2}$ is an epimorphism, because it is a cokernel of $f_1\otimes1_{X_2}$. So $h'(1_{Z_1}\otimes f_2)=0$, and there is a unique morphism $h''\colon Z_1\otimes Z_2\to W$ with $h''(1_{Z_1}\otimes q_2)=h'$. It is the unique morphism with $h''(q_1\otimes q_2)=h$, since $q_1\otimes1_{Y_2}$ and $1_{Z_1}\otimes q_2$ are epimorphisms.
:::

## Flat objects

:::{prf:definition} Flat object
:label: def-flat-object

Let $\mathcal C$ be a monoidal category. An object $X$ of $\mathcal C$ is *flat* if the functors $X\otimes-$ and $-\otimes X$ from $\mathcal C$ to $\mathcal C$ preserve all finite limits and all finite colimits that exist in $\mathcal C$.
:::

If $\mathcal C$ is a preadditive monoidal category and an abelian category, then $X$ is flat if and only if both functors are exact ({prf:ref}`def-exact-functor-abelian`). For the category of modules over a commutative ring this is the usual notion ({prf:ref}`def-flat-module`).

:::{prf:proposition} Properties of flat objects
:label: prop-flat-objects

Let $\mathcal C$ be a monoidal category.

1. The object $I$ is flat. If $X$ and $Y$ are flat, then so is $X\otimes Y$. A retract of a flat object is flat.
1. Let $\mathcal C$ be a preadditive monoidal category and an abelian category. A finite direct sum is flat if and only if all its summands are flat. If moreover $\mathcal C$ satisfies AB 5) and the functors $X\otimes-$ and $-\otimes X$ preserve filtered colimits for every object $X$, then filtered colimits and small coproducts of flat objects are flat.
1. Let $\mathcal C$ be as in the first sentence of (2). Suppose that there are a functor $L\colon\mathcal C\to\mathcal C$ with $L(0)=0$ whose values are flat objects, and a natural transformation $L\to1_{\mathcal C}$ whose components are epimorphisms. Then every object $X$ has an exact sequence $\cdots\to L_1(X)\to L_0(X)\to X\to0$ with flat objects $L_n(X)$ that is natural in $X$.

:::

:::{prf:proof}
(1) The functors $I\otimes-$ and $-\otimes I$ are isomorphic to the identity functor. The functor $(X\otimes Y)\otimes-$ is isomorphic to the composite of $Y\otimes-$ and $X\otimes-$, and similarly for $-\otimes(X\otimes Y)$. Let $X'$ be a retract of $X$, and let $F$ be a finite diagram with a limit $L$ and the projections $L\to F(j)$. For every object $T$ the map $\mathcal C(T,X'\otimes L)\to\lim_j\mathcal C(T,X'\otimes F(j))$ is a retract of the same map for $X$, which is bijective. So it is bijective, and $X'\otimes L$ is a limit of the objects $X'\otimes F(j)$. The same argument applies to colimits and to the functor $-\otimes X'$.

(2) The functor $(X\oplus Y)\otimes-$ is isomorphic to the direct sum of $X\otimes-$ and $Y\otimes-$ by {prf:ref}`prop-additive-monoidal-categories-basic`, and a direct sum of exact functors is exact. The summands are retracts of the direct sum. Let $X$ be a filtered colimit of flat objects $X_j$. The functor $X\otimes-$ is the filtered colimit of the functors $X_j\otimes-$, and so it is exact by AB 5) ({prf:ref}`thm-equivalent-forms-of-ab5`). A small coproduct is the filtered colimit of its finite partial sums.

(3) This is {prf:ref}`thm-functorial-left-resolutions`(1).
:::

:::{prf:example} Modules and representations
:label: ex-additive-monoidal-categories

1. Let $k$ be a commutative ring. The category of $k$-modules is a $k$-linear additive monoidal category. The ring of endomorphisms of the unit object $k$ is $k$, and {prf:ref}`rem-linear-structures-and-scalars` gives the usual $k$-linear structure. The category is closed, so by {prf:ref}`prop-closed-monoidal-categories-and-limits` the tensor product preserves all colimits in each variable.
1. Let $\mathfrak a$ and $\mathfrak b$ be ideals of $k$. {prf:ref}`thm-tensor-products-of-cokernels` for the inclusions $\mathfrak a\to k$ and $\mathfrak b\to k$ shows that $k/\mathfrak a\otimes_kk/\mathfrak b$ is a cokernel of $\mathfrak a\oplus\mathfrak b\to k$, so it is isomorphic to $k/(\mathfrak a+\mathfrak b)$.
1. If $\mathcal C$ is a $k$-linear monoidal category and $\mathcal J$ is a category, then so is the category of functors $\mathcal J\to\mathcal C$ with the tensor product $(F\otimes G)(j)=F(j)\otimes G(j)$. For a group $\mathcal J$ and the category $\mathcal C$ of modules this is the category of $k$-linear representations. Its ring of endomorphisms of the unit object is $k$.
1. The category of abelian groups with the tensor product $A\oplus B$ is a monoidal category and an additive category, but it is not an additive monoidal category, because $(f,g)\mapsto f\oplus g$ is not additive in $f$ for fixed $g\neq0$.

:::

% history

Müger's survey requires that the tensor product of morphisms in an additive or linear monoidal category is bilinear, and it derives from the Eckmann–Hilton argument that the endomorphisms of the unit object form a commutative ring (Sections 1.2 and 1.6 of {cite}`Mueger2010`). Brandenburg studies symmetric monoidal categories whose tensor product preserves colimits in each variable as analogues of commutative rings, with the preservation of coproducts as the distributive law (Section 3.1 of {cite}`Brandenburg2014`).

% formalisation-note

In Mathlib, preadditive and linear monoidal categories are in `Mathlib/CategoryTheory/Monoidal/Preadditive.lean` and `Mathlib/CategoryTheory/Monoidal/Linear.lean` by Kim Morrison. Tensor products of colimits and of cokernels are in `Mathlib/CategoryTheory/Monoidal/Limits/Colimits.lean` and `Mathlib/CategoryTheory/Monoidal/Limits/Cokernels.lean` by Joël Riou, and the case of a braided category is in `Mathlib/CategoryTheory/Monoidal/Limits/Preserves.lean` by Robin Carlier. Flat objects are in `Mathlib/CategoryTheory/Abelian/Flat/Basic.lean`, also by Joël Riou. The links do not cover {prf:ref}`prop-scalars-of-a-monoidal-category`, the second part of {prf:ref}`prop-flat-objects`, and {prf:ref}`ex-additive-monoidal-categories`.
