(sec-fibred-categories)=
# Fibred categories

A fibred category over a category $\mathcal S$ describes a family of categories that are indexed by the objects of $\mathcal S$ and can be pulled back along the morphisms of $\mathcal S$. For example, the modules over all commutative rings form one category, whose fibre over a ring $R$ is the category of $R$-modules.

The pullback of an object along a morphism is determined only up to isomorphism, like a fibre product or a restriction of scalars. A fibred category does not contain a choice of pullbacks. It describes them by a universal property, that of Cartesian morphisms. This makes fibred categories suitable for the study of descent, where families of objects are compared after different pullbacks.

This page contains the following statements.

* {prf:ref}`def-fibre-of-a-functor` introduces the fibres of a functor and {prf:ref}`def-cartesian-morphism` Cartesian and strongly Cartesian morphisms.
* {prf:ref}`prop-strongly-cartesian-morphisms` contains the basic properties of these morphisms.
* {prf:ref}`def-fibred-category` introduces fibred categories, and {prf:ref}`thm-fibred-category-characterisation` characterises them by strongly Cartesian morphisms.
* {prf:ref}`prop-fibred-pullback-functors` describes the pullback functors.
* {prf:ref}`prop-fibred-composition-base-change` treats composition and base change.
* {prf:ref}`def-categories-over-a-category` and {prf:ref}`prop-categories-over-a-category` describe the $2$-category of categories over $\mathcal S$.
* {prf:ref}`thm-fibrewise-equivalences` characterises equivalences of fibred categories on the fibres.
* {prf:ref}`ex-fibred-categories` contains arrow categories, presheaves, and modules.

In what follows, $p\colon\mathcal X\to\mathcal S$ is a functor. An object $a$ of $\mathcal X$ *lies over* the object $p(a)$, and a morphism $\varphi$ of $\mathcal X$ *lies over* the morphism $p(\varphi)$. We also say that $\mathcal X$ is a *category over* $\mathcal S$.

## Cartesian morphisms

:::{prf:definition} Fibre of a functor
:label: def-fibre-of-a-functor

The *fibre* $\mathcal X_S$ of $p$ over an object $S$ of $\mathcal S$ is the subcategory of $\mathcal X$ whose objects are the objects over $S$ and whose morphisms are the morphisms over $1_S$.
:::

A functor $F\colon\mathcal C\to\mathcal X$ takes its values in the fibre $\mathcal X_S$ if and only if $pF$ is the constant functor with value $S$.

:::{prf:definition} Cartesian and strongly Cartesian morphisms
:label: def-cartesian-morphism

Let $\varphi\colon a\to b$ be a morphism of $\mathcal X$ over $f\colon R\to S$.

1. The morphism $\varphi$ is *Cartesian* if for every morphism $\varphi'\colon a'\to b$ over $f$ there is a unique morphism $\chi\colon a'\to a$ over $1_R$ with $\varphi\chi=\varphi'$.
1. The morphism $\varphi$ is *strongly Cartesian* if for every morphism $g\colon R'\to R$ of $\mathcal S$ and every morphism $\varphi'\colon a'\to b$ over $fg$ there is a unique morphism $\chi\colon a'\to a$ over $g$ with $\varphi\chi=\varphi'$.

The morphism $\varphi$ is *co-Cartesian* or *strongly co-Cartesian* if it is Cartesian or strongly Cartesian as a morphism of $\mathcal X^{\mathrm{op}}$ with the functor $p^{\mathrm{op}}\colon\mathcal X^{\mathrm{op}}\to\mathcal S^{\mathrm{op}}$.
:::

:::{prf:proposition} Rules for Cartesian morphisms
:label: prop-strongly-cartesian-morphisms

1. Every strongly Cartesian morphism is Cartesian. Let $\varphi\colon a\to b$ and $\varphi'\colon a'\to b$ be Cartesian morphisms over the same morphism $R\to S$. The unique morphism $\chi\colon a'\to a$ over $1_R$ with $\varphi\chi=\varphi'$ is an isomorphism. Conversely, if $\varphi$ is Cartesian and $\chi\colon a'\to a$ is an isomorphism over $1_R$, then $\varphi\chi$ is Cartesian.
1. Composites of strongly Cartesian morphisms are strongly Cartesian.
1. Let $\varphi\colon a\to b$ and $\psi\colon b\to c$ be morphisms such that $\psi$ and $\psi\varphi$ are strongly Cartesian. Then $\varphi$ is strongly Cartesian.
1. Every isomorphism of $\mathcal X$ is strongly Cartesian. A strongly Cartesian morphism over an isomorphism of $\mathcal S$ is an isomorphism.

:::

:::{prf:proof}
(1) The case $g=1_R$ of the second condition is the first one. If $\varphi$ and $\varphi'$ are Cartesian, then there is also a unique $\chi'$ over $1_R$ with $\varphi'\chi'=\varphi$. Then $\varphi\chi\chi'=\varphi$ and $\varphi'\chi'\chi=\varphi'$, so that $\chi\chi'=1$ and $\chi'\chi=1$ by uniqueness. The last statement is clear.

(2) and (3) Let $\varphi\colon a\to b$ lie over $f\colon R\to S$, and let $\psi\colon b\to c$ be strongly Cartesian over $h$. For every morphism $g\colon R'\to R$ and every object $a'$ over $R'$, the rule $\theta\mapsto\psi\theta$ is a bijection from the morphisms $a'\to b$ over $fg$ to the morphisms $a'\to c$ over $hfg$. So $\chi\mapsto\varphi\chi$ is a bijection from the morphisms $a'\to a$ over $g$ to the morphisms $a'\to b$ over $fg$ if and only if $\chi\mapsto\psi\varphi\chi$ is a bijection to the morphisms $a'\to c$ over $hfg$.

(4) If $\varphi$ is an isomorphism over $f$, then $f$ is an isomorphism, and $\chi=\varphi^{-1}\varphi'$ lies over $f^{-1}fg=g$. Let $\varphi\colon a\to b$ be strongly Cartesian over an isomorphism $f$. There is a unique $\chi\colon b\to a$ over $f^{-1}$ with $\varphi\chi=1_b$. The morphisms $\chi\varphi$ and $1_a$ lie over the identity and have the same composite with $\varphi$, so they are equal.
:::

## Fibred categories

:::{prf:definition} Fibred category
:label: def-fibred-category

The category $\mathcal X$ is *prefibred* over $\mathcal S$ if for every object $b$ of $\mathcal X$ and every morphism $f\colon R\to p(b)$ of $\mathcal S$ there is a Cartesian morphism $a\to b$ over $f$. It is *fibred* over $\mathcal S$, and $p$ is a *fibration of categories*, if moreover all composites of Cartesian morphisms are Cartesian. It is *co-fibred* over $\mathcal S$ if $\mathcal X^{\mathrm{op}}$ is fibred over $\mathcal S^{\mathrm{op}}$.

Let $\mathcal X$ be fibred over $\mathcal S$. A *choice of pullbacks*, or *cleavage*, is a choice of a Cartesian morphism $\kappa_{f,b}\colon f^*b\to b$ over $f$ for every object $b$ of $\mathcal X$ and every morphism $f\colon R\to p(b)$.
:::

:::{prf:theorem} Fibred categories and strongly Cartesian morphisms
:label: thm-fibred-category-characterisation

The category $\mathcal X$ is fibred over $\mathcal S$ if and only if for every object $b$ of $\mathcal X$ and every morphism $f\colon R\to p(b)$ there is a strongly Cartesian morphism $a\to b$ over $f$. In this case a morphism of $\mathcal X$ is Cartesian if and only if it is strongly Cartesian.
:::

:::{prf:proof}
Suppose that the strongly Cartesian morphisms exist. Let $\varphi\colon a\to b$ be Cartesian over $f$ and let $\varphi'\colon a'\to b$ be strongly Cartesian over $f$. By {prf:ref}`prop-strongly-cartesian-morphisms`(1) we have $\varphi=\varphi'\chi$ with an isomorphism $\chi$. So $\varphi$ is strongly Cartesian by parts (2) and (4) of the proposition. Composites of Cartesian morphisms are therefore Cartesian, and $\mathcal X$ is fibred.

Now let $\mathcal X$ be fibred and let $\varphi\colon a\to b$ be Cartesian over $f\colon R\to S$. Let $g\colon R'\to R$ be a morphism and let $\varphi'\colon a'\to b$ lie over $fg$. There is a Cartesian morphism $\psi\colon c\to a$ over $g$, and $\varphi\psi$ is Cartesian over $fg$. So there is a unique $\chi_0\colon a'\to c$ over $1_{R'}$ with $\varphi\psi\chi_0=\varphi'$, and $\chi=\psi\chi_0$ lies over $g$ and satisfies $\varphi\chi=\varphi'$. Let $\chi'$ be another morphism over $g$ with $\varphi\chi'=\varphi'$. Since $\psi$ is Cartesian, $\chi'=\psi\chi_1$ with $\chi_1$ over $1_{R'}$. Then $\varphi\psi\chi_1=\varphi'$ and hence $\chi_1=\chi_0$.
:::

:::{prf:proposition} Pullback functors
:label: prop-fibred-pullback-functors

Let $\mathcal X$ be fibred over $\mathcal S$ with a choice of pullbacks.

1. For every $f\colon R\to S$ there is a unique functor $f^*\colon\mathcal X_S\to\mathcal X_R$ with the given values on objects for which the morphisms $\kappa_{f,b}$ are natural in $b$, that is, $\kappa_{f,b'}\,f^*(\beta)=\beta\,\kappa_{f,b}$ for $\beta\colon b\to b'$ in $\mathcal X_S$.
1. For $f\colon R\to S$ and $g\colon S\to T$ there is a unique natural transformation $\mu_{f,g}\colon f^*g^*\Rightarrow(gf)^*$ of functors $\mathcal X_T\to\mathcal X_R$ with $\kappa_{gf,b}\,\mu_{f,g}=\kappa_{g,b}\,\kappa_{f,g^*b}$ for all $b$. It is an isomorphism.
1. The morphisms $\kappa_{1_S,b}\colon1_S^*b\to b$ form an isomorphism $1_S^*\cong1$ of functors.
1. Every morphism $\varphi\colon a\to b$ over $f\colon R\to S$ is the composite $\kappa_{f,b}\,\tau$ for a unique morphism $\tau\colon a\to f^*b$ of the fibre $\mathcal X_R$. The morphism $\varphi$ is Cartesian if and only if $\tau$ is an isomorphism.

:::

:::{prf:proof}
(1) The morphism $\beta\,\kappa_{f,b}$ lies over $f$, so there is a unique morphism $f^*(\beta)$ over $1_R$ with the required property. By uniqueness $f^*$ is a functor.

(2) The morphisms $\kappa_{gf,b}$ and $\kappa_{g,b}\,\kappa_{f,g^*b}$ are both Cartesian over $gf$. By {prf:ref}`prop-strongly-cartesian-morphisms`(1) there is a unique $\mu$ over the identity with this equation, and it is an isomorphism. For $\beta\colon b\to b'$ the morphisms $\mu\,f^*g^*(\beta)$ and $(gf)^*(\beta)\,\mu$ have the same composite with $\kappa_{gf,b'}$, namely $\beta\,\kappa_{g,b}\,\kappa_{f,g^*b}$. So they are equal.

(3) The morphism $\kappa_{1_S,b}$ is strongly Cartesian over an identity by {prf:ref}`thm-fibred-category-characterisation`, and hence an isomorphism by {prf:ref}`prop-strongly-cartesian-morphisms`(4). It is natural by (1).

(4) The first statement is the definition of a Cartesian morphism, and the second one is {prf:ref}`prop-strongly-cartesian-morphisms`(1).
:::

:::{prf:proposition} Composition and base change
:label: prop-fibred-composition-base-change

1. If $\mathcal X$ is fibred over $\mathcal Y$ and $\mathcal Y$ is fibred over $\mathcal S$, then $\mathcal X$ is fibred over $\mathcal S$ with the composite functor.
1. Let $\mathcal X$ be fibred over $\mathcal S$ and let $u\colon\mathcal T\to\mathcal S$ be a functor. Let $\mathcal T\times_{\mathcal S}\mathcal X$ be the subcategory of $\mathcal T\times\mathcal X$ of the pairs of objects and of morphisms with the same image in $\mathcal S$. It is fibred over $\mathcal T$ with the projection.

:::

:::{prf:proof}
We use {prf:ref}`thm-fibred-category-characterisation`.

(1) Let $b$ be an object of $\mathcal X$ with images $y$ in $\mathcal Y$ and $S$ in $\mathcal S$, and let $f\colon R\to S$. Choose a strongly Cartesian morphism $\psi\colon x\to y$ over $f$, and then a strongly Cartesian morphism $\varphi\colon a\to b$ over $\psi$. For $\varphi'\colon a'\to b$ over $fg$ the image of $\varphi'$ in $\mathcal Y$ is $\psi\theta$ for a unique $\theta$ over $g$, and then $\varphi'=\varphi\chi$ for a unique $\chi$ over $\theta$. So $\varphi$ is strongly Cartesian over $f$.

(2) Let $(T,b)$ be an object of $\mathcal T\times_{\mathcal S}\mathcal X$ and let $h\colon T'\to T$. If $\varphi\colon a\to b$ is strongly Cartesian over $u(h)$, then $(h,\varphi)\colon(T',a)\to(T,b)$ is strongly Cartesian over $h$. Indeed, for $k\colon T''\to T'$ and a morphism $(hk,\varphi')$ from $(T'',a')$ to $(T,b)$ there is a unique $\chi$ over $u(k)$ with $\varphi\chi=\varphi'$, and $(k,\chi)$ is the required morphism.
:::

## The 2-category of categories over a base

:::{prf:definition} Functors over a category
:label: def-categories-over-a-category

Let $p\colon\mathcal X\to\mathcal S$ and $q\colon\mathcal Y\to\mathcal S$ be functors. A *functor over* $\mathcal S$ from $\mathcal X$ to $\mathcal Y$ is a functor $F\colon\mathcal X\to\mathcal Y$ with $qF=p$. A *natural transformation over* $\mathcal S$ between such functors $F$ and $G$ is a natural transformation $\alpha\colon F\Rightarrow G$ such that $\alpha_a$ lies over $1_{p(a)}$ for every object $a$ of $\mathcal X$. If $\mathcal X$ and $\mathcal Y$ are fibred over $\mathcal S$, then a *morphism of fibred categories*, or
*Cartesian functor*, is a functor over $\mathcal S$ that sends Cartesian morphisms to Cartesian morphisms.
:::

:::{prf:proposition} The 2-category of categories over a base
:label: prop-categories-over-a-category

Let $\mathcal S$ be a small category.

1. The small categories over $\mathcal S$, the functors over $\mathcal S$, and the natural transformations over $\mathcal S$ form a $2$-category with the compositions of $\mathbf{Cat}$. The fibred categories and the morphisms of fibred categories form a $2$-category with the same $2$-morphisms.
1. If a natural transformation over $\mathcal S$ is an isomorphism of functors, then its inverse is a natural transformation over $\mathcal S$.
1. Let $F\colon\mathcal X\to\mathcal Y$ be a functor over $\mathcal S$ and let $\varphi$ be a morphism of $\mathcal X$. Then $F\varphi$ lies over the same morphism of $\mathcal S$ as $\varphi$. If $F$ is fully faithful and $F\varphi$ is Cartesian or strongly Cartesian, then so is $\varphi$.

:::

:::{prf:proof}
(1) Composites of functors over $\mathcal S$ are functors over $\mathcal S$. The components of $\alpha'\alpha$ are composites of morphisms over identities. The components of $\beta*\alpha$ are the morphisms $\beta_{F'a}\,G(\alpha_a)$, and $G$ preserves morphisms over identities. So the statement follows from {prf:ref}`prop-2-category-whiskering`(2). Composites of functors that preserve Cartesian morphisms preserve them.

(2) The inverse of a morphism over an identity lies over the same identity.

(3) The first statement is $qF=p$. If $F$ is fully faithful, then $F$ gives a bijection from the morphisms $a'\to a$ over $g$ to the morphisms $Fa'\to Fa$ over $g$, for all objects $a$ and $a'$ and every $g$. So the condition for $F\varphi$ and the objects $Fa'$ is the condition for $\varphi$.
:::

:::{prf:theorem} Fibrewise equivalences
:label: thm-fibrewise-equivalences

Let $\mathcal X$ and $\mathcal Y$ be fibred over $\mathcal S$ and let $F\colon\mathcal X\to\mathcal Y$ be a morphism of fibred categories. The following conditions are equivalent.

1. There are a functor $G\colon\mathcal Y\to\mathcal X$ over $\mathcal S$ and natural isomorphisms $GF\cong1_{\mathcal X}$ and $FG\cong1_{\mathcal Y}$ over $\mathcal S$.
1. The functor $F$ is an equivalence of categories.
1. For every object $S$ of $\mathcal S$ the functor $F_S\colon\mathcal X_S\to\mathcal Y_S$ that $F$ induces is an equivalence of categories.

:::

:::{prf:proof}
Clearly (1) implies (2). Suppose (2). By {prf:ref}`thm-equivalence-criterion` the functor $F$ is fully faithful, and since $qF=p$, so is $F_S$. Let $c$ be an object of $\mathcal Y_S$. There are an object $a'$ of $\mathcal X$ and an isomorphism $\theta\colon c\to Fa'$, over an isomorphism $h\colon S\to p(a')$. Choose a Cartesian morphism $\varphi\colon a\to a'$ over $h$. It is an isomorphism by {prf:ref}`prop-strongly-cartesian-morphisms`(4), and $(F\varphi)^{-1}\theta\colon c\to Fa$ is an isomorphism of $\mathcal Y_S$. So $F_S$ is an equivalence.

Suppose (3). We first show that $F$ is fully faithful. Let $a$ and $b$ be objects of $\mathcal X$ and let $f\colon p(a)\to p(b)$ be a morphism. By {prf:ref}`prop-fibred-pullback-functors`(4) the morphisms $a\to b$ over $f$ correspond to the morphisms $a\to f^*b$ of the fibre over $p(a)$, by composition with $\kappa_{f,b}$. Since $F\kappa_{f,b}$ is Cartesian, the morphisms $Fa\to Fb$ over $f$ correspond in the same way to the morphisms $Fa\to F(f^*b)$ of the fibre. So the claim follows from the assumption for the fibre over $p(a)$.

For every object $c$ of $\mathcal Y$ over $S$ choose an object $Gc$ of $\mathcal X_S$ and an isomorphism $\varepsilon_c\colon FGc\to c$ of $\mathcal Y_S$. For $\psi\colon c\to c'$ let $G\psi$ be the unique morphism with $F(G\psi)=\varepsilon_{c'}^{-1}\,\psi\,\varepsilon_c$. This defines a functor $G$ for which $\varepsilon$ is natural. We have $p(G\psi)=qF(G\psi)=q(\psi)$, because $\varepsilon_c$ and $\varepsilon_{c'}$ lie over identities. So $G$ is a functor over $\mathcal S$. Let $\eta_a\colon a\to GFa$ be the unique morphism with $F\eta_a=\varepsilon_{Fa}^{-1}$. It
is an isomorphism over the identity, and it is natural in $a$, since $F$ is faithful and $\varepsilon$ is natural.
:::

:::{prf:example} Arrow categories, presheaves, and modules
:label: ex-fibred-categories

1. Let $\mathcal C$ be a category. The functor from the arrow category of $\mathcal C$ to $\mathcal C$ that sends a morphism to its target has the slice category $\mathcal C/c$ as fibre over $c$. The strongly Cartesian morphisms are the pullback squares. So the arrow category is fibred over $\mathcal C$ if and only if $\mathcal C$ has pullbacks. It is always co-fibred over $\mathcal C$, since composition with a morphism of $\mathcal C$ gives strongly co-Cartesian morphisms.
1. Let $P$ be a presheaf on a small category $\mathcal C$. The category of elements $\int P$ is fibred over $\mathcal C$, and all its morphisms are strongly Cartesian. For an element $a'$ of $P(c')$ and $f\colon c\to c'$, the only morphism with target $(c',a')$ over $f$ has the source $(c,Pf(a'))$. The fibre over $c$ is the set $P(c)$, regarded as a category in which all morphisms are identities.
1. Let $\mathcal X$ be the category of the pairs $(R,M)$ of a commutative ring $R$ and an $R$-module $M$. A morphism $(R,M)\to(S,N)$ is a pair of a ring homomorphism $f\colon R\to S$ and an additive map $u\colon M\to N$ with $u(rm)=f(r)u(m)$. The functor $(R,M)\mapsto R$ to commutative rings is fibred. The Cartesian morphisms are those for which $u$ is bijective, and the pullback functor $f^*$ is the restriction of scalars. The functor is also co-fibred, with the morphisms $M\to S\otimes_RM$, $m\mapsto1\otimes m$, as strongly co-Cartesian morphisms.

:::

% history

Grothendieck introduced fibred categories in a Bourbaki talk of December 1959 on descent, as a family of categories with chosen pullback functors and isomorphisms between their composites (Définition 1.1 of {cite}`Grothendieck1960Descent`). The seminar SGA 1 replaced this by the definition with Cartesian morphisms. It uses the name of cleaved category for the older notion, and gives as the reason that a definition without choices avoids clumsiness and leads to more intrinsic statements (Exposé VI, Section 12, last
remark of {cite}`SGA1`). Giraud's memoir of 1964 continues the study of fibred categories and of descent (Introduction of {cite}`Giraud1964Descente`).

The definition in SGA 1 requires Cartesian lifts and that Cartesian morphisms are closed under composition. The Stacks Project and Vistoli's notes require strongly Cartesian lifts instead, and Vistoli points out that this notion of Cartesian morphism is more restrictive than the one in SGA 1 (Tag 02XM of {cite}`StacksProject`) (Definitions 3.1 and 3.5 and Remark 3.2 of {cite}`Vistoli2005`). {prf:ref}`thm-fibred-category-characterisation` shows that the two definitions of a fibred category agree. It is already stated in SGA 1 (Exposé VI, Proposition 6.11 of {cite}`SGA1`). The book of Johnson and Yau contains a proof that fibred categories are closed under base change, and an exercise on their composites (Proposition 9.1.10 and Theorem 9.1.20 of {cite}`JohnsonYau2020`).

% formalisation-note

In Mathlib, fibred categories are developed by Paul Lezeau and Calle Sönne in the directory `Mathlib/CategoryTheory/FiberedCategory`. The file `Cartesian.lean` treats Cartesian and strongly Cartesian morphisms, `Fibered.lean` the definition of SGA 1 and its characterisation, `Fiber.lean` and `HasFibers.lean` the fibres, and `BasedCategory.lean` the $2$-category of categories over a base. The notions for co-Cartesian morphisms are in `Cocartesian.lean`. The links do not cover
{prf:ref}`prop-fibred-composition-base-change`, {prf:ref}`thm-fibrewise-equivalences`, and {prf:ref}`ex-fibred-categories`.
