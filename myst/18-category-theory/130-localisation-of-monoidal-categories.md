(sec-localisation-of-monoidal-categories)=
# Localisation of monoidal categories

A localisation of a monoidal category at a class of arrows is again a monoidal category if the tensor product respects this class. For example, let $k$ be a field. The tensor product of complexes of $k$-vector spaces preserves quasi-isomorphisms. So the derived category of $k$-vector spaces is a monoidal category, and the localisation functor is monoidal.

This page contains the following statements.

* {prf:ref}`def-monoidal-class-of-arrows` introduces monoidal classes of arrows, and {prf:ref}`prop-monoidal-classes-of-arrows` describes how they arise.
* {prf:ref}`thm-localisation-of-a-monoidal-category` constructs the monoidal structure on the localisation.
* {prf:ref}`thm-universal-property-of-monoidal-localisations` is the universal property of the localisation for monoidal functors.
* {prf:ref}`thm-localisation-of-braided-categories` is about braidings and symmetries.
* {prf:ref}`ex-localisation-of-monoidal-categories` contains examples.

We use the notation of [](#sec-monoidal-categories) and [](#sec-localisation-of-categories). The comparison maps of a monoidal functor $F$ are $e^F$ and $\mu^F$. Throughout, $\mathcal C$ is a monoidal category with the tensor product $\otimes$, the unit object $I$, the associator $\alpha$, and the unitors $\lambda$ and $\rho$.

:::{prf:definition} Monoidal class of arrows
:label: def-monoidal-class-of-arrows

A class $W$ of arrows of $\mathcal C$ is *monoidal* if it contains all identities, is closed under composition, and contains $1_X\otimes s$ and $s\otimes1_X$ for all $s\in W$ and all objects $X$ of $\mathcal C$.
:::

:::{prf:proposition} Properties of monoidal classes
:label: prop-monoidal-classes-of-arrows

1. Let $W$ be a class of arrows of $\mathcal C$ that contains all identities and is closed under composition. It is monoidal if and only if $s\otimes t\in W$ for all $s,t\in W$.
1. Let $F\colon\mathcal C\to\mathcal D$ be a strong monoidal functor, and let $W$ be a monoidal class of arrows of $\mathcal D$ that contains every arrow isomorphic to one of its elements. Then the class $F^{-1}(W)$ of the arrows $s$ with $F(s)\in W$ is monoidal. In particular, the class of all arrows that $F$ inverts is monoidal.
1. Let $\mathcal C$ be a closed braided monoidal category, and let $P$ be a class of objects of $\mathcal C$ such that $[Y,Z]\in P$ for all $Z\in P$ and all objects $Y$ of $\mathcal C$. Then the class of $P$-local equivalences is monoidal.

:::

:::{prf:proof}
(1) This follows from $s\otimes t=(s\otimes1)(1\otimes t)$.

(2) The class $F^{-1}(W)$ contains the identities and is closed under composition. By the naturality of $\mu^F$ the arrow $F(1_X\otimes s)$ is isomorphic to $1_{FX}\otimes F(s)$, and $F(s\otimes1_X)$ is isomorphic to $F(s)\otimes1_{FX}$. The class of all isomorphisms of $\mathcal D$ is monoidal, and this gives the last assertion.

(3) The $P$-local equivalences contain the identities and are closed under composition by {prf:ref}`prop-properties-of-local-equivalences`(2). Let $s\colon X\to X'$ be a $P$-local equivalence, and let $Z\in P$. The adjunction identifies the map $\mathcal C(X'\otimes Y,Z)\to\mathcal C(X\otimes Y,Z)$ given by $s\otimes1_Y$ with the map $\mathcal C(X',[Y,Z])\to\mathcal C(X,[Y,Z])$ given by $s$, which is bijective. So $s\otimes1_Y$ is a $P$-local equivalence. The braiding shows that $1_Y\otimes s$ is isomorphic to $s\otimes1_Y$, and hence also a $P$-local equivalence.
:::

:::{prf:theorem} The localised monoidal category
:label: thm-localisation-of-a-monoidal-category

Let $W$ be a monoidal class of arrows of $\mathcal C$, and let $L\colon\mathcal C\to\mathcal D$ be a localisation at $W$.

1. There are a functor $\otimes'\colon\mathcal D\times\mathcal D\to\mathcal D$ and isomorphisms $\mu_{X,Y}\colon LX\otimes'LY\to L(X\otimes Y)$ that are natural in $X$ and $Y$.
1. Let $\otimes'$ and $\mu$ be as in (1), and let $e\colon I'\to L(I)$ be an isomorphism of $\mathcal D$. There are unique natural isomorphisms $\alpha'$, $\lambda'$, and $\rho'$ for which $\mathcal D$ is a monoidal category with the tensor product $\otimes'$ and the unit object $I'$, and $L$ is a strong monoidal functor with the comparison maps $e$ and $\mu$.

:::

:::{prf:proof}
(1) The functor $\mathcal C\times\mathcal C\to\mathcal D$, $(X,Y)\mapsto L(X\otimes Y)$, maps $(s,1)$ and $(1,s)$ to isomorphisms for $s\in W$. So {prf:ref}`cor-functors-of-two-variables-and-localisation` applies.

(2) If $L$ is a monoidal functor, then

$$
\alpha'_{LX,LY,LZ}=(1\otimes'\mu_{Y,Z})^{-1}\,\mu_{X,Y\otimes Z}^{-1}\,L(\alpha_{X,Y,Z})\,\mu_{X\otimes Y,Z}\,(\mu_{X,Y}\otimes'1)
$$

for all objects $X$, $Y$, and $Z$ of $\mathcal C$, and

$$
\lambda'_{LX}=L(\lambda_X)\,\mu_{I,X}\,(e\otimes'1),\qquad\rho'_{LX}=L(\rho_X)\,\mu_{X,I}\,(1\otimes'e).
$$

The right-hand sides are natural isomorphisms between functors on $\mathcal C^3$ and $\mathcal C$ that factor through $\mathcal D^3$ and $\mathcal D$. By {prf:ref}`cor-functors-of-two-variables-and-localisation`, for three variables, and by {prf:ref}`thm-categorical-localisation-universal-property` they are induced by unique natural isomorphisms $\alpha'$, $\lambda'$, and $\rho'$. So these are the only candidates, and $L$ satisfies the equations of a strong monoidal functor.

It remains to show the pentagon and triangle identities. Both sides of the pentagon identity are natural transformations between functors on $\mathcal D^4$. By {prf:ref}`cor-functors-of-two-variables-and-localisation` it suffices to consider the objects $LX$, $LY$, $LZ$, and $LV$. The isomorphisms $\mu$ identify every tensor product of these four objects with the image under $L$ of the corresponding tensor product of $X$, $Y$, $Z$, and $V$. Under these identifications $\alpha'_{LX,LY,LZ}\otimes'1_{LV}$ is $L(\alpha_{X,Y,Z}\otimes1_V)$, by the formula for $\alpha'_{LX,LY,LZ}$ and the naturality of $\mu$. By the naturality of $\alpha'$ for the arrow $\mu_{X,Y}$, the arrow $\alpha'_{LX\otimes'LY,LZ,LV}$ is identified with $L(\alpha_{X\otimes Y,Z,V})$. The other three arrows in the pentagon are treated in the same way. So the pentagon identity in $\mathcal D$ is the image under $L$ of the pentagon identity in $\mathcal C$. In the same way the isomorphisms $\mu$ and $e$ identify the triangle identity for $LX$ and $LY$ with the image of the triangle identity for $X$ and $Y$.
:::

:::{prf:theorem} Universal property for monoidal functors
:label: thm-universal-property-of-monoidal-localisations

Let $L\colon\mathcal C\to\mathcal D$ be a strong monoidal functor that is a localisation at a monoidal class $W$, and let $\mathcal E$ be a monoidal category.

1. Let $G\colon\mathcal C\to\mathcal E$ be a lax monoidal functor, $F\colon\mathcal D\to\mathcal E$ a functor, and $\theta\colon FL\to G$ a natural isomorphism. There is a unique structure of a lax monoidal functor on $F$ for which $\theta$ is monoidal. If $G$ is strong monoidal, then so is $F$.
1. Let $F,F'\colon\mathcal D\to\mathcal E$ be lax monoidal functors. A natural transformation $\sigma\colon F\to F'$ is monoidal if and only if $\sigma L\colon FL\to F'L$ is monoidal.
1. Composition with $L$ is an equivalence from the category of strong monoidal functors $\mathcal D\to\mathcal E$ and monoidal natural transformations to the category of strong monoidal functors $\mathcal C\to\mathcal E$ that invert $W$ and monoidal natural transformations. The same holds for lax monoidal functors.

:::

:::{prf:proof}
(1) The comparison maps of the composite $FL$ are $F(\mu^L)\mu^F$ and $F(e^L)e^F$. So $\theta$ is monoidal if and only if

$$
\mu^F_{LX,LY}=F(\mu^L_{X,Y})^{-1}\,\theta_{X\otimes Y}^{-1}\,\mu^G_{X,Y}\,(\theta_X\otimes\theta_Y),\qquad e^F=F(e^L)^{-1}\,\theta_I^{-1}\,e^G .
$$

The right-hand side of the first equation is natural in $X$ and $Y$. By {prf:ref}`cor-functors-of-two-variables-and-localisation` it is induced by a unique natural transformation $\mu^F$ between the functors $(A,B)\mapsto FA\otimes FB$ and $(A,B)\mapsto F(A\otimes B)$ on $\mathcal D\times\mathcal D$. It is an isomorphism if $\mu^G$ is one. It remains to show the axioms of a lax monoidal functor. By the same corollary it suffices to consider objects $LX$, $LY$, and $LZ$. The maps $F(\mu^L)\mu^F$ and $F(e^L)e^F$ satisfy the axioms, because $\theta$ identifies them with $\mu^G$ and $e^G$. By the naturality of $\mu^F$ and the axioms for $L$, the two sides of the associativity axiom for $F$ at $LX$, $LY$, $LZ$ become the two sides of the axiom for $FL$ at $X$, $Y$, $Z$ after composition with the isomorphism

$$
F\bigl(\mu^L_{X,Y\otimes Z}(1\otimes\mu^L_{Y,Z})\bigr)\colon F(LX\otimes(LY\otimes LZ))\longrightarrow FL(X\otimes(Y\otimes Z)).
$$

So the axiom holds. In the same way the axioms for the unit at $LX$ follow from the axioms for $FL$ at $X$.

(2) If $\sigma$ is monoidal, then so is $\sigma L$. Conversely, suppose that $\sigma L$ is monoidal. By the naturality of $\sigma$ we have

$$
\begin{aligned}
F'(\mu^L_{X,Y})\,\sigma_{LX\otimes LY}\,\mu^F_{LX,LY}&=\sigma_{L(X\otimes Y)}\,F(\mu^L_{X,Y})\,\mu^F_{LX,LY}\\
&=F'(\mu^L_{X,Y})\,\mu^{F'}_{LX,LY}\,(\sigma_{LX}\otimes\sigma_{LY}).
\end{aligned}
$$

We cancel the isomorphism $F'(\mu^L_{X,Y})$ and use {prf:ref}`cor-functors-of-two-variables-and-localisation`. The equation for the unit follows in the same way.

(3) By (2) and {prf:ref}`thm-categorical-localisation-universal-property` the functor is fully faithful. Let $G$ be a monoidal functor that inverts $W$. By the same theorem there are a functor $F$ and an isomorphism $\theta\colon FL\to G$, and (1) applies.
:::

:::{prf:theorem} Localisation of braided monoidal categories
:label: thm-localisation-of-braided-categories

Let $L\colon\mathcal C\to\mathcal D$ be a strong monoidal functor that is a localisation at a monoidal class $W$, and let $c$ be a braiding on $\mathcal C$.

1. There is a unique braiding on $\mathcal D$ for which $L$ is a braided monoidal functor. If $c$ is a symmetry, then so is this braiding.
1. Let $\mathcal E$ be a braided monoidal category, and let $F\colon\mathcal D\to\mathcal E$ be a lax monoidal functor. Then $F$ is braided if and only if $FL$ is braided.

:::

:::{prf:proof}
(1) The functor $L$ is braided if and only if the braiding $c'$ of $\mathcal D$ satisfies

$$
c'_{LX,LY}=(\mu^L_{Y,X})^{-1}\,L(c_{X,Y})\,\mu^L_{X,Y}
$$

for all $X$ and $Y$. By {prf:ref}`cor-functors-of-two-variables-and-localisation` there is a unique natural isomorphism $c'$ with this property. By the same corollary it suffices to verify the hexagon identities for objects $LX$, $LY$, and $LZ$. As in the proof of {prf:ref}`thm-localisation-of-a-monoidal-category`, the isomorphisms $\mu^L$ identify $c'_{LX,LY}\otimes1$ with $L(c_{X,Y}\otimes1)$, and by the naturality of $c'$ they identify $c'_{LX,LY\otimes LZ}$ with $L(c_{X,Y\otimes Z})$. So the hexagon identities are the images under $L$ of those in $\mathcal C$. If $c_{Y,X}c_{X,Y}=1$ for all $X$ and $Y$, then $c'_{LY,LX}c'_{LX,LY}=1$.

(2) A composite of braided functors is braided. Conversely, let $FL$ be braided. Then

$$
\begin{aligned}
F(\mu^L_{Y,X})\,F(c'_{LX,LY})\,\mu^F_{LX,LY}
&=FL(c_{X,Y})\,F(\mu^L_{X,Y})\,\mu^F_{LX,LY}\\
&=F(\mu^L_{Y,X})\,\mu^F_{LY,LX}\,c_{FLX,FLY}.
\end{aligned}
$$

We cancel $F(\mu^L_{Y,X})$ and use {prf:ref}`cor-functors-of-two-variables-and-localisation` again.
:::

:::{prf:example} Localised monoidal categories
:label: ex-localisation-of-monoidal-categories

1. Let $R$ be a commutative ring. By {prf:ref}`thm-monoidal-category-of-complexes` the complexes of $R$-modules form a symmetric monoidal category. A homotopy $s$ between morphisms $f$ and $g$ of complexes induces a homotopy between $f\otimes1_Z$ and $g\otimes1_Z$. So the homotopy equivalences form a monoidal class, and the homotopy category $\mathrm K(R)$ is a symmetric monoidal category.
1. Let $k$ be a field. By the Künneth formula, $H^n(X\otimes_kY)$ is the direct sum of the vector spaces $H^p(X)\otimes_kH^q(Y)$ with $p+q=n$. So the quasi-isomorphisms form a monoidal class, and the derived category $\mathrm D(k)$ is a symmetric monoidal category. For the ring $\mathbb Z$ the quasi-isomorphisms are not a monoidal class. For let $X$ be the complex $\mathbb Z\xrightarrow{2}\mathbb Z$ with its quasi-isomorphism $X\to\mathbb Z/2$. The complex $X\otimes\mathbb Z/2$ has two cohomology groups that are not $0$.
1. Let $S$ be a multiplicatively closed subset of a commutative ring $R$, and let $P$ be the class of the $R$-modules on which $S$ acts by bijections. If $Z\in P$, then $\mathrm{Hom}_R(Y,Z)\in P$ for all $R$-modules $Y$. So the $P$-local equivalences form a monoidal class by {prf:ref}`prop-monoidal-classes-of-arrows`(3). The localisation is the functor $M\mapsto S^{-1}M$, and its comparison maps are the isomorphisms $S^{-1}M\otimes_{S^{-1}R}S^{-1}N\cong S^{-1}(M\otimes_RN)$.
1. Let $\mathcal C$ be a category with finite products, regarded as a monoidal category with the tensor product $X\times Y$. Let $W$ be a class of arrows that contains the identities, is closed under composition, and contains $s\times t$ for all $s,t\in W$. By {prf:ref}`thm-finite-products-in-localisations` the localisation $\mathcal D$ has finite products, and $L$ preserves them. So the monoidal structure on $\mathcal D$ is again given by products.

:::

% history

Kock and Toën explain that Quillen considered the localisation of monoidal structures from the beginning of the theory of model categories, and that Hovey weakened the condition on the unit object (Sections 2.1 and 2.2 of {cite}`KockToen2005`). In a monoidal model category the tensor product respects only the weak equivalences between cofibrant objects. So one localises the full subcategory of the cofibrant objects together with the unit object. If the unit object is cofibrant, then the weak equivalences between cofibrant objects form a monoidal class. Kock and Toën describe monoidal categories by simplicial objects. In this language the localisation of a monoidal category at a class of arrows that the tensor product preserves is immediately monoidal, because the localisation preserves finite products (Section 1.5 of {cite}`KockToen2005`). Hinich and Moerdijk prove an analogous theorem for symmetric monoidal $\infty$-categories whose structure maps are only lax {cite:p}`HinichMoerdijk2025`. The case of a localisation with a fully faithful right adjoint is the reflection theorem on [](#sec-exponential-ideals), which Lack and Street attribute to Day {cite:p}`LackStreet2015`.

% formalisation-note

In Mathlib, Joël Riou and Dagur Asgeirsson formalise these results in the files `Basic.lean`, `Braided.lean`, and `Functor.lean` of the directory `Mathlib/CategoryTheory/Localization/Monoidal`. Mathlib constructs the monoidal structure for a given isomorphism between the image of the unit object and another object, as in {prf:ref}`thm-localisation-of-a-monoidal-category`(2). The links do not cover the part on closed monoidal categories in {prf:ref}`prop-monoidal-classes-of-arrows` and the examples.
