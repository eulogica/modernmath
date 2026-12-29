(sec-monoidal-adjunctions)=
# Monoidal natural transformations and monoidal adjunctions

A monoidal natural transformation is a natural transformation between monoidal functors that is compatible with their comparison maps. For example, for strong monoidal functors between categories of vector spaces with the tensor product, this compatibility says that the component at a tensor product of two spaces is the tensor product of the two components.

Lax monoidal functors, monoidal natural transformations, and their composites form a $2$-category. The adjunctions in it have a simple description: the left adjoint is strong monoidal, and every strong monoidal functor with a right adjoint is part of such an adjunction. This explains why right adjoints of tensor-preserving functors, such as limits and functors of global sections, are lax monoidal.

This page contains the following statements.

* {prf:ref}`def-opposite-monoidal-category` introduces the opposite and the reversed monoidal category, and {prf:ref}`def-oplax-monoidal-functor` introduces oplax monoidal functors.
* {prf:ref}`def-monoidal-natural-transformation` introduces monoidal natural transformations, and {prf:ref}`prop-monoidal-natural-transformations` contains their composition.
* {prf:ref}`thm-monoidal-adjunctions` relates monoidal structures on two adjoint functors, and {prf:ref}`prop-left-adjoints-are-strong` shows that the left adjoint of a monoidal adjunction is strong.
* {prf:ref}`prop-monoidal-equivalences` transports monoidal structures along equivalences of categories.
* {prf:ref}`prop-constructions-of-monoidal-categories` contains full subcategories and functor categories, and {prf:ref}`cor-limits-are-lax-monoidal` shows that limits are lax monoidal.
* {prf:ref}`ex-monoidal-adjunctions` contains monoids as discrete monoidal categories, monoids of isomorphism classes, and functors represented by the unit object.

In what follows, $\mathcal C$, $\mathcal D$, and $\mathcal E$ are monoidal categories. We write $\alpha$, $\lambda$, $\rho$, and $I$ for the structure of each of them, and $e^F$ and $\mu^F$ for the comparison maps of a lax monoidal functor $F$.

## Transformations

:::{prf:definition} Opposite and reversed monoidal category
:label: def-opposite-monoidal-category

The *opposite monoidal category* $\mathcal C^{\mathrm{op}}$ is the opposite category with the same tensor product of objects and of morphisms, with the unit object $I$, and with the structural isomorphisms $\alpha^{-1}$, $\lambda^{-1}$, and $\rho^{-1}$.

The *reversed monoidal category* $\mathcal C^{\mathrm{rev}}$ is the category $\mathcal C$ with the tensor product $X\otimes^{\mathrm{rev}}Y=Y\otimes X$, with the unit object $I$, with the associator $\alpha^{-1}_{Z,Y,X}\colon(X\otimes^{\mathrm{rev}}Y)\otimes^{\mathrm{rev}}Z\to X\otimes^{\mathrm{rev}}(Y\otimes^{\mathrm{rev}}Z)$, and with the left unitor $\rho$ and the right unitor $\lambda$.
:::

The axioms for $\mathcal C^{\mathrm{op}}$ are the axioms for $\mathcal C$ with all structural isomorphisms inverted. For $\mathcal C^{\mathrm{rev}}$ the associator is inverted, and the two unitors are exchanged.

:::{prf:definition} Oplax monoidal functor
:label: def-oplax-monoidal-functor

An *oplax monoidal functor* $F\colon\mathcal C\to\mathcal D$ is a functor with morphisms

$$
d^F\colon F(I)\to I,\qquad\delta^F_{X,Y}\colon F(X\otimes Y)\to FX\otimes FY,
$$

the latter natural in $X$ and $Y$, for which $F^{\mathrm{op}}\colon\mathcal C^{\mathrm{op}}\to\mathcal D^{\mathrm{op}}$ with the comparison maps $d^F$ and $\delta^F$ is a lax monoidal functor. So

$$
\begin{aligned}
&\alpha_{FX,FY,FZ}\,(\delta_{X,Y}\otimes1_{FZ})\,\delta_{X\otimes Y,Z}=(1_{FX}\otimes\delta_{Y,Z})\,\delta_{X,Y\otimes Z}\,F(\alpha_{X,Y,Z}),\\
&\lambda_{FX}\,(d\otimes1_{FX})\,\delta_{I,X}=F(\lambda_X),\qquad\rho_{FX}\,(1_{FX}\otimes d)\,\delta_{X,I}=F(\rho_X).
\end{aligned}
$$

:::

A strong monoidal functor $F$ is an oplax monoidal functor with $d^F=(e^F)^{-1}$ and $\delta^F=(\mu^F)^{-1}$, and an oplax monoidal functor whose comparison maps are isomorphisms arises in this way from a unique strong monoidal functor.

:::{prf:definition} Monoidal natural transformation
:label: def-monoidal-natural-transformation

Let $F,G\colon\mathcal C\to\mathcal D$ be lax monoidal functors. A *monoidal natural transformation* $\theta\colon F\Rightarrow G$ is a natural transformation with

$$
\theta_{X\otimes Y}\,\mu^F_{X,Y}=\mu^G_{X,Y}\,(\theta_X\otimes\theta_Y),\qquad\theta_I\,e^F=e^G
$$

for all objects $X$ and $Y$ of $\mathcal C$.
:::

:::{prf:proposition} Composition of monoidal natural transformations
:label: prop-monoidal-natural-transformations

1. Identities and vertical and horizontal composites of monoidal natural transformations are monoidal. So the small monoidal categories, the lax monoidal functors with the composition of {prf:ref}`prop-composition-monoidal-functors`, and the monoidal natural transformations form a $2$-category.
1. If a monoidal natural transformation $\theta$ is an isomorphism of functors, then $\theta^{-1}$ is monoidal.
1. Let $F$ be a strong monoidal functor, and let $\theta\colon F\Rightarrow G$ be an isomorphism of functors. Then $G$ has a structure of a strong monoidal functor for which $\theta$ is monoidal.

:::

:::{prf:proof}
(1) For identities and vertical composites this is clear. For horizontal composites it suffices to consider $K\theta$ and $\theta H$ for lax monoidal functors $K\colon\mathcal D\to\mathcal E$ and $H\colon\mathcal B\to\mathcal C$. By the naturality of $\mu^K$ we have

$$
\begin{aligned}
K(\theta_{X\otimes Y})\,K(\mu^F_{X,Y})\,\mu^K_{FX,FY}&=K(\mu^G_{X,Y})\,K(\theta_X\otimes\theta_Y)\,\mu^K_{FX,FY}\\
&=K(\mu^G_{X,Y})\,\mu^K_{GX,GY}\,(K\theta_X\otimes K\theta_Y),
\end{aligned}
$$

and $K(\theta_I)K(e^F)e^K=K(e^G)e^K$. For $\theta H$ we have

$$
\begin{aligned}
\theta_{H(X\otimes Y)}\,F(\mu^H_{X,Y})\,\mu^F_{HX,HY}&=G(\mu^H_{X,Y})\,\theta_{HX\otimes HY}\,\mu^F_{HX,HY}\\
&=G(\mu^H_{X,Y})\,\mu^G_{HX,HY}\,(\theta_{HX}\otimes\theta_{HY}),
\end{aligned}
$$

and $\theta_{HI}F(e^H)e^F=G(e^H)\theta_Ie^F=G(e^H)e^G$. The composition of lax monoidal functors is strictly associative and unital, since $K(G(\mu^F))\,K(\mu^G)\,\mu^K$ is the comparison map of both composites of three functors. The axioms of a $2$-category for the $2$-morphisms hold because they hold for natural transformations.

(2) This follows from the two equations of the definition by composition with inverses.

(3) Let $\mu^G_{X,Y}=\theta_{X\otimes Y}\,\mu^F_{X,Y}\,(\theta_X\otimes\theta_Y)^{-1}$ and $e^G=\theta_Ie^F$. The two equations of the definition say that this is the only possible structure. These maps are isomorphisms, and the first one is natural. By the naturality of $\theta$ we obtain

$$
\begin{aligned}
G(\alpha)\,\mu^G\,(\mu^G\otimes1)&=\theta\,F(\alpha)\,\mu^F\,(\mu^F\otimes1)\,((\theta\otimes\theta)\otimes\theta)^{-1}\\
&=\theta\,\mu^F\,(1\otimes\mu^F)\,\alpha\,((\theta\otimes\theta)\otimes\theta)^{-1}=\mu^G\,(1\otimes\mu^G)\,\alpha,
\end{aligned}
$$

and $G(\lambda_X)\mu^G_{I,X}(e^G\otimes1)=\theta_XF(\lambda_X)\mu^F_{I,X}(e^F\otimes\theta_X^{-1})=\theta_X\lambda_{FX}(1\otimes\theta_X^{-1})=\lambda_{GX}$. The equation for $\rho$ is similar.
:::

## Adjunctions

:::{prf:theorem} Monoidal structures on adjoint functors
:label: thm-monoidal-adjunctions

Let $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal C$ be functors with $F\dashv G$, with the unit $\eta$ and the counit $\varepsilon$.

1. There is a bijection between the structures $(d,\delta)$ of an oplax monoidal functor on $F$ and the structures $(e,\mu)$ of a lax monoidal functor on $G$. Corresponding structures are characterised by the equations

   $$
   \varepsilon_{X\otimes Y}\,F(\mu_{X,Y})=(\varepsilon_X\otimes\varepsilon_Y)\,\delta_{GX,GY},\qquad\varepsilon_I\,F(e)=d,
   $$

   and also by the equations

   $$
   G(\delta_{A,B})\,\eta_{A\otimes B}=\mu_{FA,FB}\,(\eta_A\otimes\eta_B),\qquad G(d)\,\eta_I=e.
   $$
1. Let $F$ be a strong monoidal functor. Then $G$ with the lax monoidal structure that corresponds to $((e^F)^{-1},(\mu^F)^{-1})$ is a lax monoidal functor for which $\eta\colon1\Rightarrow GF$ and $\varepsilon\colon FG\Rightarrow1$ are monoidal natural transformations.

:::

:::{prf:proof}
(1) The transpose of a morphism $u\colon A\to GX$ is $\varepsilon_XF(u)\colon FA\to X$. So for given $(d,\delta)$ there are unique morphisms $\mu_{X,Y}$ and $e$ that satisfy the first two equations, and $\mu$ is natural. We show that they form a lax monoidal structure by comparing transposes. On the one hand,

$$
\begin{aligned}
\varepsilon\,F\bigl(\mu_{X\otimes Y,Z}(\mu_{X,Y}\otimes1)\bigr)&=(\varepsilon_{X\otimes Y}\otimes\varepsilon_Z)\,\delta_{G(X\otimes Y),GZ}\,F(\mu_{X,Y}\otimes1)\\
&=(\varepsilon_{X\otimes Y}F(\mu_{X,Y})\otimes\varepsilon_Z)\,\delta_{GX\otimes GY,GZ}\\
&=\bigl((\varepsilon_X\otimes\varepsilon_Y)\otimes\varepsilon_Z\bigr)(\delta_{GX,GY}\otimes1)\,\delta_{GX\otimes GY,GZ}.
\end{aligned}
$$

In the same way $\varepsilon\,F(\mu_{X,Y\otimes Z}(1\otimes\mu_{Y,Z}))=(\varepsilon_X\otimes(\varepsilon_Y\otimes\varepsilon_Z))(1\otimes\delta_{GY,GZ})\,\delta_{GX,GY\otimes GZ}$. By the naturality of $\varepsilon$ and $\alpha$ and by the associativity of $\delta$, the transposes of $G(\alpha)\mu(\mu\otimes1)$ and $\mu(1\otimes\mu)\alpha$ are equal. For the left unitor we have

$$
\begin{aligned}
\varepsilon_X\,F\bigl(G(\lambda_X)\,\mu_{I,X}\,(e\otimes1)\bigr)&=\lambda_X\,(\varepsilon_I\otimes\varepsilon_X)\,\delta_{GI,GX}\,F(e\otimes1)\\
&=\lambda_X\,(d\otimes\varepsilon_X)\,\delta_{I,GX}\\
&=\varepsilon_X\,\lambda_{FGX}\,(d\otimes1)\,\delta_{I,GX}=\varepsilon_X\,F(\lambda_{GX}),
\end{aligned}
$$

and the right unitor is similar.

Let $(d,\delta)$ and $(e,\mu)$ satisfy the first two equations. Then

$$
\varepsilon\,F\bigl(\mu_{FA,FB}(\eta_A\otimes\eta_B)\bigr)=(\varepsilon_{FA}\otimes\varepsilon_{FB})\,\delta_{GFA,GFB}\,F(\eta_A\otimes\eta_B)=\delta_{A,B},
$$

and this is also the transpose of $G(\delta_{A,B})\eta_{A\otimes B}$. The morphisms $e$ and $G(d)\eta_I$ have the transpose $d$. So the last two equations hold. The functor $G^{\mathrm{op}}$ is a left adjoint of $F^{\mathrm{op}}$ with the unit $\varepsilon$ and the counit $\eta$. So by what we proved, applied to the opposite categories, a lax monoidal structure $(e,\mu)$ on $G$ gives a unique oplax monoidal structure on $F$ with the last two equations, and the first two equations then hold too. Hence the two constructions are inverse to each other.

(2) Let $\delta=(\mu^F)^{-1}$ and $d=(e^F)^{-1}$. By (1) we have

$$
\begin{aligned}
G(\mu^F_{A,B})\,\mu_{FA,FB}\,(\eta_A\otimes\eta_B)&=G(\mu^F_{A,B})\,G(\delta_{A,B})\,\eta_{A\otimes B}=\eta_{A\otimes B},\\
G(e^F)\,e&=\eta_I,\\
\varepsilon_{X\otimes Y}\,F(\mu_{X,Y})\,\mu^F_{GX,GY}&=(\varepsilon_X\otimes\varepsilon_Y)\,\delta_{GX,GY}\,\mu^F_{GX,GY}=\varepsilon_X\otimes\varepsilon_Y,\\
\varepsilon_I\,F(e)\,e^F&=1_I.
\end{aligned}
$$

These are the equations for the composites $GF$ and $FG$ in {prf:ref}`prop-composition-monoidal-functors`.
:::

:::{prf:proposition} Left adjoints in monoidal adjunctions
:label: prop-left-adjoints-are-strong

Let $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal C$ be lax monoidal functors, and let $F\dashv G$ be an adjunction whose unit and counit are monoidal natural transformations. Then $F$ is a strong monoidal functor, and the structure of $G$ is the one of {prf:ref}`thm-monoidal-adjunctions`(2).
:::

:::{prf:proof}
Let $(d,\delta)$ be the oplax monoidal structure on $F$ that corresponds to $(e^G,\mu^G)$. The transpose of $\mu^F_{A,B}\,\delta_{A,B}$ is

$$
G(\mu^F_{A,B})\,G(\delta_{A,B})\,\eta_{A\otimes B}=G(\mu^F_{A,B})\,\mu^G_{FA,FB}\,(\eta_A\otimes\eta_B)=\eta_{A\otimes B},
$$

because $\eta$ is monoidal, so $\mu^F_{A,B}\,\delta_{A,B}=1$. By the second formula for the correspondence, $\delta_{A,B}=\varepsilon\,F(\mu^G_{FA,FB})\,F(\eta_A\otimes\eta_B)$. Hence

$$
\begin{aligned}
\delta_{A,B}\,\mu^F_{A,B}&=\varepsilon\,F(\mu^G_{FA,FB})\,\mu^F_{GFA,GFB}\,(F\eta_A\otimes F\eta_B)\\
&=(\varepsilon_{FA}\otimes\varepsilon_{FB})\,(F\eta_A\otimes F\eta_B)=1,
\end{aligned}
$$

because $\varepsilon$ is monoidal. In the same way $d=\varepsilon_IF(e^G)$ is the inverse of $e^F$: the transpose of $e^Fd$ is $G(e^F)e^G=\eta_I$, and $de^F=\varepsilon_IF(e^G)e^F=1$.
:::

:::{prf:proposition} Monoidal equivalences
:label: prop-monoidal-equivalences

Let $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal C$ be functors between categories, and let $\eta\colon1\cong GF$ and $\varepsilon\colon FG\cong1$ be the unit and the counit of an adjunction $F\dashv G$.

1. If $\mathcal C$ and $\mathcal D$ are monoidal categories and $F$ is a strong monoidal functor, then $G$ has a structure of a strong monoidal functor for which $\eta$ and $\varepsilon$ are monoidal.
1. If $\mathcal C$ is a monoidal category, then $\mathcal D$ has a monoidal structure with $X\otimes Y=F(GX\otimes GY)$ and with the unit object $F(I)$ for which $F$ and $G$ are strong monoidal functors and $\eta$ and $\varepsilon$ are monoidal.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-monoidal-adjunctions`(2) there is a lax monoidal structure on $G$ for which $\eta$ and $\varepsilon$ are monoidal. The morphisms $F(\mu_{X,Y})=\varepsilon_{X\otimes Y}^{-1}(\varepsilon_X\otimes\varepsilon_Y)(\mu^F_{GX,GY})^{-1}$ and $F(e)=\varepsilon_I^{-1}(e^F)^{-1}$ are isomorphisms. The functor $F$ is fully faithful, so it is conservative, and $\mu_{X,Y}$ and $e$ are isomorphisms. The structure is unique, because the last two equations hold for every structure for which $\varepsilon$ is monoidal and because $F$ is faithful.

(2) Let $\mu_{X,Y}=\eta_{GX\otimes GY}\colon GX\otimes GY\to G(X\otimes Y)$ and $e=\eta_I\colon I\to G(F(I))$. These are natural isomorphisms. Since $G$ is fully faithful, there are unique natural isomorphisms $\alpha$, $\lambda$, and $\rho$ in $\mathcal D$ that satisfy the three equations of {prf:ref}`def-lax-monoidal-functor` for $G$. We prove the pentagon and the triangle identities. For a bracketed product $P$ of objects $X_1,\dots,X_n$ and unit objects of $\mathcal D$, let $GP$ be compared with the corresponding product $P'$ of the objects $GX_i$ and unit objects of $\mathcal C$ by the isomorphism $\kappa_P\colon P'\to GP$ that is composed of instances of $\mu$ and $e$. By definition and by the naturality of $\mu$, the map $\theta\mapsto\kappa_Q^{-1}G(\theta)\kappa_P$ from the morphisms $P\to Q$ to the morphisms $P'\to Q'$ is compatible with composition and tensor products, and it sends the structural isomorphisms of $\mathcal D$ to those of $\mathcal C$. It is injective, so the two identities in $\mathcal D$ follow from those in $\mathcal C$. By construction $G$ is a strong monoidal functor. We apply (1) to the adjunction $G\dashv F$ with the unit $\varepsilon^{-1}$ and the counit $\eta^{-1}$ to obtain the structure on $F$, and the inverses of monoidal natural isomorphisms are monoidal.
:::

:::{prf:proposition} Full subcategories and functor categories
:label: prop-constructions-of-monoidal-categories

1. Let $\mathcal C_0$ be a full subcategory of $\mathcal C$ that contains $I$ and that contains $X\otimes Y$ for all objects $X$ and $Y$ of $\mathcal C_0$. Then $\mathcal C_0$ is a monoidal category with the structure of $\mathcal C$, and the inclusion is a strong monoidal functor with identities as comparison maps.
1. Let $\mathcal J$ be a category. The category $\mathcal C^{\mathcal J}$ of functors $\mathcal J\to\mathcal C$ is a monoidal category with $(F\otimes G)(j)=F(j)\otimes G(j)$, with the constant functor at $I$ as unit object, and with the structural isomorphisms of $\mathcal C$ at every object $j$.

:::

:::{prf:proof}
(1) All data and equations are those of $\mathcal C$.

(2) The tensor product of $\mathcal C$ is a functor, so $F\otimes G$ is a functor and the tensor product of natural transformations, defined at every object, is natural. The structural isomorphisms are natural in $j$ because they are natural in $\mathcal C$, and the axioms hold at every object $j$.
:::

The evaluation functors $\mathcal C^{\mathcal J}\to\mathcal C$ and the functor $\Delta\colon\mathcal C\to\mathcal C^{\mathcal J}$ of constant functors are strong monoidal with identities as comparison maps.

:::{prf:corollary} Limits are lax monoidal
:label: cor-limits-are-lax-monoidal

Let $\mathcal J$ be a small category for which $\mathcal C$ has all limits of shape $\mathcal J$. Then $\lim\colon\mathcal C^{\mathcal J}\to\mathcal C$ is a lax monoidal functor. The comparison map

$$
\lim F\otimes\lim G\to\lim(F\otimes G)
$$

has the composites $\pi_j\otimes\pi_j$ with the projections, and $I\to\lim\Delta I$ has the components $1_I$.
:::

:::{prf:proof}
The functor $\lim$ is a right adjoint of the strong monoidal functor $\Delta$, and the components of the counit $\Delta\lim F\to F$ are the projections $\pi_j$. So the statement follows from {prf:ref}`thm-monoidal-adjunctions`.
:::

{prf:ref}`cor-limits-are-lax-monoidal` for $\mathcal C^{\mathrm{op}}$ says that colimits are oplax monoidal. If $\mathcal C$ has all colimits of shape $\mathcal J$ for a small category $\mathcal J$, then $\operatorname{colim}\colon\mathcal C^{\mathcal J}\to\mathcal C$ is an oplax monoidal functor.

:::{prf:example} Monoids, isomorphism classes, and global elements
:label: ex-monoidal-adjunctions

1. A monoid $M$, regarded as a category with only identity morphisms, is a monoidal category with $x\otimes y=xy$ and with identities as structural isomorphisms. A homomorphism of monoids $M\to N$ is the same thing as a lax monoidal functor between these monoidal categories, and all lax monoidal functors between them are strong monoidal with identities as comparison maps.
1. If the isomorphism classes of objects of $\mathcal C$ form a set $\pi_0(\mathcal C)$, then this set is a monoid with $[X][Y]=[X\otimes Y]$ and with the unit element $[I]$. A strong monoidal functor $\mathcal C\to\mathcal D$ induces a homomorphism $\pi_0(\mathcal C)\to\pi_0(\mathcal D)$, which is an isomorphism if the functor is an equivalence of categories.
1. If $\mathcal C$ is locally small, then the functor $\mathcal C(I,-)\colon\mathcal C\to\mathbf{Set}$ is lax monoidal for the Cartesian products of sets. The comparison maps send the element of the singleton to $1_I$ and $(x,y)$ to $(x\otimes y)\lambda_I^{-1}\colon I\to I\otimes I\to X\otimes Y$. For the category of modules over a commutative ring $R$ with the tensor product, this is the forgetful functor with the maps $M\times N\to M\otimes_RN$, $(x,y)\mapsto x\otimes y$. It is the right adjoint of the functor of free modules, which is strong monoidal.

:::

% history

Schwede and Shipley use the oplax monoidal structure on the left adjoint of a lax monoidal functor to compare the homotopy theories of monoids and modules in two model categories (Section 3.2 of {cite}`SchwedeShipley2003`). Janelidze and Kelly attribute to Kelly the theorem that an adjunction whose left adjoint is strong monoidal lifts in a unique way to an adjunction in the $2$-category of monoidal categories and lax monoidal functors (Section 1 of {cite}`JanelidzeKelly2001`). The definitions of monoidal natural transformations and of the opposite and the reversed monoidal category on this page follow Johnson and Yau (Section 1.2 of {cite}`JohnsonYau2020`). They also ask for a proof that monoidal categories, monoidal functors, and monoidal natural transformations form a $2$-category (Exercise 2.7.11 of {cite}`JohnsonYau2020`).

% formalisation-note

In Mathlib, lax, oplax, and strong monoidal functors and monoidal adjunctions are in `Mathlib/CategoryTheory/Monoidal/Functor.lean` by Michael Jendrusch, Kim Morrison, and Bhavik Mehta. Monoidal natural transformations, the reversed monoidal category, transport along an equivalence, functor categories, and discrete monoidal categories are in further files of the same folder by Kim Morrison, and the monoid of isomorphism classes is in `Mathlib/CategoryTheory/Monoidal/Skeleton.lean` by Bhavik Mehta. The links do not cover {prf:ref}`prop-left-adjoints-are-strong`. The lax monoidal structure in {prf:ref}`cor-limits-are-lax-monoidal` is an instance without a name in Mathlib.
