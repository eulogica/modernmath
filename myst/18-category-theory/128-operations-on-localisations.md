(sec-operations-on-localisations)=
# Operations on localisations

The localisation of a category at a class of arrows is compatible with many constructions. One can localise in several steps, localise the factors of a product one by one, and pass to adjoint functors and finite products on the localised categories. For example, the homotopy category of topological spaces can be obtained in two steps. One first identifies homotopic maps, and then inverts the weak homotopy equivalences.

This page contains the following statements.

* {prf:ref}`lem-criterion-for-localisations` characterises localisations by their universal property, and {prf:ref}`prop-localisations-and-equivalences` is about equivalences and opposite categories.
* {prf:ref}`thm-localisation-in-steps` is about localisation in two steps.
* {prf:ref}`thm-localisation-of-products` and {prf:ref}`cor-functors-of-two-variables-and-localisation` are about products of categories and functors of two variables.
* {prf:ref}`lem-induction-on-arrows-of-a-localisation` is an induction principle for the arrows of a localisation.
* {prf:ref}`prop-adjoint-functors-between-localisations` and {prf:ref}`thm-localisation-by-adjoint-functors` are about adjoint functors.
* {prf:ref}`thm-finite-products-in-localisations` and {prf:ref}`cor-localisation-of-additive-categories` are about finite products and additive categories.
* {prf:ref}`def-localiser` and {prf:ref}`prop-localised-equivalences` are about functors that induce equivalences of localised categories.
* {prf:ref}`thm-localisation-and-quotient-categories` compares localisations with quotient categories.
* {prf:ref}`ex-operations-on-localisations` contains examples.

We use the notation of [](#sec-localisation-of-categories). For a class $W$ of arrows of a category $\mathcal C$ and a category $\mathcal E$, the full subcategory of $\mathcal E^{\mathcal C}$ on the functors that invert $W$ is $(\mathcal E^{\mathcal C})_W$. Composition with a functor $L\colon\mathcal C\to\mathcal D$ is the functor $L^*\colon\mathcal E^{\mathcal D}\to\mathcal E^{\mathcal C}$, $H\mapsto HL$. An arrow $s$ of $\mathcal C$ is *isomorphic* to an arrow $s'$ if there are isomorphisms $a$ and $b$ with $bs=s'a$. A functor that inverts an arrow inverts all arrows isomorphic to it.

## Equivalences, composites, and products

:::{prf:lemma} Criterion for localisations
:label: lem-criterion-for-localisations

Let $W$ be a class of arrows of a category $\mathcal C$, and let $L\colon\mathcal C\to\mathcal D$ be a functor that inverts $W$.

1. The functor $L$ is a localisation at $W$ if and only if $L^*\colon\mathcal E^{\mathcal D}\to(\mathcal E^{\mathcal C})_W$ is an equivalence of categories for every category $\mathcal E$.
1. Let $W'$ be a class of arrows of $\mathcal C$ with $W\subseteq W'$. If $L$ is a localisation at $W$ and inverts $W'$, then it is a localisation at $W'$.

:::

:::{prf:proof}
(1) If $L$ is a localisation, then $L^*$ is an equivalence by {prf:ref}`thm-categorical-localisation-universal-property`. Conversely, suppose that all functors $L^*$ are equivalences. We have $L=\overline LQ$, where $Q\colon\mathcal C\to\mathcal C[W^{-1}]$ is the path construction, and $L^*=Q^*\,\overline L^*$. The functor $Q^*$ is an equivalence onto $(\mathcal E^{\mathcal C})_W$ too. So $\overline L^*\colon\mathcal E^{\mathcal D}\to\mathcal E^{\mathcal C[W^{-1}]}$ is an equivalence for every $\mathcal E$. We take $\mathcal E=\mathcal C[W^{-1}]$ and find a functor $R\colon\mathcal D\to\mathcal C[W^{-1}]$ with $R\overline L\cong1$. Then $\overline LR\overline L\cong\overline L$. For $\mathcal E=\mathcal D$ the functor $\overline L^*$ is fully faithful, and hence $\overline LR\cong1$. So $\overline L$ is an equivalence.

(2) A functor that inverts $W'$ also inverts $W$. So every functor in $(\mathcal E^{\mathcal C})_{W'}$ is isomorphic to $HL$ for a functor $H$ on $\mathcal D$. All functors $HL$ invert $W'$, and $L^*$ is fully faithful. So $L^*$ is an equivalence onto $(\mathcal E^{\mathcal C})_{W'}$, and (1) applies.
:::

:::{prf:proposition} Equivalences and opposite categories
:label: prop-localisations-and-equivalences

Let $W$ be a class of arrows of a category $\mathcal C$, and let $L\colon\mathcal C\to\mathcal D$ be a functor.

1. Let $L$ be a localisation at $W$. If $E\colon\mathcal D\to\mathcal D'$ is an equivalence of categories, then every functor $L'\cong EL$ is a localisation at $W$.
1. Let $E\colon\mathcal C'\to\mathcal C$ be an equivalence of categories, and let $W'$ be a class of arrows of $\mathcal C'$ such that every element of $E(W')$ is isomorphic to an element of $W$. If $L$ inverts $W$ and $LE$ is a localisation at $W'$, then $L$ is a localisation at $W$.
1. The functor $L$ is a localisation at $W$ if and only if $L^{\mathrm{op}}\colon\mathcal C^{\mathrm{op}}\to\mathcal D^{\mathrm{op}}$ is a localisation at $W^{\mathrm{op}}$.

:::

:::{prf:proof}
We use {prf:ref}`lem-criterion-for-localisations`. An equivalence $E$ induces equivalences $E^*$ of functor categories, and isomorphic functors $L'\cong EL$ induce isomorphic functors $(L')^*\cong L^*E^*$. This proves (1).

(2) Let $F\colon\mathcal C\to\mathcal E$ be a functor. If $F$ inverts $W$, then $FE$ inverts $W'$. Conversely, if $FE$ inverts $W'$, then $FE\cong HLE$ for a functor $H\colon\mathcal D\to\mathcal E$. So $F\cong HL$, because $E^*$ is fully faithful, and $F$ inverts $W$. Hence $E^*$ restricts to an equivalence from $(\mathcal E^{\mathcal C})_W$ to $(\mathcal E^{\mathcal C'})_{W'}$. Its composite with $L^*$ is $(LE)^*$, which is an equivalence. So $L^*$ is an equivalence.

(3) A functor $\mathcal C^{\mathrm{op}}\to\mathcal E$ that inverts $W^{\mathrm{op}}$ is the same thing as a functor $\mathcal C\to\mathcal E^{\mathrm{op}}$ that inverts $W$. So the criterion for $L^{\mathrm{op}}$ and all categories $\mathcal E$ is the criterion for $L$ and all categories $\mathcal E^{\mathrm{op}}$.
:::

:::{prf:theorem} Localisation in steps
:label: thm-localisation-in-steps

Let $L_1\colon\mathcal C\to\mathcal D$ be a localisation at a class $W_1$ of arrows of $\mathcal C$, and let $L_2\colon\mathcal D\to\mathcal D'$ be a functor.

1. Let $W_3$ be a class of arrows of $\mathcal C$ with $W_1\subseteq W_3$ that $L_2L_1$ inverts, and let $L_2$ be a localisation at a class $W_2$ such that every element of $W_2$ is isomorphic to an element of $L_1(W_3)$. Then $L_2L_1$ is a localisation at $W_3$.
1. If $L_2L_1$ is a localisation at a class $W_3$ with $W_1\subseteq W_3$, then $L_2$ is a localisation at $L_1(W_3)$.

:::

:::{prf:proof}
We use {prf:ref}`lem-criterion-for-localisations`. By {prf:ref}`thm-categorical-localisation-universal-property` the functor $L_1^*$ is fully faithful.

(1) The functor $(L_2L_1)^*=L_1^*L_2^*$ is fully faithful as a composite of two fully faithful functors. Let $F\colon\mathcal C\to\mathcal E$ be a functor that inverts $W_3$. It inverts $W_1$, and so there is a functor $F'\colon\mathcal D\to\mathcal E$ with $F'L_1\cong F$. For $s\in W_3$ the arrow $F'L_1(s)$ is isomorphic to $F(s)$, and hence invertible. So $F'$ inverts $W_2$, and there is a functor $F''$ with $F''L_2\cong F'$. Thus $F''L_2L_1\cong F$.

(2) The functor $L_2$ inverts $L_1(W_3)$. Since $L_1^*$ and $L_1^*L_2^*=(L_2L_1)^*$ are fully faithful, so is $L_2^*$. If $F\colon\mathcal D\to\mathcal E$ inverts $L_1(W_3)$, then $FL_1$ inverts $W_3$, and there is a functor $H$ with $HL_2L_1\cong FL_1$. As $L_1^*$ is fully faithful, $HL_2\cong F$.
:::

For classes $W_1$ and $W_2$ of arrows of $\mathcal C_1$ and $\mathcal C_2$, let $W_1\times W_2$ be the class of the arrows $(s_1,s_2)$ of $\mathcal C_1\times\mathcal C_2$ with $s_1\in W_1$ and $s_2\in W_2$.

:::{prf:theorem} Localisation of products
:label: thm-localisation-of-products

Let $J$ be a finite set. For each $j\in J$ let $W_j$ be a class of arrows of a category $\mathcal C_j$ that contains all identities, and let $L_j\colon\mathcal C_j\to\mathcal D_j$ be a localisation at $W_j$. Then

$$
\prod_{j\in J}L_j\colon\prod_{j\in J}\mathcal C_j\longrightarrow\prod_{j\in J}\mathcal D_j
$$

is a localisation at the class $\prod_jW_j$ of the families $(s_j)$ with $s_j\in W_j$.
:::

:::{prf:proof}
For $J=\varnothing$ both products are the category with one arrow. By induction it suffices to treat two factors. Let $\mathcal E$ be a category. A functor $F\colon\mathcal C_1\times\mathcal C_2\to\mathcal E$ corresponds to the functor $F^\flat\colon\mathcal C_1\to\mathcal E^{\mathcal C_2}$ with $F^\flat(X)=F(X,-)$, and this is an isomorphism of functor categories. We have $F(s_1,s_2)=F(s_1,1)F(1,s_2)$, and the arrows $(s_1,1)$ and $(1,s_2)$ belong to $W_1\times W_2$ because the classes contain the identities. So $F$ inverts $W_1\times W_2$ if and only if $F^\flat$ takes its values in $(\mathcal E^{\mathcal C_2})_{W_2}$ and inverts $W_1$.

By {prf:ref}`thm-categorical-localisation-universal-property` the functors from $\mathcal D_1$ to $(\mathcal E^{\mathcal C_2})_{W_2}$ are equivalent, by composition with $L_1$, to the functors $\mathcal C_1\to(\mathcal E^{\mathcal C_2})_{W_2}$ that invert $W_1$. The equivalence $L_2^*\colon\mathcal E^{\mathcal D_2}\to(\mathcal E^{\mathcal C_2})_{W_2}$ induces an equivalence from the functors $\mathcal D_1\to\mathcal E^{\mathcal D_2}$ to the functors $\mathcal D_1\to(\mathcal E^{\mathcal C_2})_{W_2}$. The composite is $(L_1\times L_2)^*$, regarded as a functor from $\mathcal E^{\mathcal D_1\times\mathcal D_2}$ to $(\mathcal E^{\mathcal C_1\times\mathcal C_2})_{W_1\times W_2}$. So {prf:ref}`lem-criterion-for-localisations` applies.
:::

:::{prf:corollary} Functors of two variables
:label: cor-functors-of-two-variables-and-localisation

For $j=1,2$ let $W_j$ be a class of arrows of $\mathcal C_j$ that contains all identities, and let $L_j\colon\mathcal C_j\to\mathcal D_j$ be a localisation at $W_j$. Let $F\colon\mathcal C_1\times\mathcal C_2\to\mathcal E$ be a functor such that $F(s_1,1_{X_2})$ and $F(1_{X_1},s_2)$ are isomorphisms for all $s_j\in W_j$ and all objects $X_j$ of $\mathcal C_j$. There is a functor $\overline F\colon\mathcal D_1\times\mathcal D_2\to\mathcal E$ with $\overline F(L_1\times L_2)\cong F$. If $H,K\colon\mathcal D_1\times\mathcal D_2\to\mathcal E$ are functors, then every natural transformation $H(L_1\times L_2)\to K(L_1\times L_2)$ is induced by a unique natural transformation $H\to K$. The same is true for functors of $n$ variables for every $n\ge1$.
:::

:::{prf:proof}
We have $F(s_1,s_2)=F(s_1,1)F(1,s_2)$. So $F$ inverts $W_1\times W_2$, and the assertion is {prf:ref}`thm-categorical-localisation-universal-property` for the localisation $L_1\times L_2$ of {prf:ref}`thm-localisation-of-products`.
:::

:::{prf:lemma} Induction on the arrows of a localisation
:label: lem-induction-on-arrows-of-a-localisation

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows.

1. Let $X$ be an object of $\mathcal C$, and let $P$ be a class of pairs $(Y,\varphi)$ of an object $Y$ of $\mathcal C$ and an arrow $\varphi\colon LX\to LY$ with the following properties. It contains $(X,1_{LX})$. If it contains $(Y,\varphi)$, then it contains $(Z,L(f)\varphi)$ for all arrows $f\colon Y\to Z$ of $\mathcal C$ and $(Z,L(s)^{-1}\varphi)$ for all $s\colon Z\to Y$ in $W$. Then $P$ contains all such pairs.
1. Let $L'\colon\mathcal C\to\mathcal D'$ be another localisation at $W$. There is a unique family of bijections

   $$
   \mathcal D(LX,LY)\longrightarrow\mathcal D'(L'X,L'Y),\qquad X,Y\in\mathcal C,
   $$

   that is compatible with composition and maps $L(f)$ to $L'(f)$ for every arrow $f$ of $\mathcal C$.

:::

:::{prf:proof}
(1) The functor $\overline L\colon\mathcal C[W^{-1}]\to\mathcal D$ is full. So every arrow $\varphi\colon LX\to LY$ is the value of a path from $X$ to $Y$, whose steps are arrows of $\mathcal C$ and formal inverses of elements of $W$. The assertion follows by induction on the length of the path.

(2) By {prf:ref}`prop-equivalence-of-categorical-localisations` there are an equivalence $E\colon\mathcal D\to\mathcal D'$ and a natural isomorphism $\theta\colon EL\to L'$. The maps $\varphi\mapsto\theta_YE(\varphi)\theta_X^{-1}$ have the required properties. Such a family maps $1_{LX}$ to $1_{L'X}$, and hence $L(s)^{-1}$ to $L'(s)^{-1}$ for $s\in W$. So two families agree by (1).
:::

## Adjoint functors and finite products

:::{prf:proposition} Adjoint functors between localised categories
:label: prop-adjoint-functors-between-localisations

Let $F\colon\mathcal C_1\to\mathcal C_2$ be left adjoint to $G\colon\mathcal C_2\to\mathcal C_1$ with unit $\eta$ and counit $\epsilon$. For $j=1,2$ let $L_j\colon\mathcal C_j\to\mathcal D_j$ be a localisation at a class $W_j$ of arrows. Suppose that $L_2F$ inverts $W_1$ and that $L_1G$ inverts $W_2$, and let $F'\colon\mathcal D_1\to\mathcal D_2$ and $G'\colon\mathcal D_2\to\mathcal D_1$ be functors with natural isomorphisms

$$
\alpha\colon F'L_1\to L_2F,\qquad\beta\colon G'L_2\to L_1G .
$$

Then $F'$ is left adjoint to $G'$. There is a unique such adjunction whose unit $\eta'$ and counit $\epsilon'$ satisfy, for all objects $X$ of $\mathcal C_1$ and $Y$ of $\mathcal C_2$,

$$
\eta'_{L_1X}=G'(\alpha_X)^{-1}\,\beta_{FX}^{-1}\,L_1(\eta_X),\qquad
\epsilon'_{L_2Y}=L_2(\epsilon_Y)\,\alpha_{GY}\,F'(\beta_Y).
$$

:::

:::{prf:proof}
The right-hand sides are natural transformations $L_1\to G'F'L_1$ and $F'G'L_2\to L_2$. By {prf:ref}`thm-categorical-localisation-universal-property` they are induced by unique natural transformations $\eta'\colon1\to G'F'$ and $\epsilon'\colon F'G'\to1$. It remains to show the triangle identities, and again it suffices to do this for objects of the form $L_1X$ and $L_2Y$. The naturality of $\epsilon'$ for the isomorphism $\alpha_X$ gives

$$
\epsilon'_{F'L_1X}=\alpha_X^{-1}\,\epsilon'_{L_2FX}\,F'G'(\alpha_X).
$$

Hence

$$
\begin{aligned}
\epsilon'_{F'L_1X}\,F'(\eta'_{L_1X})
&=\alpha_X^{-1}\,L_2(\epsilon_{FX})\,\alpha_{GFX}\,F'(\beta_{FX})\,F'(\beta_{FX}^{-1})\,F'L_1(\eta_X)\\
&=\alpha_X^{-1}\,L_2(\epsilon_{FX})\,L_2F(\eta_X)\,\alpha_X=1 ,
\end{aligned}
$$

by the naturality of $\alpha$ and a triangle identity for $\eta$ and $\epsilon$. The other identity is shown in the same way.
:::

:::{prf:theorem} Localisation by adjoint functors
:label: thm-localisation-by-adjoint-functors

Let $F\colon\mathcal C\to\mathcal D$ be left adjoint to $G\colon\mathcal D\to\mathcal C$ with unit $\eta$ and counit $\epsilon$. The following conditions are equivalent.

1. The functor $G$ is fully faithful.
1. The counit $\epsilon\colon FG\to1$ is an isomorphism.
1. The functor $F$ is a localisation at the class of all arrows that it inverts.
1. The functor $F$ is a localisation at some class of arrows of $\mathcal C$.

If these conditions hold, then $F$ is a localisation at every class $W$ of arrows that contains all arrows $\eta_X$ and is inverted by $F$. Dually, $F$ is fully faithful if and only if $G$ is a localisation at some class of arrows, and then $G$ is a localisation at the class of all arrows that it inverts.
:::

:::{prf:proof}
The map $\mathcal D(Y,Y')\to\mathcal C(GY,GY')\cong\mathcal D(FGY,Y')$ is the composition with $\epsilon_Y$. So the Yoneda lemma shows that (1) and (2) are equivalent.

Suppose that (2) holds, and let $W$ be a class of arrows that is inverted by $F$ and contains all $\eta_X$. The arrows $\eta_X$ are inverted by $F$, since $\epsilon_{FX}F(\eta_X)=1$. So the class of all arrows inverted by $F$ is an example. We verify the criterion of {prf:ref}`lem-criterion-for-localisations`. If $H\colon\mathcal C\to\mathcal E$ inverts $W$, then $H\eta\colon H\to HGF$ is an isomorphism, and so $H\cong(HG)F$. Now let $H,K\colon\mathcal D\to\mathcal E$ be functors, and let $\beta\colon HF\to KF$ be a natural transformation. If $\beta=\gamma F$ for a natural transformation $\gamma\colon H\to K$, then the naturality of $\gamma$ gives $\gamma_Y=K(\epsilon_Y)\,\beta_{GY}\,H(\epsilon_Y)^{-1}$. Conversely, let $\gamma$ be defined by this formula. As $\epsilon_{FX}=F(\eta_X)^{-1}$, the naturality of $\beta$ for $\eta_X$ gives

$$
\gamma_{FX}=KF(\eta_X)^{-1}\,\beta_{GFX}\,HF(\eta_X)=\beta_X .
$$

So $F^*$ is an equivalence from $\mathcal E^{\mathcal D}$ to $(\mathcal E^{\mathcal C})_W$, and $F$ is a localisation at $W$. This proves (3), and (3) implies (4).

Suppose that (4) holds. By {prf:ref}`thm-categorical-localisation-universal-property` there is a unique natural transformation $\gamma\colon1_{\mathcal D}\to FG$ with $\gamma_{FX}=F(\eta_X)$ for all $X$. Then $\epsilon_{FX}\gamma_{FX}=1$ for all $X$, and hence $\epsilon\gamma=1$. By the naturality of $\gamma$ we have $\gamma_Y\epsilon_Y=FG(\epsilon_Y)\,\gamma_{FGY}=F(G(\epsilon_Y)\eta_{GY})=1$. So (2) holds.

The dual statement follows with {prf:ref}`prop-localisations-and-equivalences`(3) for the opposite categories, in which $G^{\mathrm{op}}$ is left adjoint to $F^{\mathrm{op}}$.
:::

:::{prf:theorem} Finite products in localisations
:label: thm-finite-products-in-localisations

Let $J$ be a finite set and let $\mathcal C$ be a category in which all products indexed by $J$ exist. Let $W$ be a class of arrows of $\mathcal C$ that contains all identities, such that $\prod_js_j\in W$ for every family $(s_j)_{j\in J}$ of elements of $W$. If $L\colon\mathcal C\to\mathcal D$ is a localisation at $W$, then all products indexed by $J$ exist in $\mathcal D$, and $L$ preserves them. The dual statement holds for coproducts.
:::

:::{prf:proof}
The diagonal functor $\Delta\colon\mathcal C\to\mathcal C^J$ is left adjoint to the product functor $P\colon\mathcal C^J\to\mathcal C$, and the components of the counit $\Delta P\to1$ are the projections. By {prf:ref}`thm-localisation-of-products` the functor $L^J\colon\mathcal C^J\to\mathcal D^J$ is a localisation at the class $W^J$ of the families of elements of $W$. The functor $\Delta$ maps $W$ to $W^J$, and by hypothesis $P$ maps $W^J$ to $W$. The diagonal functor $\Delta'$ of $\mathcal D$ satisfies $\Delta'L=L^J\Delta$. By {prf:ref}`thm-categorical-localisation-universal-property` there is a functor $P'\colon\mathcal D^J\to\mathcal D$ with an isomorphism $\beta\colon P'L^J\to LP$, and by {prf:ref}`prop-adjoint-functors-between-localisations` it is right adjoint to $\Delta'$. So $\mathcal D$ has products indexed by $J$, and the values of $P'$ are products. The formula for the counit in {prf:ref}`prop-adjoint-functors-between-localisations` says that, up to the isomorphism $\beta$, the projections of the product $P'L^J((X_j)_j)$ are the images of the projections $\prod_jX_j\to X_j$ under $L$. So $L$ preserves the product. The dual statement follows from {prf:ref}`prop-localisations-and-equivalences`(3).
:::

:::{prf:corollary} Localisation of additive categories
:label: cor-localisation-of-additive-categories

Let $\mathcal C$ be an additive category, and let $W$ be a class of arrows of $\mathcal C$ that contains all identities, such that $s\oplus s'\in W$ for all $s,s'\in W$. If $L\colon\mathcal C\to\mathcal D$ is a localisation at $W$, then $\mathcal D$ is an additive category, and $L$ is an additive functor.
:::

:::{prf:proof}
By {prf:ref}`thm-finite-products-in-localisations` the category $\mathcal D$ has finite products and finite coproducts, and $L$ preserves them. In particular $L0$ is a zero object. Every object of $\mathcal D$ is isomorphic to an object $LX$. So the canonical morphisms $A\sqcup B\to A\times B$ in $\mathcal D$ are isomorphisms, since they are isomorphic to images of such morphisms of $\mathcal C$. Hence $\mathcal D$ is semiadditive. The endomorphism of $A\oplus A$ with the matrix $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ is an isomorphism, because for $A=LX$ it is the image of the corresponding isomorphism in $\mathcal C$. By {prf:ref}`thm-addition-from-biproducts`(2) the category $\mathcal D$ is additive. As $L$ preserves finite products, it is additive.
:::

## Functors that induce equivalences

:::{prf:definition} Localisers and localised functors
:label: def-localiser

A *localiser* is a pair $(\mathcal C,W)$ of a category $\mathcal C$ and a class $W$ of arrows of $\mathcal C$. A *morphism of localisers* $\Phi\colon(\mathcal C_1,W_1)\to(\mathcal C_2,W_2)$ is a functor $\Phi\colon\mathcal C_1\to\mathcal C_2$ with $\Phi(W_1)\subseteq W_2$. Let $L_j\colon\mathcal C_j\to\mathcal D_j$ be a localisation at $W_j$ for $j=1,2$. A *localised functor* of $\Phi$ is a functor $\overline\Phi\colon\mathcal D_1\to\mathcal D_2$ with a natural isomorphism $\overline\Phi L_1\cong L_2\Phi$. It exists and is unique up to isomorphism, since $L_2\Phi$ inverts $W_1$. The morphism $\Phi$ is a *localised equivalence* if $\overline\Phi$ is an equivalence of categories. By {prf:ref}`prop-equivalence-of-categorical-localisations` this does not depend on the choice of the localisations.
:::

:::{prf:proposition} Localised equivalences
:label: prop-localised-equivalences

Let $\Phi\colon(\mathcal C_1,W_1)\to(\mathcal C_2,W_2)$ be a morphism of localisers.

1. If two of the morphisms of localisers $\Phi$, $\Psi$, and $\Psi\Phi$ are localised equivalences, then so is the third.
1. Let $L_2$ be a localisation at $W_2$. The morphism $\Phi$ is a localised equivalence if and only if $L_2\Phi$ is a localisation at $W_1$.
1. If $\Phi$ is an equivalence of categories and every element of $W_2$ is isomorphic to an element of $\Phi(W_1)$, then $\Phi$ is a localised equivalence.
1. Let $\Psi\colon(\mathcal C_2,W_2)\to(\mathcal C_1,W_1)$ be a morphism of localisers. Suppose that $\Psi\Phi$ is connected with $1_{\mathcal C_1}$ by a finite sequence of natural transformations, in either direction, whose components belong to $W_1$, and that $\Phi\Psi$ is connected with $1_{\mathcal C_2}$ in the same way by natural transformations with components in $W_2$. Then $\Phi$ and $\Psi$ are localised equivalences.

:::

:::{prf:proof}
(1) The composite $\overline\Psi\,\overline\Phi$ is a localised functor of $\Psi\Phi$. So the assertion follows from the corresponding property of equivalences of categories.

(2) If $\overline\Phi$ is an equivalence, then $L_2\Phi\cong\overline\Phi L_1$ is a localisation at $W_1$ by {prf:ref}`prop-localisations-and-equivalences`(1). Conversely, if $L_2\Phi\cong\overline\Phi L_1$ is a localisation at $W_1$, then $\overline\Phi$ is an equivalence by {prf:ref}`prop-equivalence-of-categorical-localisations`.

(3) Let $L_2$ be a localisation at $W_2$. We verify the criterion of {prf:ref}`lem-criterion-for-localisations` for $L_2\Phi$, which inverts $W_1$. The functor $\Phi^*$ is an equivalence $\mathcal E^{\mathcal C_2}\to\mathcal E^{\mathcal C_1}$, and a functor $F$ on $\mathcal C_2$ inverts $W_2$ if and only if $F\Phi$ inverts $W_1$. So $(L_2\Phi)^*=\Phi^*L_2^*$ is an equivalence onto $(\mathcal E^{\mathcal C_1})_{W_1}$. Now (2) applies.

(4) The functor $L_1$ maps the given natural transformations between endofunctors of $\mathcal C_1$ to isomorphisms. So $\overline\Psi\,\overline\Phi L_1\cong L_1\Psi\Phi\cong L_1$, and hence $\overline\Psi\,\overline\Phi\cong1$ by {prf:ref}`thm-categorical-localisation-universal-property`. In the same way $\overline\Phi\,\overline\Psi\cong1$.
:::

:::{prf:theorem} Localisations and quotient categories
:label: thm-localisation-and-quotient-categories

Let $\sim$ be a congruence on a category $\mathcal C$ with the quotient functor $Q\colon\mathcal C\to\mathcal C/{\sim}$, let $W$ be a class of arrows of $\mathcal C$, and let $L$ be a localisation at $W$.

1. If $f\sim g$ implies $L(f)=L(g)$, then $Q\colon(\mathcal C,W)\to(\mathcal C/{\sim},Q(W))$ is a localised equivalence.
1. Suppose that $Q$ inverts $W$. The functor $Q$ is a localisation at $W$ if and only if $f\sim g$ implies $L(f)=L(g)$.
1. Let $f_0,f_1\colon X\to Y$ be arrows. Suppose that there are arrows $i_0,i_1\colon X\to I$, $\pi\colon I\to X$, and $h\colon I\to Y$ with

   $$
   \pi i_0=\pi i_1=1_X,\qquad\pi\in W,\qquad hi_0=f_0,\qquad hi_1=f_1,
   $$

   or that there are arrows $p_0,p_1\colon P\to Y$, $\sigma\colon Y\to P$, and $h\colon X\to P$ with

   $$
   p_0\sigma=p_1\sigma=1_Y,\qquad\sigma\in W,\qquad p_0h=f_0,\qquad p_1h=f_1 .
   $$

   Then $L(f_0)=L(f_1)$.
1. Let $F\colon\mathcal C\to\mathcal D$ be a full and essentially surjective functor that inverts $W$. Suppose that any two parallel arrows $f_0,f_1$ with $F(f_0)=F(f_1)$ satisfy the first or the second condition in (3). Then $F$ is a localisation at $W$.

:::

:::{prf:proof}
(1) Let $L'$ be a localisation of $\mathcal C/{\sim}$ at $Q(W)$. We verify the criterion of {prf:ref}`lem-criterion-for-localisations` for $L'Q$. By {prf:ref}`thm-quotient-universal` the functor $Q^*$ is fully faithful, and its values are, up to equality, the functors $F$ with $F(f)=F(g)$ for all $f\sim g$. If $F$ inverts $W$, then $F\cong HL$ for a functor $H$, and $f\sim g$ implies $L(f)=L(g)$ and $F(f)=F(g)$. So $F=\overline FQ$, and $\overline F$ inverts $Q(W)$. Hence $\overline F\cong H'L'$ and $F\cong H'L'Q$. So $(L'Q)^*=Q^*L'^*$ is an equivalence onto $(\mathcal E^{\mathcal C})_W$, and $L'Q$ is a localisation at $W$. By {prf:ref}`prop-localised-equivalences`(2) the morphism $Q$ is a localised equivalence.

(2) If $Q$ is a localisation at $W$, then $L\cong EQ$ for an equivalence $E$, and $f\sim g$ implies $L(f)=L(g)$. For the converse, the elements of $Q(W)$ are isomorphisms. So the identity of $\mathcal C/{\sim}$ is a localisation at $Q(W)$, and the proof of (1) with $L'=1$ shows that $Q$ is a localisation at $W$.

(3) In the first case $L(\pi)$ is an isomorphism, and $L(i_0)=L(\pi)^{-1}=L(i_1)$. Hence $L(f_0)=L(h)L(i_0)=L(h)L(i_1)=L(f_1)$. The second case is dual.

(4) Let $f\sim g$ mean that $f$ and $g$ are parallel arrows with $F(f)=F(g)$. This is a congruence, and $F=\overline FQ$ for a functor $\overline F\colon\mathcal C/{\sim}\to\mathcal D$ that is full, faithful, and essentially surjective. So $\overline F$ is an equivalence by {prf:ref}`thm-equivalence-criterion`, and $Q$ inverts $W$. By (2) and (3) the functor $Q$ is a localisation at $W$. So $F$ is one by {prf:ref}`prop-localisations-and-equivalences`(1).
:::

:::{prf:example} Localisations in steps and infinite products
:label: ex-operations-on-localisations

1. Let $\mathcal A$ be an abelian category. By {prf:ref}`thm-localisation-at-homotopy-equivalences` the homotopy category $\mathrm K(\mathcal A)$ is the localisation of the category $\mathrm C(\mathcal A)$ of complexes at the homotopy equivalences. The proof uses the cylinder of a complex, as in {prf:ref}`thm-localisation-and-quotient-categories`(3). Every homotopy equivalence is a quasi-isomorphism. So {prf:ref}`thm-localisation-in-steps` says that the derived category $\mathrm D(\mathcal A)$ is also the localisation of $\mathrm K(\mathcal A)$ at the quasi-isomorphisms. This is {prf:ref}`thm-derived-category-and-homotopy-category`(1).
1. Let $S$ be a multiplicatively closed subset of a commutative ring $R$. The functor $M\mapsto S^{-1}M$ from $R$-modules to $S^{-1}R$-modules is left adjoint to the restriction of scalars, which is fully faithful. By {prf:ref}`thm-localisation-by-adjoint-functors` it is the localisation of the category of $R$-modules at the homomorphisms $M\to M'$ that induce an isomorphism $S^{-1}M\to S^{-1}M'$.
1. The identities are needed in {prf:ref}`thm-localisation-of-products`. If $W_1$ is empty, then $W_1\times W_2$ is empty, and the localisation at $W_1\times W_2$ does not invert the arrow $(1_X,s)$ for an object $X$ of $\mathcal C_1$ and an element $s$ of $W_2$ that is not an isomorphism.
1. {prf:ref}`thm-localisation-of-products` does not hold for infinite products. For $n\ge1$ let $\mathcal C_n$ be the category with the objects $0,1,\dots,n$ whose arrows that are not identities are $s_k\colon k-1\to k$ for odd $k$ and $s_k\colon k\to k-1$ for even $k$, with $1\le k\le n$. Let $W_n$ be the class of all arrows of $\mathcal C_n$. The localisation $\mathcal D_n$ of $\mathcal C_n$ at $W_n$ has exactly one arrow between any two objects. So $\prod_n\mathcal D_n$ has an arrow from $(0)_n$ to $(n)_n$. But in the localisation of $\prod_n\mathcal C_n$ at $\prod_nW_n$ there is no such arrow. For an arrow that is represented by a path with $m$ steps changes each coordinate by at most $m$.

:::

% history

Gabriel and Zisman constructed the localisation of a category at an arbitrary class of arrows in 1967 (Sections 2.1 and 2.2 of {cite}`Riehl2022Homotopical`). Govzmann, Pištalo, and Poncin compare different forms of its universal property (Definition 2 and Proposition 4 of {cite}`GovzmannPistaloPoncin2022`). Krause attributes to Gabriel and Zisman the characterisation of the localisations that have a right adjoint (Section 2.3 of {cite}`Krause2010`). Kahn and Sujatha show that localisations are compatible with finite coproducts, and refer to work of Maltsiniotis (Section 6 of {cite}`KahnSujatha2007`). They use this and general criteria for equivalences of localised categories in algebraic and birational geometry. In another paper they compare quotients by a congruence with localisations, and refer to earlier work with a similar remark (Section 1.2 of {cite}`KahnSujatha2015`). Yekutieli treats the localisation of a product of two categories as a preparation for derived functors of two variables (Section 8.2 of {cite}`Yekutieli2020`). Maltsiniotis uses pairs of a category and a class of arrows, with the name of localisers, in a version of Quillen's theorem on adjoint derived functors {cite:p}`Maltsiniotis2007`. Rădulescu-Banu studies functors between such pairs and gives conditions under which they induce an equivalence of the localised categories (Sections 5.4 and 5.5 of {cite}`RadulescuBanu2009`).

% formalisation-note

In Mathlib, Joël Riou formalises these results in the directory `Mathlib/CategoryTheory/Localization`, in the files `Composition.lean`, `Equivalence.lean`, `Opposite.lean`, `Prod.lean`, `Pi.lean`, `Bifunctor.lean`, `Adjunction.lean`, `FiniteProducts.lean`, `LocalizerMorphism.lean`, `Quotient.lean`, `OfQuotient.lean`, and `CalculusOfFractions/OfAdjunction.lean`. Mathlib proves that a left adjoint is a localisation if the right adjoint is fully faithful, but not the converse in {prf:ref}`thm-localisation-by-adjoint-functors`. The additive structure in {prf:ref}`cor-localisation-of-additive-categories` is constructed in Mathlib for classes with a calculus of left fractions. The links do not cover {prf:ref}`lem-criterion-for-localisations` and the examples.
