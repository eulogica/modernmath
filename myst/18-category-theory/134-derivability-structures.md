(sec-derivability-structures)=
# Derivability structures

A derivability structure describes when derived functors can be computed with resolutions. It is a functor between categories with distinguished classes of arrows such that every object of the target has a resolution by an object of the source, and such that the square of the localisations is exact. For example, the inclusion of the complexes of injective objects in the bounded below complexes is a derivability structure if the abelian category has enough injectives. Another example is the inclusion of the cofibrant objects of a model category.

This page contains the following statements.

* {prf:ref}`def-resolutions-for-localisers` introduces resolutions, and {prf:ref}`def-derivability-structure` introduces derivability structures.
* {prf:ref}`thm-derived-functors-from-derivability-structures` is the existence theorem for derived functors.
* {prf:ref}`thm-construction-of-derivability-structures` is a criterion for derivability structures, and {prf:ref}`cor-functorial-resolutions-and-derivability` is the case of functorial resolutions.
* {prf:ref}`thm-local-objects-and-derivability-structures` is about resolutions by local objects.
* {prf:ref}`prop-operations-on-derivability-structures` is about composites, products, and equivalences.
* {prf:ref}`thm-derivability-structures-for-model-categories` and {prf:ref}`cor-derived-adjunction-for-model-categories` are about model categories.
* {prf:ref}`ex-derivability-structures` contains examples.

We use localisers and localised functors as in {prf:ref}`def-localiser`, exact squares as on [](#sec-exact-squares), and derived functors as on [](#sec-derived-functors-as-kan-extensions). Throughout, $\Phi\colon(\mathcal C_1,W_1)\to(\mathcal C_2,W_2)$ is a morphism of localisers, $L_j\colon\mathcal C_j\to\mathcal D_j$ is a localisation at $W_j$ for $j=1,2$, and $\overline\Phi\colon\mathcal D_1\to\mathcal D_2$ is a localised functor of $\Phi$ with the natural isomorphism $w\colon L_2\Phi\to\overline\Phi L_1$. We enlarge the universe so that all categories are small ({prf:ref}`rem-foundations`).

## Resolutions

:::{prf:definition} Resolutions
:label: def-resolutions-for-localisers

A *right resolution* of an object $X$ of $\mathcal C_2$ is a pair $(A,r)$ of an object $A$ of $\mathcal C_1$ and an arrow $r\colon X\to\Phi A$ in $W_2$. The right resolutions of $X$ are the objects of a category, in which an arrow $(A,r)\to(A',r')$ is an arrow $f\colon A\to A'$ of $\mathcal C_1$ with $\Phi(f)r=r'$. A *right resolution* of an arrow $f\colon X\to Y$ of $\mathcal C_2$ consists of right resolutions $(A,r)$ of $X$ and $(B,s)$ of $Y$ and an arrow $g\colon A\to B$ of $\mathcal C_1$ with $\Phi(g)r=sf$. A *left resolution* of an object or an arrow is a right resolution for $\Phi^{\mathrm{op}}\colon(\mathcal C_1^{\mathrm{op}},W_1^{\mathrm{op}})\to(\mathcal C_2^{\mathrm{op}},W_2^{\mathrm{op}})$. So a left resolution of $X$ is given by an arrow $\Phi A\to X$ in $W_2$.
:::

:::{prf:definition} Derivability structure
:label: def-derivability-structure

The morphism $\Phi$ of localisers is a *right derivability structure* if every object of $\mathcal C_2$ has a right resolution and the square

$$
w\colon L_2\Phi\longrightarrow\overline\Phi L_1
$$

with the top functor $\Phi$, the left functor $L_1$, the right functor $L_2$, and the bottom functor $\overline\Phi$ is exact. It is a *left derivability structure* if $\Phi^{\mathrm{op}}$ is a right derivability structure.
:::

The second condition does not depend on the choice of the localisations and of $\overline\Phi$. For another choice gives a square that is, up to isomorphisms of its left and right functors, the vertical composite of the given square and a square whose left and right functors are equivalences, and {prf:ref}`thm-composition-of-exact-squares` and {prf:ref}`prop-examples-of-exact-squares`(1) apply. If every object of $\mathcal C_2$ has a right resolution, then $\overline\Phi$ is essentially surjective, because a right resolution of $X$ gives isomorphisms $L_2X\cong L_2\Phi A\cong\overline\Phi L_1A$.

:::{prf:theorem} Existence of derived functors
:label: thm-derived-functors-from-derivability-structures

Let $\Phi$ be a right derivability structure, and let $F\colon\mathcal C_2\to\mathcal E$ be a functor.

1. The functor $F$ has a pointwise right derived functor at $\Phi A$ for an object $A$ of $\mathcal C_1$ if and only if $F\Phi$ has one at $A$. So $F$ has a pointwise right derived functor if and only if $F\Phi$ has one. If $(\mathrm RF,\xi)$ is a pointwise right derived functor of $F$, then $\mathrm RF\,\overline\Phi$ with the transformation $\mathrm RF(w)\,\xi\Phi\colon F\Phi\to\mathrm RF\,\overline\Phi L_1$ is a pointwise right derived functor of $F\Phi$.
1. Suppose that $F\Phi$ inverts $W_1$. Then $F$ has a right derived functor $(\mathrm RF,\xi)$. It is pointwise and absolute, and $\xi_{\Phi A}\colon F\Phi A\to\mathrm RF(L_2\Phi A)$ is an isomorphism for all objects $A$ of $\mathcal C_1$. So every right resolution $r\colon X\to\Phi A$ gives an isomorphism $\mathrm RF(L_2X)\cong F\Phi A$.
1. Suppose that $F\Phi$ inverts $W_1$. A pair $(G,\zeta)$ of a functor $G\colon\mathcal D_2\to\mathcal E$ and a natural transformation $\zeta\colon F\to GL_2$ is a right derived functor of $F$ if and only if $\zeta_{\Phi A}$ is an isomorphism for all objects $A$ of $\mathcal C_1$.

:::

:::{prf:proof}
(1) Let $A$ be an object of $\mathcal C_1$. By {prf:ref}`thm-criteria-for-exact-squares`(2) the functor $L_1\downarrow L_1A\to L_2\downarrow\overline\Phi L_1A$ is final, and it is compatible with the diagrams of $F\Phi$ and $F$. So by {prf:ref}`thm-final-functor-colimits` the diagram of $F$ on $L_2\downarrow\overline\Phi L_1A\cong L_2\downarrow L_2\Phi A$ has a colimit if and only if the diagram of $F\Phi$ on $L_1\downarrow L_1A$ has one. For every object $X$ of $\mathcal C_2$ there is an arrow $X\to\Phi A$ in $W_2$, and by {prf:ref}`prop-pointwise-derived-functors`(1) it suffices to consider the objects $\Phi A$. The last assertion is {prf:ref}`thm-exact-squares-and-kan-extensions`(1).

(2) By {prf:ref}`thm-derived-functors-of-functors-that-invert` the functor $F\Phi$ has a pointwise right derived functor, and the natural transformation of every right derived functor of $F\Phi$ is an isomorphism. By (1) and {prf:ref}`prop-pointwise-derived-functors`(2) the functor $F$ has a right derived functor $(\mathrm RF,\xi)$, which is pointwise, and $\mathrm RF(w_A)\,\xi_{\Phi A}$ is an isomorphism for all $A$. So $\xi_{\Phi A}$ is an isomorphism.

(3) Let $\zeta$ be a natural transformation such that all $\zeta_{\Phi A}$ are isomorphisms. There is a natural transformation $\sigma\colon\mathrm RF\to G$ with $\sigma L_2\circ\xi=\zeta$. By (2) the arrow $\sigma_{L_2\Phi A}$ is an isomorphism for all $A$. Every object of $\mathcal D_2$ is isomorphic to an object $L_2\Phi A$, and so $\sigma$ is an isomorphism. Hence $(G,\zeta)$ is a right derived functor. The converse follows from (2) and {prf:ref}`prop-basic-properties-of-derived-functors`(1).

It remains to show in (2) that $(\mathrm RF,\xi)$ is absolute. Let $H$ be a functor on $\mathcal E$. Then $HF\Phi$ inverts $W_1$, and $H(\xi_{\Phi A})$ is an isomorphism for all $A$. So $(H\,\mathrm RF,H\xi)$ is a right derived functor of $HF$ by (3).
:::

## Construction of derivability structures

:::{prf:theorem} Criterion for derivability structures
:label: thm-construction-of-derivability-structures

Suppose that $W_2$ contains all identities, that $\Phi$ is a localised equivalence, that the category of right resolutions of every object of $\mathcal C_2$ is connected, and that every arrow of $\mathcal C_2$ has a right resolution. Then $\Phi$ is a right derivability structure.
:::

:::{prf:proof}
By {prf:ref}`prop-localised-equivalences`(2) the functor $L_2\Phi$ is a localisation at $W_1$. So we may take $L_1=L_2\Phi$, $\overline\Phi=1$, and $w=1$. For an arrow $y\colon L_2X\to Z$ of $\mathcal D_2$ with an object $X$ of $\mathcal C_2$ we have to show that the category $\mathcal J_y$ of the triples $(A,a,b)$ with $a\colon X\to\Phi A$ and $b\colon L_2\Phi A\to Z$ and $b\,L_2(a)=y$ is connected. For a right resolution $(A,r)$ of $X$ let

$$
c_y(A,r)=(A,\,r,\,y\,L_2(r)^{-1}).
$$

This defines a functor $c_y$ from the category of right resolutions of $X$ to $\mathcal J_y$. Since its source is connected, all objects $c_y(A,r)$ belong to the same connected component of $\mathcal J_y$. We show that every object $(A,a,b)$ of $\mathcal J_y$ belongs to this component. Let $r\colon X\to\Phi B$, $s\colon\Phi A\to\Phi A'$, and $g\colon B\to A'$ form a right resolution of the arrow $a\colon X\to\Phi A$, so that $\Phi(g)r=sa$.

The composition with $a$ is a functor $\mathcal J_b\to\mathcal J_y$, $(A'',a'',b'')\mapsto(A'',a''a,b'')$, where $\mathcal J_b$ is the category for the object $\Phi A$ and the arrow $b\colon L_2\Phi A\to Z$. The objects $c_b(A,1)=(A,1,b)$ and $c_b(A',s)=(A',s,b\,L_2(s)^{-1})$ belong to the same component of $\mathcal J_b$. So $(A,a,b)$ and $(A',sa,b\,L_2(s)^{-1})$ belong to the same component of $\mathcal J_y$. From $L_2(s)^{-1}\,L_2\Phi(g)\,L_2(r)=L_2(a)$ and $b\,L_2(a)=y$ we obtain $b\,L_2(s)^{-1}\,L_2\Phi(g)=y\,L_2(r)^{-1}$. So $g$ is an arrow

$$
c_y(B,r)=(B,\,r,\,y\,L_2(r)^{-1})\longrightarrow(A',\,sa,\,b\,L_2(s)^{-1})
$$

of $\mathcal J_y$. This proves the claim. As $X$ has a right resolution, $\mathcal J_y$ is not empty.
:::

:::{prf:corollary} Functorial resolutions
:label: cor-functorial-resolutions-and-derivability

Suppose that $\Phi$ is fully faithful, that $W_2$ contains all identities, is closed under composition, and has the two-out-of-three property, and that $W_1$ is the class of the arrows $s$ with $\Phi(s)\in W_2$. Suppose also that there are a functor $\rho\colon\mathcal C_2\to\mathcal C_1$ and a natural transformation $i\colon1\to\Phi\rho$ whose components belong to $W_2$. Then $\Phi$ is a localised equivalence and a right derivability structure.
:::

:::{prf:proof}
For $s\colon X\to Y$ in $W_2$ we have $\Phi\rho(s)\,i_X=i_Y\,s\in W_2$. So $\Phi\rho(s)\in W_2$ by the two-out-of-three property, and $\rho(W_2)\subseteq W_1$. Since $\Phi$ is fully faithful, there is a natural transformation $\iota\colon1\to\rho\Phi$ with $\Phi(\iota_A)=i_{\Phi A}$, and its components belong to $W_1$. By {prf:ref}`prop-localised-equivalences`(4) the functor $\Phi$ is a localised equivalence. An arrow $f\colon X\to Y$ of $\mathcal C_2$ has the right resolution given by $i_X$, $i_Y$, and $\rho(f)$. Let $(A,r)$ be a right resolution of $X$. Then

$$
\Phi(\iota_A)\,r=i_{\Phi A}\,r=\Phi(\rho(r))\,i_X
$$

belongs to $W_2$. So $(\rho\Phi A,i_{\Phi A}r)$ is a right resolution of $X$, and $\iota_A$ and $\rho(r)$ are arrows to it from $(A,r)$ and from $(\rho X,i_X)$. Hence the category of right resolutions of $X$ is connected, and {prf:ref}`thm-construction-of-derivability-structures` applies.
:::

:::{prf:theorem} Resolutions by local objects
:label: thm-local-objects-and-derivability-structures

Let $W$ be a class of arrows of a category $\mathcal C$, let $L\colon\mathcal C\to\mathcal D$ be a localisation at $W$, and let $\mathcal I$ be a full subcategory of $\mathcal C$ whose objects are $W$-local, such that every object $X$ of $\mathcal C$ has an arrow $X\to I$ in $W$ to an object $I$ of $\mathcal I$. Let $W_{\mathcal I}$ be the class of all isomorphisms of $\mathcal I$, and suppose that $W$ contains it.

1. The restriction of $L$ to $\mathcal I$ is an equivalence $\mathcal I\to\mathcal D$, and the inclusion $(\mathcal I,W_{\mathcal I})\to(\mathcal C,W)$ is a right derivability structure.
1. Every functor $F\colon\mathcal C\to\mathcal E$ has a right derived functor $(\mathrm RF,\xi)$. It is pointwise and absolute, and $\xi_I$ is an isomorphism for every object $I$ of $\mathcal I$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-morphisms-to-local-objects` the functor $L$ induces bijections $\mathcal C(X,I)\to\mathcal D(LX,LI)$ for all objects $X$ of $\mathcal C$ and $I$ of $\mathcal I$. So its restriction to $\mathcal I$ is fully faithful. It is essentially surjective, because every object $LX$ is isomorphic to an object $LI$. The identity of $\mathcal I$ is a localisation at $W_{\mathcal I}$. So in {prf:ref}`def-derivability-structure` we can take $L_1=1$ and the restriction $L|_{\mathcal I}$ as $\overline\Phi$. Let $g\colon LX\to LI$ be an arrow of $\mathcal D$ with $I$ in $\mathcal I$. There is a unique arrow $f\colon X\to I$ of $\mathcal C$ with $L(f)=g$. An object of $\mathcal J_g$ is a triple $(I',a,b)$ with $a\colon X\to I'$, $b\colon I'\to I$, and $L(b)L(a)=g$, and this means $ba=f$. So $(I,f,1)$ is a terminal object of $\mathcal J_g$, and $\mathcal J_g$ is connected.

(2) The restriction of $F$ to $\mathcal I$ inverts $W_{\mathcal I}$. So this is {prf:ref}`thm-derived-functors-from-derivability-structures`(2).
:::

:::{prf:proposition} Operations on derivability structures
:label: prop-operations-on-derivability-structures

1. Let $\Psi\colon(\mathcal C_2,W_2)\to(\mathcal C_3,W_3)$ be a morphism of localisers such that $W_3$ is closed under composition. If $\Phi$ and $\Psi$ are right derivability structures, then so is $\Psi\Phi$. If $\Phi$ and $\Psi\Phi$ are right derivability structures, then so is $\Psi$.
1. Let $\Lambda_j\colon(\mathcal C_j,W_j)\to(\mathcal C_j',W_j')$ be localised equivalences for $j=1,2$, let $\Phi'\colon(\mathcal C_1',W_1')\to(\mathcal C_2',W_2')$ be a morphism of localisers, and let $u\colon\Lambda_2\Phi\to\Phi'\Lambda_1$ be a natural isomorphism that is an exact square with the top functor $\Phi$. Suppose that $\Lambda_2$ is essentially surjective and that $W_2'$ contains every arrow isomorphic to one of its elements. If $\Phi$ is a right derivability structure, then so is $\Phi'$.
1. Let $J$ be a finite set, and let $\Phi_j\colon(\mathcal C_j,W_j)\to(\mathcal C_j',W_j')$ for $j\in J$ be right derivability structures such that all classes $W_j$ and $W_j'$ contain the identities. Then $\prod_j\Phi_j\colon(\prod_j\mathcal C_j,\prod_jW_j)\to(\prod_j\mathcal C_j',\prod_jW_j')$ is a right derivability structure.

The dual statements hold for left derivability structures.
:::

:::{prf:proof}
(1) If $X\to\Psi Y$ and $Y\to\Phi A$ are right resolutions, then the composite $X\to\Psi Y\to\Psi\Phi A$ is a right resolution of $X$ for $\Psi\Phi$. A right resolution of $X$ for $\Psi\Phi$ is also one for $\Psi$. The square of $\Psi\Phi$ is the horizontal composite of the squares of $\Phi$ and $\Psi$. The functor $\overline\Phi$ is essentially surjective. So the assertions follow from {prf:ref}`thm-composition-of-exact-squares`(2).

(2) Let $L_j'\colon\mathcal C_j'\to\mathcal D_j'$ be a localisation at $W_j'$. By {prf:ref}`prop-localised-equivalences`(2) the functor $L_j'\Lambda_j$ is a localisation at $W_j$. Let $\overline{\Phi'}$ be a localised functor of $\Phi'$ with $w'\colon L_2'\Phi'\cong\overline{\Phi'}L_1'$. The vertical composite of the squares $u$ and $w'$ is a square of $\Phi$ for the localisations $L_1'\Lambda_1$ and $L_2'\Lambda_2$, and so it is exact. Since $u$ is exact and $\Lambda_2$ is essentially surjective, $w'$ is exact by {prf:ref}`thm-composition-of-exact-squares`(1). Every object of $\mathcal C_2'$ is isomorphic to an object $\Lambda_2X$. Let $r\colon X\to\Phi A$ be a right resolution of $X$. The composite of $\Lambda_2(r)$ and the isomorphism $\Lambda_2\Phi A\cong\Phi'\Lambda_1A$ is isomorphic to $\Lambda_2(r)$, and so it is a right resolution of $\Lambda_2X$. The same holds for isomorphic objects.

(3) By {prf:ref}`thm-localisation-of-products` products of localisations at classes that contain the identities are localisations at the products of the classes. So the square of $\prod_j\Phi_j$ is the product of the squares of the $\Phi_j$, which is exact by {prf:ref}`prop-products-of-exact-squares`. A family of right resolutions is a right resolution of the family.
:::

## Model categories

:::{prf:theorem} Cofibrant and fibrant objects
:label: thm-derivability-structures-for-model-categories

Let $\mathcal C$ be a model category. We regard $\mathcal C$, $\mathcal C_{\mathrm c}$, and $\mathcal C_{\mathrm f}$ as localisers with the classes of weak equivalences. The inclusion $\mathcal C_{\mathrm c}\to\mathcal C$ is a left derivability structure, and the inclusion $\mathcal C_{\mathrm f}\to\mathcal C$ is a right derivability structure.
:::

:::{prf:proof}
By duality it suffices to treat $\mathcal C_{\mathrm c}$. We verify the hypotheses of the dual of {prf:ref}`thm-construction-of-derivability-structures`. The inclusion is a localised equivalence by {prf:ref}`thm-homotopy-category-replacements`. A left resolution of $X$ is a weak equivalence $X'\to X$ with $X'$ cofibrant. By {prf:ref}`prop-cofibrant-fibrant-objects`(3) there is a trivial fibration $p\colon X_0\to X$ with $X_0$ cofibrant. Let $q\colon X'\to X$ be another left resolution. Since $X'$ is cofibrant and $p$ is a trivial fibration, there is an arrow $f\colon X'\to X_0$ with $pf=q$. So every object of the category of left resolutions of $X$ has an arrow to $(X_0,p)$, and the category is connected. By {prf:ref}`prop-cofibrant-fibrant-objects`(4) every arrow of $\mathcal C$ has a left resolution.
:::

:::{prf:corollary} Quillen's adjunction theorem
:label: cor-derived-adjunction-for-model-categories

Let $F\colon\mathcal C\to\mathcal C'$ be left adjoint to $G\colon\mathcal C'\to\mathcal C$, where $\mathcal C$ and $\mathcal C'$ are model categories. Suppose that $F$ takes weak equivalences between cofibrant objects to weak equivalences and that $G$ takes weak equivalences between fibrant objects to weak equivalences. Then $F$ has a total left derived functor $\mathrm LF\colon\operatorname{Ho}(\mathcal C)\to\operatorname{Ho}(\mathcal C')$, $G$ has a total right derived functor $\mathrm RG\colon\operatorname{Ho}(\mathcal C')\to\operatorname{Ho}(\mathcal C)$, and $\mathrm LF$ is left adjoint to $\mathrm RG$. If $X'\to X$ is a weak equivalence from a cofibrant object, then $\mathrm LF(X)\cong F(X')$ in $\operatorname{Ho}(\mathcal C')$, and if $Y\to Y'$ is a weak equivalence to a fibrant object, then $\mathrm RG(Y)\cong G(Y')$ in $\operatorname{Ho}(\mathcal C)$.

The hypotheses are satisfied if $F$ preserves trivial cofibrations and $G$ preserves trivial fibrations.
:::

:::{prf:proof}
Let $\gamma'\colon\mathcal C'\to\operatorname{Ho}(\mathcal C')$ be the localisation. The restriction of $\gamma'F$ to $\mathcal C_{\mathrm c}$ inverts the weak equivalences. By {prf:ref}`thm-derivability-structures-for-model-categories` and the dual of {prf:ref}`thm-derived-functors-from-derivability-structures`(2) the functor $\gamma'F$ has a left derived functor, which is absolute, with the stated values. The same holds for $\mathrm RG$. So {prf:ref}`thm-adjunction-of-derived-functors` gives the adjunction. The last assertion follows from {prf:ref}`prop-ken-brown-lemma`.
:::

:::{prf:example} Derivability structures
:label: ex-derivability-structures

1. Let $\mathcal A$ be an abelian category with enough injectives, and let $\mathrm K^+(\mathcal I)$ be the category of the bounded below complexes of injective objects and homotopy classes of morphisms. These complexes are K-injective. By {prf:ref}`thm-morphisms-to-k-injective-complexes` this means that they are local for the quasi-isomorphisms in $\mathrm K^+(\mathcal A)$. So by {prf:ref}`thm-local-objects-and-derivability-structures` the inclusion $\mathrm K^+(\mathcal I)\to\mathrm K^+(\mathcal A)$ is a right derivability structure for the isomorphisms and the quasi-isomorphisms. Every functor on $\mathrm K^+(\mathcal A)$, additive or not, has a right derived functor on $\mathrm D^+(\mathcal A)$.
1. Let $L\colon\mathcal C\to\mathcal D$ be a Bousfield localisation at the class $W$ of all arrows that it inverts, with the right adjoint $R$ and the unit $\eta$ ({prf:ref}`thm-existence-of-bousfield-localisations`). The $W$-local objects satisfy the hypotheses of {prf:ref}`thm-local-objects-and-derivability-structures`. The right derived functor of a functor $F$ on $\mathcal C$ is $FR$ with the transformation $F\eta\colon F\to FRL$.

:::

% history

Quillen proved the existence of the total derived functors and their adjunction for model categories. Maltsiniotis derives the adjunction from a formal theorem on absolute derived functors, and remarks that the hypotheses on cofibrations and fibrations in Quillen's theorem are not needed. The paper announces a generalisation in joint work with Kahn that contains all known adjunction theorems for derived functors (Remarks, p. 5 of {cite}`Maltsiniotis2007`). Kahn and Sujatha also refer to this work, in connection with their conditions for an equivalence of localised categories, which imply the existence of absolute derived functors (Introduction of {cite}`KahnSujatha2007`). It appeared under the title *Structures de dérivabilité* {cite:p}`KahnMaltsiniotis2008`, and Maltsiniotis cites it for exact squares (Section 2.4 of {cite}`Maltsiniotis2012`).

Resolutions by a functor with a natural weak equivalence are called deformations by Dwyer, Hirschhorn, Kan, and Smith. Shulman uses them to construct derived functors in homotopy theory (Section 3 of {cite}`Shulman2006`). Rădulescu-Banu proves the existence of derived functors for functors that preserve weak equivalences after the composition with an approximation, which is a functor that gives resolutions of objects and of arrows (Sections 5.4 to 5.7 of {cite}`RadulescuBanu2009`). Yekutieli gives sufficient conditions for the existence of derived functors in terms of a full subcategory in which every object has a resolution (Section 8.3 of {cite}`Yekutieli2020`).

% formalisation-note

In Mathlib, Joël Riou formalises derivability structures in the directory `Mathlib/CategoryTheory/Localization/DerivabilityStructure`, following the work of Kahn and Maltsiniotis. The examples of the cofibrant and the fibrant objects of a model category and of the complexes of injective objects are in the files `DerivabilityStructureCofibrant.lean`, `DerivabilityStructureFibrant.lean`, and `DerivabilityStructureInjectives.lean`. The file `Product.lean` says that Kahn and Maltsiniotis did not study products of derivability structures. The links do not cover {prf:ref}`thm-local-objects-and-derivability-structures`, {prf:ref}`cor-derived-adjunction-for-model-categories`, and part (2) of {prf:ref}`ex-derivability-structures`.
