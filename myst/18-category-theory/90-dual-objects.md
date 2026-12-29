(sec-dual-objects)=
# Dual objects and rigid categories

A dual of an object of a monoidal category is an object together with an evaluation and a coevaluation morphism that behave like the pairing of a finite-dimensional vector space with its dual space and like the identity map of the space, written as a tensor. If every object has duals on both sides, then the category is called rigid.

Duals are unique if they exist, and all strong monoidal functors preserve them. An object has a dual if and only if tensoring with it has an adjoint of a special form. In the category of modules over a commutative ring the objects with duals are the finitely generated projective modules.

This page contains the following statements.

* {prf:ref}`def-dual-object` introduces dual objects and rigid categories, and {prf:ref}`thm-dual-objects-and-adjunctions` characterises them by adjunctions.
* {prf:ref}`prop-dual-objects-basic` contains uniqueness, tensor products, and the behaviour under functors.
* {prf:ref}`thm-duals-of-morphisms` describes the dual of a morphism and the functor that sends an object to its dual.
* {prf:ref}`thm-dualizable-in-closed-categories` characterises objects with a dual in a closed category.
* {prf:ref}`prop-duals-in-braided-categories` is about braided categories, {prf:ref}`prop-invertibility-from-duals` about the invertibility of monoidal natural transformations and of half-braidings, and {prf:ref}`prop-duals-in-functor-categories` about functor categories.
* {prf:ref}`ex-dual-objects` contains modules, representations, endofunctors, and Cartesian products.

In what follows, $\mathcal C$ is a monoidal category with the unit object $I$. We omit the associators and unitors from the formulas, as is allowed by {prf:ref}`cor-omission-of-associators`. The functor category $\mathcal C^{\mathcal G}$ has the tensor product $(F\otimes G)(x)=F(x)\otimes G(x)$.

:::{prf:definition} Dual object, rigid category
:label: def-dual-object

Let $X$ and $Y$ be objects of $\mathcal C$. An *exact pairing* consists of morphisms

$$
\mathrm{ev}\colon Y\otimes X\to I,\qquad\mathrm{coev}\colon I\to X\otimes Y
$$

such that

$$
(1_X\otimes\mathrm{ev})(\mathrm{coev}\otimes1_X)=1_X,\qquad(\mathrm{ev}\otimes1_Y)(1_Y\otimes\mathrm{coev})=1_Y.
$$

They are called the *evaluation* and the *coevaluation*. Then $Y$ is a *left dual* of $X$, and $X$ is a *right dual* of $Y$. A left dual of $X$ is denoted by $X^*$, with the morphisms $\mathrm{ev}_X$ and $\mathrm{coev}_X$. The category $\mathcal C$ is *left rigid* if every object has a left dual, *right rigid* if every object has a right dual, and *rigid* if it is both.
:::

The names are not uniform: in this situation $Y$ is also called a right dual of $X$.

:::{prf:theorem} Exact pairings and adjunctions
:label: thm-dual-objects-and-adjunctions

Let $\mathrm{ev}\colon Y\otimes X\to I$ be a morphism. The following statements are equivalent.

1. There is a morphism $\mathrm{coev}\colon I\to X\otimes Y$ that forms an exact pairing with $\mathrm{ev}$.
1. For all objects $Z$ and $W$ the map $\mathcal C(Z,W\otimes Y)\to\mathcal C(Z\otimes X,W)$ with $g\mapsto(1_W\otimes\mathrm{ev})(g\otimes1_X)$ is bijective.
1. For all objects $Z$ and $W$ the map $\mathcal C(Z,X\otimes W)\to\mathcal C(Y\otimes Z,W)$ with $h\mapsto(\mathrm{ev}\otimes1_W)(1_Y\otimes h)$ is bijective.

In this case $\mathrm{coev}$ is unique, and there are adjunctions $-\otimes X\dashv-\otimes Y$ and $Y\otimes-\dashv X\otimes-$. In particular, a left rigid category is a closed monoidal category with $[X,W]=W\otimes X^*$.
:::

:::{prf:proof}
(1) implies (2): The inverse map sends $f\colon Z\otimes X\to W$ to $(f\otimes1_Y)(1_Z\otimes\mathrm{coev})$. The composites of the two maps are the identity by the two equations of {prf:ref}`def-dual-object`. For example,

$$
(1_W\otimes\mathrm{ev})(f\otimes1_Y\otimes1_X)(1_Z\otimes\mathrm{coev}\otimes1_X)=f\,(1_Z\otimes1_X\otimes\mathrm{ev})(1_Z\otimes\mathrm{coev}\otimes1_X)=f.
$$

(2) implies (1): By (2) for $Z=I$ and $W=X$ there is a unique morphism $\mathrm{coev}\colon I\to X\otimes Y$ with $(1_X\otimes\mathrm{ev})(\mathrm{coev}\otimes1_X)=1_X$. Let $g=(\mathrm{ev}\otimes1_Y)(1_Y\otimes\mathrm{coev})\colon Y\to Y$. Then

$$
\mathrm{ev}\,(g\otimes1_X)=(\mathrm{ev}\otimes\mathrm{ev})(1_Y\otimes\mathrm{coev}\otimes1_X)=\mathrm{ev}\,\bigl(1_Y\otimes(1_X\otimes\mathrm{ev})(\mathrm{coev}\otimes1_X)\bigr)=\mathrm{ev}.
$$

So $g$ and $1_Y$ have the same image under the map in (2) for $Z=Y$ and $W=I$, and therefore $g=1_Y$. This argument also shows that $\mathrm{coev}$ is unique.

The equivalence of (1) and (3) is the equivalence of (1) and (2) for the category $\mathcal C$ with the reversed tensor product, in which the order of the factors is exchanged.

The maps in (2) are natural in $Z$ and $W$, so they are an adjunction $-\otimes X\dashv-\otimes Y$. Those in (3) are an adjunction $Y\otimes-\dashv X\otimes-$.
:::

:::{prf:proposition} Properties of dual objects
:label: prop-dual-objects-basic

1. If $Y$ and $Y'$ are left duals of $X$ with evaluations $\mathrm{ev}$ and $\mathrm{ev}'$, then there is a unique isomorphism $g\colon Y\to Y'$ with $\mathrm{ev}'(g\otimes1_X)=\mathrm{ev}$. The same holds for right duals. If $Y$ is a left dual of $X$, and $X\cong X'$ and $Y\cong Y'$, then $Y'$ is a left dual of $X'$.
1. The unit object is a left dual of itself. If $X_1$ and $X_2$ have left duals, then $X_2^*\otimes X_1^*$ is a left dual of $X_1\otimes X_2$.
1. Let $F\colon\mathcal C\to\mathcal D$ be a strong monoidal functor. If $Y$ is a left dual of $X$, then $F(Y)$ is a left dual of $F(X)$. If $F$ is fully faithful and $F(Y)$ is a left dual of $F(X)$, then $Y$ is a left dual of $X$.
1. If $F$ is a strong monoidal functor that is an equivalence of categories and $\mathcal D$ is left rigid, right rigid, or rigid, then so is $\mathcal C$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-dual-objects-and-adjunctions`(2) for $W=I$ there are unique morphisms $g\colon Y\to Y'$ with $\mathrm{ev}'(g\otimes1)=\mathrm{ev}$ and $g'\colon Y'\to Y$ with $\mathrm{ev}(g'\otimes1)=\mathrm{ev}'$. Then $\mathrm{ev}(g'g\otimes1)=\mathrm{ev}$, so $g'g=1$, and similarly $gg'=1$. For right duals we use (3). For the last statement we compose the evaluation and the coevaluation with the isomorphisms.

(2) For the unit object we take identities. For the tensor product let

$$
\mathrm{ev}=\mathrm{ev}_{X_2}(1\otimes\mathrm{ev}_{X_1}\otimes1),\qquad\mathrm{coev}=(1\otimes\mathrm{coev}_{X_2}\otimes1)\,\mathrm{coev}_{X_1}.
$$

The map of {prf:ref}`thm-dual-objects-and-adjunctions`(2) for this evaluation is the composite of the bijections $\mathcal C(Z,W\otimes X_2^*\otimes X_1^*)\to\mathcal C(Z\otimes X_1,W\otimes X_2^*)\to\mathcal C(Z\otimes X_1\otimes X_2,W)$ for $X_1$ and $X_2$, so $X_2^*\otimes X_1^*$ is a left dual. The coevaluation is the stated one, because its image in $\mathcal C(X_1\otimes X_2,X_1\otimes X_2)$ is the identity.

(3) The evaluation for $F(X)$ and $F(Y)$ is $(e^F)^{-1}F(\mathrm{ev})\mu^F_{Y,X}$, and the coevaluation is $(\mu^F_{X,Y})^{-1}F(\mathrm{coev})e^F$. The equations follow from the axioms of a monoidal functor. If $F$ is fully faithful, then for given morphisms $\mathrm{ev}'$ and $\mathrm{coev}'$ for $F(X)$ and $F(Y)$ these formulas define $\mathrm{ev}$ and $\mathrm{coev}$, and the equations hold because they hold after the application of $F$.

(4) Let $Y'$ be a left dual of $F(X)$. By {prf:ref}`thm-equivalence-criterion` there is an object $Y$ with $F(Y)\cong Y'$. By (1) and (3) the object $Y$ is a left dual of $X$. The same argument applies to right duals.
:::

:::{prf:theorem} Dual morphisms
:label: thm-duals-of-morphisms

Let $X$ and $Y$ be objects with left duals, and let $f\colon X\to Y$ be a morphism.

1. The morphism

   $$
   f^*=(\mathrm{ev}_Y\otimes1_{X^*})(1_{Y^*}\otimes f\otimes1_{X^*})(1_{Y^*}\otimes\mathrm{coev}_X)\colon Y^*\to X^*
   $$

   is the only morphism with $\mathrm{ev}_X(f^*\otimes1_X)=\mathrm{ev}_Y(1_{Y^*}\otimes f)$, and the only one with $(1_Y\otimes f^*)\,\mathrm{coev}_Y=(f\otimes1_{X^*})\,\mathrm{coev}_X$.
1. We have $(1_X)^*=1_{X^*}$ and $(gf)^*=f^*g^*$ for a morphism $g\colon Y\to Z$ to an object with a left dual. The map $\mathcal C(X,Y)\to\mathcal C(Y^*,X^*)$ with $f\mapsto f^*$ is bijective.
1. If $\mathcal C$ is left rigid, then $X\mapsto X^*$ is a fully faithful strong monoidal functor from $\mathcal C$ to the monoidal category $\mathcal C^{\mathrm{op}}$ with the reversed tensor product. If $\mathcal C$ is rigid, then this functor is an equivalence of categories.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-dual-objects-and-adjunctions`(2) for $Z=Y^*$ and $W=I$ there is exactly one morphism $f^*$ with $\mathrm{ev}_X(f^*\otimes1)=\mathrm{ev}_Y(1\otimes f)$, and the formula for the inverse map in its proof is the stated one. For the second equation, the map $k\mapsto(1_Y\otimes k)\,\mathrm{coev}_Y$ from $\mathcal C(Y^*,X^*)$ to $\mathcal C(I,Y\otimes X^*)$ is a bijection, by the formula for the inverse of the map in {prf:ref}`thm-dual-objects-and-adjunctions`(3). The inverse sends $h$ to $(\mathrm{ev}_Y\otimes1)(1\otimes h)$, and for $h=(f\otimes1)\,\mathrm{coev}_X$ this is $f^*$.

(2) The first two equations follow from the uniqueness in (1), since $\mathrm{ev}_X(f^*g^*\otimes1)=\mathrm{ev}_Y(g^*\otimes f)=\mathrm{ev}_Z(1\otimes gf)$. The map $f\mapsto f^*$ is the composite of the bijection $\mathcal C(X,Y)\to\mathcal C(Y^*\otimes X,I)$ of {prf:ref}`thm-dual-objects-and-adjunctions`(3) for $Y$ and of the inverse of the bijection $\mathcal C(Y^*,X^*)\to\mathcal C(Y^*\otimes X,I)$ of part (2) for $X$.

(3) By (2) the assignment is a fully faithful functor. The comparison morphisms are the isomorphisms $(X\otimes Y)^*\cong Y^*\otimes X^*$ and $I^*\cong I$ of {prf:ref}`prop-dual-objects-basic`, which are the unique ones that are compatible with the evaluations. By this uniqueness they are natural and satisfy the axioms of a monoidal functor. If $\mathcal C$ is rigid, then every object $Y$ has a right dual $X$, and then $X^*\cong Y$. So the functor is an equivalence by {prf:ref}`thm-equivalence-criterion`.
:::

:::{prf:theorem} Dual objects in closed categories
:label: thm-dualizable-in-closed-categories

Let $\mathcal C$ be closed, and let $X$ be an object. For an object $Z$ let $\varphi_Z\colon Z\otimes[X,I]\to[X,Z]$ be the morphism that corresponds to $1_Z\otimes\mathrm{ev}\colon Z\otimes[X,I]\otimes X\to Z$, where $\mathrm{ev}\colon[X,I]\otimes X\to I$ is the evaluation. The following statements are equivalent.

1. The object $X$ has a left dual.
1. The morphism $\varphi_Z$ is an isomorphism for every object $Z$.
1. The morphism $\varphi_X\colon X\otimes[X,I]\to[X,X]$ is an isomorphism.

In this case $[X,I]$ with $\mathrm{ev}$ is a left dual of $X$.
:::

:::{prf:proof}
(1) implies (2): By {prf:ref}`thm-dual-objects-and-adjunctions` the functor $-\otimes X^*$ is right adjoint to $-\otimes X$ with the counit $1_Z\otimes\mathrm{ev}_X$. So the morphisms $\psi_Z\colon Z\otimes X^*\to[X,Z]$ that correspond to $1_Z\otimes\mathrm{ev}_X$ are isomorphisms by {prf:ref}`prop-adjoints-unique`. We have $\psi_Z=\varphi_Z(1_Z\otimes\psi_I)$, because both sides correspond to $1_Z\otimes\mathrm{ev}_X$. So $\varphi_Z$ is an isomorphism.

(2) implies (3) trivially. Suppose (3), and let $\mathrm{coev}\colon I\to X\otimes[X,I]$ be the morphism for which $\varphi_X\,\mathrm{coev}\colon I\to[X,X]$ corresponds to $1_X$. By the definition of $\varphi_X$ this means that $(1_X\otimes\mathrm{ev})(\mathrm{coev}\otimes1_X)=1_X$. The morphism $g=(\mathrm{ev}\otimes1)(1\otimes\mathrm{coev})\colon[X,I]\to[X,I]$ satisfies $\mathrm{ev}(g\otimes1_X)=\mathrm{ev}$ by the computation in the proof of {prf:ref}`thm-dual-objects-and-adjunctions`. By the universal property of $[X,I]$ it is the identity. So $\mathrm{ev}$ and $\mathrm{coev}$ form an exact pairing, and (1) and the last statement hold.
:::

:::{prf:proposition} Duals in braided categories
:label: prop-duals-in-braided-categories

Let $\mathcal C$ be braided, and let $\mathrm{ev}\colon Y\otimes X\to I$ and $\mathrm{coev}\colon I\to X\otimes Y$ be an exact pairing. Then $\mathrm{ev}\,c_{X,Y}\colon X\otimes Y\to I$ and $c_{Y,X}^{-1}\,\mathrm{coev}\colon I\to Y\otimes X$ are an exact pairing. So a left dual of $X$ is also a right dual of $X$, and a braided category that is left rigid or right rigid is rigid.
:::

:::{prf:proof}
Let $\mathrm{ev}'=\mathrm{ev}\,c_{X,Y}$. We verify condition (2) of {prf:ref}`thm-dual-objects-and-adjunctions` for $\mathrm{ev}'$. Let $g\colon Z\to W\otimes X$. By the naturality of the braiding and by $c_{W\otimes X,Y}=(c_{W,Y}\otimes1_X)(1_W\otimes c_{X,Y})$ we have

$$
\begin{aligned}
(1_W\otimes\mathrm{ev}')(g\otimes1_Y)\,c_{Z,Y}^{-1}&=(1_W\otimes\mathrm{ev}\,c_{X,Y})\,c_{W\otimes X,Y}^{-1}\,(1_Y\otimes g)\\
&=(1_W\otimes\mathrm{ev})(c_{W,Y}^{-1}\otimes1_X)(1_Y\otimes g).
\end{aligned}
$$

The naturality of the braiding for $\mathrm{ev}$ gives $1_W\otimes\mathrm{ev}=(\mathrm{ev}\otimes1_W)\,c_{W,Y\otimes X}=(\mathrm{ev}\otimes1_W)(1_Y\otimes c_{W,X})(c_{W,Y}\otimes1_X)$. So the right side is equal to

$$
(\mathrm{ev}\otimes1_W)(1_Y\otimes c_{W,X}\,g).
$$

Hence the map $g\mapsto(1_W\otimes\mathrm{ev}')(g\otimes1_Y)$ is the composite of the bijection $g\mapsto c_{W,X}\,g$, of the bijection of {prf:ref}`thm-dual-objects-and-adjunctions`(3) for $\mathrm{ev}$, and of the composition with $c_{Z,Y}$. So it is bijective, and $\mathrm{ev}'$ belongs to an exact pairing. The coevaluation is the morphism $g\colon I\to Y\otimes X$ that this map for $Z=I$ and $W=Y$ sends to $1_Y$. This means that $(\mathrm{ev}\otimes1_Y)(1_Y\otimes c_{Y,X}\,g)=1_Y$, so $c_{Y,X}\,g=\mathrm{coev}$.
:::

:::{prf:proposition} Invertibility from duals
:label: prop-invertibility-from-duals

1. Let $\theta\colon F\Rightarrow G$ be a monoidal natural transformation between strong monoidal functors $\mathcal C\to\mathcal D$. If $X$ has a left dual or a right dual, then $\theta_X$ is an isomorphism. In particular, if $\mathcal C$ is left rigid or right rigid, then $\theta$ is an isomorphism.
1. Let $Z$ be an object of $\mathcal C$, and let $\sigma_X\colon Z\otimes X\to X\otimes Z$ be morphisms that are natural in $X$, with $\sigma_I=1_Z$ and $\sigma_{X\otimes Y}=(1_X\otimes\sigma_Y)(\sigma_X\otimes1_Y)$ for all $X$ and $Y$. If $X$ has a right dual, then $\sigma_X$ is an isomorphism. In particular, if $\mathcal C$ is right rigid, then $\sigma$ is a half-braiding.

:::

:::{prf:proof}
(1) Let $X^*$ be a left dual of $X$. By {prf:ref}`prop-dual-objects-basic`(3) the functors $F$ and $G$ give exact pairings $\mathrm{ev}^F$ and $\mathrm{coev}^F$ for $F(X)$ and $F(X^*)$, and $\mathrm{ev}^G$ and $\mathrm{coev}^G$ for $G(X)$ and $G(X^*)$. Since $\theta$ is natural and monoidal, we have

$$
\mathrm{ev}^G(\theta_{X^*}\otimes\theta_X)=\mathrm{ev}^F,\qquad(\theta_X\otimes\theta_{X^*})\,\mathrm{coev}^F=\mathrm{coev}^G.
$$

Let $\psi=(1\otimes\mathrm{ev}^G)(1\otimes\theta_{X^*}\otimes1)(\mathrm{coev}^F\otimes1)\colon G(X)\to F(X)$. Then

$$
\psi\,\theta_X=(1\otimes\mathrm{ev}^F)(\mathrm{coev}^F\otimes1)=1,\qquad\theta_X\,\psi=(1\otimes\mathrm{ev}^G)(\mathrm{coev}^G\otimes1)=1.
$$

The case of a right dual follows with the reversed tensor products.

(2) Let $X'$ be a right dual of $X$, with the morphisms $\mathrm{ev}\colon X\otimes X'\to I$ and $\mathrm{coev}\colon I\to X'\otimes X$. Let

$$
\tau=(\mathrm{ev}\otimes1_Z\otimes1_X)(1_X\otimes\sigma_{X'}\otimes1_X)(1_X\otimes1_Z\otimes\mathrm{coev})\colon X\otimes Z\to Z\otimes X.
$$

By the equation for $\sigma_{X'\otimes X}$ and by the naturality of $\sigma$ for $\mathrm{coev}$ we have

$$
\begin{aligned}
\sigma_X\,\tau&=(\mathrm{ev}\otimes1_X\otimes1_Z)(1_X\otimes\sigma_{X'\otimes X})(1_X\otimes1_Z\otimes\mathrm{coev})\\
&=(\mathrm{ev}\otimes1_X\otimes1_Z)(1_X\otimes\mathrm{coev}\otimes1_Z)=1.
\end{aligned}
$$

By the equation for $\sigma_{X\otimes X'}$ and by the naturality for $\mathrm{ev}$ we have

$$
\begin{aligned}
\tau\,\sigma_X&=(\mathrm{ev}\otimes1_Z\otimes1_X)(\sigma_{X\otimes X'}\otimes1_X)(1_Z\otimes1_X\otimes\mathrm{coev})\\
&=(1_Z\otimes\mathrm{ev}\otimes1_X)(1_Z\otimes1_X\otimes\mathrm{coev})=1.
\end{aligned}
$$

:::

:::{prf:proposition} Duals in functor categories
:label: prop-duals-in-functor-categories

Let $\mathcal G$ be a groupoid, and let $\mathcal C$ be left rigid. Then every functor $F\colon\mathcal G\to\mathcal C$ has a left dual in $\mathcal C^{\mathcal G}$, with the values $F(x)^*$ on objects and $(F(u)^{-1})^*$ on morphisms $u$. The same holds for right duals. So if $\mathcal C$ is left rigid, right rigid, or rigid, then so is $\mathcal C^{\mathcal G}$.
:::

:::{prf:proof}
By {prf:ref}`thm-duals-of-morphisms`(2) the assignment $F^*$ is a functor. Let $u\colon x\to y$ be a morphism of $\mathcal G$. By {prf:ref}`thm-duals-of-morphisms`(1)

$$
\mathrm{ev}_{F(y)}\bigl((F(u)^{-1})^*\otimes F(u)\bigr)=\mathrm{ev}_{F(x)}\bigl(1\otimes F(u)^{-1}F(u)\bigr)=\mathrm{ev}_{F(x)}.
$$

So the morphisms $\mathrm{ev}_{F(x)}$ are a natural transformation $F^*\otimes F\Rightarrow I$. In the same way $\bigl(F(u)\otimes(F(u)^{-1})^*\bigr)\mathrm{coev}_{F(x)}=\bigl(F(u)F(u)^{-1}\otimes1\bigr)\mathrm{coev}_{F(y)}=\mathrm{coev}_{F(y)}$, so the coevaluations are a natural transformation. The equations of an exact pairing hold for every object $x$. The case of right duals is similar.
:::

:::{prf:example} Modules, representations, endofunctors
:label: ex-dual-objects

1. Let $k$ be a commutative ring. A $k$-module $X$ has a dual in the category of $k$-modules if and only if it is finitely generated and projective. By {prf:ref}`thm-dualizable-in-closed-categories` and its proof the condition is that $1_X$ is in the image of the map $X\otimes\mathrm{Hom}_k(X,k)\to\mathrm{Hom}_k(X,X)$, that is, that there is an element $\sum_{i=1}^nx_i\otimes f_i$ of $X\otimes\mathrm{Hom}_k(X,k)$ with $x=\sum_if_i(x)x_i$ for all $x\in X$. This means that the maps $x\mapsto(f_i(x))_i$ and $(r_i)_i\mapsto\sum_ir_ix_i$ present $X$ as a direct summand of $k^n$, and {prf:ref}`prop-projective-modules-are-direct-summands` applies. In particular the category of finite-dimensional vector spaces over a field is rigid.
1. By {prf:ref}`prop-duals-in-functor-categories` the category of finite-dimensional representations of a group over a field is rigid. The dual of a representation $\pi$ on $V$ is the space $V^*$ with the representation $g\mapsto(\pi(g)^{-1})^*$.
1. Let $\mathcal A$ be a category, and let $\mathrm{End}(\mathcal A)$ be the monoidal category of its endofunctors with $F\otimes G=GF$ as in {prf:ref}`prop-endofunctor-monoidal-category`. An exact pairing for $F$ and $G$ consists of natural transformations $\mathrm{ev}\colon FG\Rightarrow1$ and $\mathrm{coev}\colon1\Rightarrow GF$ that satisfy the triangle identities. So $G$ is a left dual of $F$ if and only if $G$ is a right adjoint of $F$.
1. In a Cartesian monoidal category only the terminal objects have duals. If $\mathrm{coev}\colon1\to X\times Y$ has the components $x$ and $y$, then the first equation of {prf:ref}`def-dual-object` says that $1_X$ is the composite $X\to1\xrightarrow{x}X$. So $X$ is terminal.

:::

% history

Müger's survey introduces duals in monoidal categories as a generalisation of the dual of a representation, and it stresses that the existence of duals is a property of the category (Section 1.5 of {cite}`Mueger2010`). Selinger's survey attributes exact pairings and rigid categories, which it calls autonomous, to work of Joyal and Street, and it describes graphical languages for them (Section 4.1 of {cite}`Selinger2011`). It also shows, again with a reference to Joyal and Street, that in a braided category the right duals are left duals (Lemma 4.17 of {cite}`Selinger2011`). Hyland, López Franco, and Vasilakopoulou recall that a dual pair gives an adjunction between tensor products and an internal hom (Section 2 of {cite}`HylandLopezFrancoVasilakopoulou2017`). The invertibility of half-braidings at objects with duals is proved by Müger (Lemma 3.2 of {cite}`Mueger2003`). Ponto and Shulman use dual objects in symmetric monoidal categories to define traces of endomorphisms (Section 2 of {cite}`PontoShulman2014`).

% formalisation-note

In Mathlib, exact pairings and rigid categories are in `Mathlib/CategoryTheory/Monoidal/Rigid/Basic.lean` by Jakob von Raumer, and the other files of the same folder treat braided categories, functor categories, equivalences, and the functors that send an object to its dual. In Mathlib the object $Y$ of {prf:ref}`def-dual-object` is called a right dual of $X$. The links do not cover {prf:ref}`thm-dualizable-in-closed-categories` and {prf:ref}`prop-invertibility-from-duals`, and of {prf:ref}`ex-dual-objects` they cover only the vector spaces.
