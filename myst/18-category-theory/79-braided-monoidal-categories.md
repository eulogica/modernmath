(sec-braided-monoidal-categories)=
# Braided and symmetric monoidal categories

A braiding on a monoidal category is a natural isomorphism that exchanges the two factors of a tensor product and that is compatible with the associator. The braiding is a symmetry if exchanging the factors twice is the identity. The categories of sets, of modules, and of complexes are symmetric, and representations of quantum groups give braidings that are not symmetries.

A braiding is additional structure, and a monoidal category can have several of them. The definition consists of two equations, one for each variable. They imply the compatibility with the unit object and the equation that corresponds to the relation $\sigma_1\sigma_2\sigma_1=\sigma_2\sigma_1\sigma_2$ in the braid group.

This page contains the following statements.

* {prf:ref}`def-braided-monoidal-category` introduces braidings and symmetries, and {prf:ref}`prop-braiding-equations` contains the unit equations and the Yang–Baxter equation.
* {prf:ref}`prop-reversed-braidings` describes the braidings on the opposite and the reversed monoidal category and the inverse braiding.
* {prf:ref}`thm-tensor-product-is-monoidal` shows that the tensor product of a braided monoidal category is a strong monoidal functor.
* {prf:ref}`def-braided-monoidal-functor` introduces braided functors, {prf:ref}`prop-braided-functors` contains their first properties, and {prf:ref}`prop-transport-of-braidings` transports braidings along functors.
* {prf:ref}`ex-braided-monoidal-categories` contains Cartesian products, modules, graded vector spaces, and an example of a monoidal category without a braiding.

In what follows, $\mathcal C$ and $\mathcal D$ are monoidal categories. In proofs and in some equations we omit the associators and unitors. This is allowed by {prf:ref}`cor-omission-of-associators`, applied to the bicategory with one object that corresponds to a monoidal category by {prf:ref}`prop-bicategories-and-monoidal-categories`: an equation between composites of given morphisms, associators, and unitors holds if and only if it holds in an equivalent strict monoidal category.

## Braidings

:::{prf:definition} Braided and symmetric monoidal categories
:label: def-braided-monoidal-category

A *braiding* on $\mathcal C$ is a family of isomorphisms $c_{X,Y}\colon X\otimes Y\to Y\otimes X$, natural in $X$ and $Y$, such that

$$
\begin{aligned}
\alpha_{Y,Z,X}\,c_{X,Y\otimes Z}\,\alpha_{X,Y,Z}&=(1_Y\otimes c_{X,Z})\,\alpha_{Y,X,Z}\,(c_{X,Y}\otimes1_Z),\\
\alpha^{-1}_{Z,X,Y}\,c_{X\otimes Y,Z}\,\alpha^{-1}_{X,Y,Z}&=(c_{X,Z}\otimes1_Y)\,\alpha^{-1}_{X,Z,Y}\,(1_X\otimes c_{Y,Z})
\end{aligned}
$$

for all objects $X$, $Y$, and $Z$. These are the *hexagon identities*. A *braided monoidal category* is a monoidal category with a braiding. The braiding is a *symmetry*, and $\mathcal C$ is a *symmetric monoidal category*, if $c_{Y,X}\,c_{X,Y}=1_{X\otimes Y}$ for all $X$ and $Y$.
:::

Without the associators the hexagon identities are

$$
c_{X,Y\otimes Z}=(1_Y\otimes c_{X,Z})(c_{X,Y}\otimes1_Z),\qquad c_{X\otimes Y,Z}=(c_{X,Z}\otimes1_Y)(1_X\otimes c_{Y,Z}).
$$

If $c_{Y,X}c_{X,Y}=1$ for all $X$ and $Y$, then each of them implies the other one, by passing to inverses.

:::{prf:proposition} Unit equations and Yang–Baxter equation
:label: prop-braiding-equations

Let $c$ be a braiding on $\mathcal C$, and let $X$, $Y$, and $Z$ be objects.

1. We have $\lambda_X\,c_{X,I}=\rho_X$ and $\rho_X\,c_{I,X}=\lambda_X$. In particular $c_{I,I}=1_{I\otimes I}$.
1. Without the associators we have

   $$
   (c_{Y,Z}\otimes1_X)(1_Y\otimes c_{X,Z})(c_{X,Y}\otimes1_Z)=(1_Z\otimes c_{X,Y})(c_{X,Z}\otimes1_Y)(1_X\otimes c_{Y,Z}).
   $$

:::

:::{prf:proof}
We omit the associators and unitors.

(1) Then $c_{X,I}$ is an automorphism of $X$. By the naturality of $c$ with respect to the isomorphism $\lambda_I\colon I\otimes I\to I$, the morphism $c_{X,I\otimes I}$ is $c_{X,I}$. The first hexagon identity for $X$, $I$, and $I$ is $c_{X,I}=c_{X,I}\,c_{X,I}$. Since $c_{X,I}$ is invertible, $c_{X,I}=1_X$. The second hexagon identity gives $c_{I,X}=1_X$ in the same way. For $X=I$ the first equation and $\lambda_I=\rho_I$ give $c_{I,I}=1$.

(2) By the naturality of $c_{X,-}$ with respect to $c_{Y,Z}\colon Y\otimes Z\to Z\otimes Y$ we have

$$
(c_{Y,Z}\otimes1_X)\,c_{X,Y\otimes Z}=c_{X,Z\otimes Y}\,(1_X\otimes c_{Y,Z}).
$$

The first hexagon identity for $c_{X,Y\otimes Z}$ and for $c_{X,Z\otimes Y}$ turns this into the assertion.
:::

:::{prf:proposition} Opposite, reversed, and inverse braidings
:label: prop-reversed-braidings

Let $c$ be a braiding on $\mathcal C$.

1. The family $\bar c_{X,Y}=(c_{Y,X})^{-1}\colon X\otimes Y\to Y\otimes X$ is a braiding on $\mathcal C$. If $c$ is a symmetry, then $\bar c=c$.
1. The morphisms $c_{Y,X}\colon Y\otimes X\to X\otimes Y$ of $\mathcal C$ are a braiding on $\mathcal C^{\mathrm{op}}$ from $X\otimes Y$ to $Y\otimes X$, and they are a braiding on $\mathcal C^{\mathrm{rev}}$ from $X\otimes^{\mathrm{rev}}Y$ to $Y\otimes^{\mathrm{rev}}X$.
1. The identity functor with the comparison maps $c_{Y,X}\colon X\otimes^{\mathrm{rev}}Y\to X\otimes Y$ and $1_I$ is a strong monoidal functor $\mathcal C\to\mathcal C^{\mathrm{rev}}$. In particular a braided monoidal category is equivalent to its reversed monoidal category.

:::

:::{prf:proof}
We omit the associators and unitors.

(1) The inverse of the second hexagon identity for $Y$, $Z$, and $X$ is $\bar c_{X,Y\otimes Z}=(1_Y\otimes\bar c_{X,Z})(\bar c_{X,Y}\otimes1_Z)$, and the inverse of the first one gives the second one for $\bar c$. If $c_{X,Y}c_{Y,X}=1$, then $(c_{Y,X})^{-1}=c_{X,Y}$.

(2) In $\mathcal C^{\mathrm{op}}$ the composition is reversed, and the first hexagon identity for the family $c_{Y,X}$ is the equation $c_{Y\otimes Z,X}=(c_{Y,X}\otimes1_Z)(1_Y\otimes c_{Z,X})$ in $\mathcal C$, which is the second hexagon identity. In $\mathcal C^{\mathrm{rev}}$ the first hexagon identity for the family $c_{Y,X}$ is $c_{Z\otimes Y,X}=(c_{Z,X}\otimes1_Y)(1_Z\otimes c_{Y,X})$, which is again the second one. The remaining identities follow in the same way from the first one.

(3) The condition for $\alpha$ is $c_{Z,X\otimes Y}\,(1_Z\otimes c_{Y,X})=c_{Y\otimes Z,X}\,(c_{Z,Y}\otimes1_X)$ as morphisms $Z\otimes Y\otimes X\to X\otimes Y\otimes Z$. By the hexagon identities both sides are the two sides of the Yang–Baxter equation of {prf:ref}`prop-braiding-equations` for $Z$, $Y$, and $X$. The conditions for the unitors are the unit equations of the same proposition.
:::

If $c$ is a symmetry, then the braidings of $\mathcal C^{\mathrm{op}}$ and of $\mathcal C^{\mathrm{rev}}$ in {prf:ref}`prop-reversed-braidings`(2) are symmetries as well, because the equation $c_{Y,X}\,c_{X,Y}=1$ for all $X$ and $Y$ is the same condition in the three categories.

:::{prf:theorem} The tensor product is a monoidal functor
:label: thm-tensor-product-is-monoidal

Let $\mathcal C$ be a braided monoidal category, and let the product category $\mathcal C\times\mathcal C$ have the monoidal structure defined componentwise. For objects $X$, $X'$, $Y$, and $Y'$ let

$$
\tau_{X,X',Y,Y'}\colon(X\otimes X')\otimes(Y\otimes Y')\to(X\otimes Y)\otimes(X'\otimes Y')
$$

be the morphism that is $1_X\otimes c_{X',Y}\otimes1_{Y'}$ if the associators are omitted.

1. The tensor product $\otimes\colon\mathcal C\times\mathcal C\to\mathcal C$ is a strong monoidal functor with the comparison maps $\tau_{X,X',Y,Y'}$ and $\lambda_I^{-1}\colon I\to I\otimes I$.
1. The associator and the unitors of $\mathcal C$ are monoidal natural transformations between the composites of this functor.
1. If $\mathcal C$ is symmetric, then for all objects

   $$
   \begin{aligned}
   (c_{X,Y}\otimes c_{X',Y'})\,\tau_{X,X',Y,Y'}&=\tau_{Y,Y',X,X'}\,c_{X\otimes X',Y\otimes Y'},\\
   c_{X\otimes Y,X'\otimes Y'}\,\tau_{X,X',Y,Y'}&=\tau_{X',X,Y',Y}\,(c_{X,X'}\otimes c_{Y,Y'}).
   \end{aligned}
   $$

   The second equation says that the symmetry $c_{X,X'}\colon X\otimes X'\to X'\otimes X$ is a monoidal natural transformation.

:::

:::{prf:proof}
We omit the associators, the unitors, and the sign $\otimes$ between objects.

(1) The isomorphisms $\tau$ are natural. For the associativity we need the equality of two morphisms $XX'YY'ZZ'\to XYZX'Y'Z'$. The first one is

$$
\begin{aligned}
&(1_{XY}\otimes c_{X'Y',Z}\otimes1_{Z'})(1_X\otimes c_{X',Y}\otimes1_{Y'ZZ'})\\
&\quad=(1_{XY}\otimes c_{X',Z}\otimes1_{Y'Z'})(1_{XYX'}\otimes c_{Y',Z}\otimes1_{Z'})(1_X\otimes c_{X',Y}\otimes1_{Y'ZZ'}),
\end{aligned}
$$

and the second one is

$$
\begin{aligned}
&(1_X\otimes c_{X',YZ}\otimes1_{Y'Z'})(1_{XX'Y}\otimes c_{Y',Z}\otimes1_{Z'})\\
&\quad=(1_{XY}\otimes c_{X',Z}\otimes1_{Y'Z'})(1_X\otimes c_{X',Y}\otimes1_{ZY'Z'})(1_{XX'Y}\otimes c_{Y',Z}\otimes1_{Z'}).
\end{aligned}
$$

They are equal, because $c_{X',Y}$ and $c_{Y',Z}$ act on different factors. The unit conditions are $\tau_{I,I,Y,Y'}=1$ and $\tau_{X,X',I,I}=1$, which hold because $c_{I,Y}=1$ and $c_{X',I}=1$ by {prf:ref}`prop-braiding-equations`.

(2) The functors $(X,Y,Z)\mapsto(XY)Z$ and $(X,Y,Z)\mapsto X(YZ)$ have the comparison maps

$$
XYZX'Y'Z'\to XX'YY'ZZ'
$$

that are $(1_X\otimes c_{Y,X'}\otimes1_{Y'ZZ'})(1_{XY}\otimes c_{Z,X'Y'}\otimes1_{Z'})$ and $(1_{XX'Y}\otimes c_{Z,Y'}\otimes1_{Z'})(1_X\otimes c_{YZ,X'}\otimes1_{Y'Z'})$. By the hexagon identities both are the composite of the exchange of $Z$ with $X'$, followed by the exchanges of $Y$ with $X'$ and of $Z$ with $Y'$ in either order. Hence $\alpha$ is monoidal. For the unitors the statement is $\tau_{I,X,I,Y}=1$ and $\tau_{X,I,Y,I}=1$, which follows from $c_{X,I}=1$ and $c_{I,Y}=1$.

(3) By the hexagon identities

$$
c_{XX',YY'}=(1_Y\otimes c_{X,Y'}\otimes1_{X'})(c_{X,Y}\otimes c_{X',Y'})(1_X\otimes c_{X',Y}\otimes1_{Y'}).
$$

Since $\tau_{Y,Y',X,X'}=1_Y\otimes c_{Y',X}\otimes1_{X'}$ and $c_{Y',X}c_{X,Y'}=1$, the first equation follows. In the same way

$$
c_{XY,X'Y'}=(1_{X'}\otimes c_{X,Y'}\otimes1_Y)(c_{X,X'}\otimes c_{Y,Y'})(1_X\otimes c_{Y,X'}\otimes1_{Y'}),
$$

and the second equation follows from $c_{Y,X'}c_{X',Y}=1$ and $\tau_{X',X,Y',Y}=1_{X'}\otimes c_{X,Y'}\otimes1_Y$. The equation for the units is $c_{I,I}=1$.
:::

## Braided functors

:::{prf:definition} Braided monoidal functor
:label: def-braided-monoidal-functor

Let $\mathcal C$ and $\mathcal D$ be braided monoidal categories. A lax monoidal functor $F\colon\mathcal C\to\mathcal D$ is *braided* if

$$
F(c_{X,Y})\,\mu^F_{X,Y}=\mu^F_{Y,X}\,c_{FX,FY}
$$

for all objects $X$ and $Y$ of $\mathcal C$. A *braided monoidal functor* is a strong monoidal functor that is braided. Between symmetric monoidal categories it is also called a *symmetric monoidal functor*.
:::

For example, the first equation in {prf:ref}`thm-tensor-product-is-monoidal`(3) says that the tensor product $\mathcal C\times\mathcal C\to\mathcal C$ of a symmetric monoidal category is a symmetric monoidal functor.

:::{prf:proposition} Composition and adjoints of braided functors
:label: prop-braided-functors

Let $\mathcal C$, $\mathcal D$, and $\mathcal E$ be braided monoidal categories.

1. Identity functors are braided. If $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal E$ are braided lax monoidal functors, then so is $GF$.
1. Let $\theta\colon F\Rightarrow G$ be a monoidal natural transformation that is an isomorphism. If the lax monoidal functor $F$ is braided, then so is $G$.
1. Let $F\colon\mathcal C\to\mathcal D$ be a braided strong monoidal functor with a right adjoint $G$. With the structure of {prf:ref}`thm-monoidal-adjunctions`(2) the lax monoidal functor $G$ is braided.

:::

:::{prf:proof}
(1) We have $GF(c)\,G(\mu^F)\,\mu^G=G(\mu^F)\,G(c_{FX,FY})\,\mu^G=G(\mu^F)\,\mu^G\,c_{GFX,GFY}$.

(2) We have $G(c)\,\mu^G(\theta_X\otimes\theta_Y)=G(c)\,\theta\,\mu^F=\theta\,F(c)\,\mu^F=\theta\,\mu^F\,c=\mu^G(\theta_Y\otimes\theta_X)\,c_{FX,FY}=\mu^G\,c_{GX,GY}(\theta_X\otimes\theta_Y)$, and $\theta_X\otimes\theta_Y$ is an isomorphism.

(3) Let $\delta=(\mu^F)^{-1}$. We compare the transposes of the morphisms $GX\otimes GY\to G(Y\otimes X)$. We have

$$
\begin{aligned}
\varepsilon\,F(G(c_{X,Y})\mu_{X,Y})&=c_{X,Y}\,\varepsilon\,F(\mu_{X,Y})=c_{X,Y}\,(\varepsilon_X\otimes\varepsilon_Y)\,\delta_{GX,GY}\\
&=(\varepsilon_Y\otimes\varepsilon_X)\,c_{FGX,FGY}\,\delta_{GX,GY}\\
&=(\varepsilon_Y\otimes\varepsilon_X)\,\delta_{GY,GX}\,F(c_{GX,GY})\\
&=\varepsilon\,F(\mu_{Y,X}\,c_{GX,GY}),
\end{aligned}
$$

where the fourth equality holds because $F$ is braided.
:::

:::{prf:proposition} Transport of braidings
:label: prop-transport-of-braidings

Let $F\colon\mathcal C\to\mathcal D$ be a strong monoidal functor, where $\mathcal D$ is a braided monoidal category.

1. Let $F$ be faithful, and let $c_{X,Y}\colon X\otimes Y\to Y\otimes X$ be isomorphisms with $F(c_{X,Y})\,\mu^F_{X,Y}=\mu^F_{Y,X}\,c_{FX,FY}$ for all objects $X$ and $Y$ of $\mathcal C$. Then $c$ is a braiding on $\mathcal C$, and it is a symmetry if the braiding of $\mathcal D$ is one.
1. If $F$ is fully faithful, then $\mathcal C$ has a braiding for which $F$ is braided.
1. Let $\mathcal B$ be a braided monoidal category, let $\mathcal A$ be a category, and let $\mathcal B\to\mathcal A$ be an equivalence of categories. Then $\mathcal A$ with the monoidal structure of {prf:ref}`prop-monoidal-equivalences`(2) has a braiding for which the two functors of the equivalence are braided. It is a symmetry if the braiding of $\mathcal B$ is one.

:::

:::{prf:proof}
(1) Naturality holds after the application of $F$, and $F$ is faithful. For the first hexagon identity we omit the associators; this is possible because $F(\alpha)$ corresponds to $\alpha$ under the comparison maps. Let $\mu^F_{X,Y,Z}\colon FX\otimes FY\otimes FZ\to F(X\otimes Y\otimes Z)$ be the composite of comparison maps. By naturality

$$
\begin{aligned}
F\bigl((1\otimes c_{X,Z})(c_{X,Y}\otimes1)\bigr)\,\mu^F_{X,Y,Z}&=\mu^F_{Y,Z,X}\,(1\otimes c_{FX,FZ})(c_{FX,FY}\otimes1)\\
&=\mu^F_{Y,Z,X}\,c_{FX,FY\otimes FZ}
\end{aligned}
$$

and $F(c_{X,Y\otimes Z})\,\mu^F_{X,Y,Z}=\mu^F_{Y\otimes Z,X}\,c_{FX,F(Y\otimes Z)}\,(1\otimes\mu^F_{Y,Z})=\mu^F_{Y,Z,X}\,c_{FX,FY\otimes FZ}$. So the hexagon identity holds, and the second one is similar. If $c_{FY,FX}c_{FX,FY}=1$, then $F(c_{Y,X}c_{X,Y})\mu^F_{X,Y}=\mu^F_{X,Y}$, and hence $c_{Y,X}c_{X,Y}=1$.

(2) There is a unique morphism $c_{X,Y}$ with $F(c_{X,Y})=\mu^F_{Y,X}\,c_{FX,FY}\,(\mu^F_{X,Y})^{-1}$, and it is an isomorphism because $F$ is conservative. So (1) applies. The braiding is determined by $F$, since a braided functor satisfies this equation.

(3) We apply (2) to the quasi-inverse $\mathcal A\to\mathcal B$, which is a strong monoidal functor. The functor $\mathcal B\to\mathcal A$ is a right adjoint of it, so it is braided by {prf:ref}`prop-braided-functors`(3).
:::

:::{prf:example} Symmetries and braidings
:label: ex-braided-monoidal-categories

1. A category with finite products and with the Cartesian tensor product of {prf:ref}`prop-cartesian-tensor-products` is a symmetric monoidal category: the symmetry $X\times Y\to Y\times X$ is the morphism with the components $\operatorname{pr}_2$ and $\operatorname{pr}_1$. The equations hold because the two sides have the same components.
1. The modules over a commutative ring $R$ form a symmetric monoidal category with the tensor product and with $c(x\otimes y)=y\otimes x$.
1. If $\mathcal C$ is braided and $\mathcal J$ is a category, then $\mathcal C^{\mathcal J}$ with the tensor product of {prf:ref}`prop-constructions-of-monoidal-categories` is braided with $(c_{F,G})_j=c_{F(j),G(j)}$. It is symmetric if $\mathcal C$ is. A full subcategory as in the same proposition is braided by {prf:ref}`prop-transport-of-braidings`(2).
1. Let $k$ be a field, let $G$ be an abelian group, and let $\mathcal C$ be the category of $G$-graded vector spaces $V=\bigoplus_{g\in G}V_g$ over $k$ with $(V\otimes W)_g=\bigoplus_{ab=g}V_a\otimes W_b$. Let $\chi\colon G\times G\to k^\times$ be a map. The formula $c(v\otimes w)=\chi(a,b)\,w\otimes v$ for $v\in V_a$ and $w\in W_b$ defines a natural isomorphism $V\otimes W\to W\otimes V$. The hexagon identities are the equations $\chi(a,bb')=\chi(a,b)\chi(a,b')$ and $\chi(aa',b)=\chi(a,b)\chi(a',b)$, so $c$ is a braiding if and only if $\chi$ is a homomorphism in each variable. It is a symmetry if and only if also $\chi(a,b)\chi(b,a)=1$ for all $a$ and $b$. For $G=\mathbb Z$ and $\chi(a,b)=q^{ab}$ with $q\in k^\times$ this holds if and only if $q^2=1$. The case $q=-1$ gives the sign rule for graded vector spaces.
1. Let $M$ be a monoid. The monoidal category with the elements of $M$ as objects and with only identity morphisms, as in {prf:ref}`ex-monoidal-adjunctions`(1), has a braiding if and only if $M$ is commutative. More generally, in a braided monoidal category $X\otimes Y\cong Y\otimes X$ for all objects, so the monoid of isomorphism classes in {prf:ref}`ex-monoidal-adjunctions`(2) is commutative.

:::

% history

Kelly defines symmetries by the hexagon identity, the unit equation, and the condition that the symmetry is its own inverse, and remarks that the unit equation determines one unitor by the other, so that only the remaining axioms are needed (Section 1.4 of {cite}`Kelly2005`). Johnson and Yau attribute to Joyal and Street the coherence theorem for braided monoidal categories, by which the equality of two formal composites of braidings can be decided by their underlying braids (Section 1.2 of {cite}`JohnsonYau2020`). Selinger's survey describes the graphical language in which such equations become isotopies of diagrams (Sections 3.3 and 3.5 of {cite}`Selinger2011`). Hyland, López Franco, and Vasilakopoulou recall that the tensor product of a braided monoidal category is a strong monoidal functor, and that it is braided if the braiding is a symmetry (Section 2 of {cite}`HylandLopezFrancoVasilakopoulou2017`). Fausk, Hu, and May note that a right adjoint of a strong symmetric monoidal functor is lax symmetric monoidal (Section 1 of {cite}`FauskHuMay2003`).

% formalisation-note

In Mathlib, braided and symmetric monoidal categories are in `Mathlib/CategoryTheory/Monoidal/Braided/Basic.lean` by Kim Morrison. The braidings on the opposite and the reversed monoidal category are in `Mathlib/CategoryTheory/Monoidal/Braided/Opposite.lean`, also by Kim Morrison, and the transport along an equivalence is by Dagur Asgeirsson in `Mathlib/CategoryTheory/Monoidal/Braided/Transport.lean`. The links do not cover the third part of {prf:ref}`prop-braided-functors`, and of {prf:ref}`ex-braided-monoidal-categories` they cover only the categories of functors.
