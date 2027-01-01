(sec-category-of-small-categories)=
# The category of small categories

The small categories and the functors between them form a category that has all small limits and colimits and in which functor categories are the exponentials. For example, the product of two categories is their product in this category, and the functors $\mathcal C\times\mathcal D\to\mathcal E$ correspond to the functors from $\mathcal C$ to the functor category $\mathcal E^{\mathcal D}$.

Sets are the simplest examples of categories, in two ways. A set can be regarded as a category without morphisms between different objects, or as a category with exactly one morphism between any two objects. These two functors and the functors of objects and of connected components form a string of adjoint functors, which explains how objects and components behave under limits and colimits. The page also describes the passage to the opposite category, which is an involution of the category of small categories.

This page contains the following statements.

* {prf:ref}`prop-limits-of-small-categories` describes limits, and {prf:ref}`thm-sets-and-small-categories` the adjoint functors between sets and small categories.
* {prf:ref}`prop-colimits-of-small-categories` describes colimits.
* {prf:ref}`thm-small-categories-cartesian-closed` shows that the category of small categories is Cartesian closed.
* {prf:ref}`prop-opposite-as-involution` treats the passage to opposite categories.
* {prf:ref}`ex-category-of-small-categories` contains pushouts that are not compatible with equivalences of categories.

In what follows, $\mathbf{Cat}$ is the category of small categories, which is the underlying category of the $2$-category in {prf:ref}`prop-2-category-whiskering`. For a small category $\mathcal C$ let $\operatorname{ob}\mathcal C$ be the set of its objects, $\operatorname{mor}\mathcal C$ the set of its morphisms, and $\pi_0(\mathcal C)$ the set of its connected components ({prf:ref}`def-connected-category`). For a set $X$ let $DX$ be the discrete category with the set of objects $X$, whose only morphisms are the identities, and let $\Delta(X)$ be the codiscrete groupoid on $X$, which has the set of objects $X$ and exactly one morphism between any two objects ({prf:ref}`prop-codiscrete-groupoids`).

:::{prf:proposition} Limits of small categories
:label: prop-limits-of-small-categories

Let $(\mathcal C_j)$ be a diagram of small categories, indexed by a small category $\mathcal J$.

1. The diagram has a limit $\mathcal L$ in $\mathbf{Cat}$. Its objects are the families $(x_j)$ of objects $x_j$ of $\mathcal C_j$ with $\mathcal C_u(x_i)=x_j$ for all $u\colon i\to j$ in $\mathcal J$, and its morphisms are the families of morphisms with the same property. So $\mathcal L\bigl((x_j),(y_j)\bigr)=\lim_j\mathcal C_j(x_j,y_j)$, and the functors $\operatorname{ob}$ and $\operatorname{mor}$ from $\mathbf{Cat}$ to $\mathbf{Set}$ preserve limits.
1. A small category is a terminal object of $\mathbf{Cat}$ if and only if it has exactly one object and exactly one morphism.

:::

:::{prf:proof}
(1) The composition and the identities of $\mathcal L$ are defined in each component, and the projections $\mathcal L\to\mathcal C_j$ are functors. A family of functors $F_j\colon\mathcal T\to\mathcal C_j$ with $\mathcal C_uF_i=F_j$ gives a unique functor $\mathcal T\to\mathcal L$, $t\mapsto(F_jt)$, $f\mapsto(F_jf)$. The descriptions of the objects and the morphisms are those of limits of sets.

(2) For $\mathcal J=\emptyset$ the category $\mathcal L$ in (1) has one object and one morphism. Any two terminal objects are isomorphic, and a category that is isomorphic to $\mathcal L$ has the same property. Conversely, a category with exactly one object and exactly one morphism is isomorphic to $\mathcal L$, so it is terminal.
:::

:::{prf:theorem} Sets and small categories
:label: thm-sets-and-small-categories

1. There are adjunctions

   $$
   \pi_0\dashv D\dashv\operatorname{ob}\dashv\Delta
   $$

   between the functors $\pi_0,\operatorname{ob}\colon\mathbf{Cat}\to\mathbf{Set}$ and $D,\Delta\colon\mathbf{Set}\to\mathbf{Cat}$. The functors $D$ and $\Delta$ are fully faithful.
1. The functor $\pi_0$ preserves finite products. It does not preserve equalisers, so it has no left adjoint. The functor $\Delta$ does not preserve coproducts, so it has no right adjoint.

:::

:::{prf:proof}
(1) The second and the third adjunction are {prf:ref}`prop-codiscrete-groupoids`(3). A functor $\mathcal C\to DX$ is a map $\operatorname{ob}\mathcal C\to X$ that has the same value on the source and the target of every morphism. This is the same thing as a map that is constant on the connected components, that is, a map $\pi_0(\mathcal C)\to X$. This bijection is natural. For sets $X$ and $Y$ the functors $DX\to DY$ and the functors $\Delta(X)\to\Delta(Y)$ are the maps $X\to Y$.

(2) Finite products and equalisers are described in {prf:ref}`prop-limits-of-small-categories`. A terminal category has one connected component. For objects $c$ and $c'$ of $\mathcal C$ and $d$ and $d'$ of $\mathcal D$, a zigzag from $c$ to $c'$ and a zigzag from $d$ to $d'$ give a zigzag from $(c,d)$ to $(c',d)$ and then to $(c',d')$. So $\pi_0(\mathcal C\times\mathcal D)\to\pi_0(\mathcal C)\times\pi_0(\mathcal D)$ is injective, and it is clearly surjective. The equaliser of the two functors from the terminal category to $[1]=\{0<1\}$ is empty, but the two maps between the sets of connected components agree and have an
equaliser with one element. The coproduct of $\Delta(\{0\})$ and $\Delta(\{1\})$ is their disjoint union, since a functor on the disjoint union is a pair of functors. It is not connected, but $\Delta(\{0,1\})$ is. So the claims follow from {prf:ref}`thm-adjoints-preserve-limits`.
:::

:::{prf:proposition} Colimits of small categories
:label: prop-colimits-of-small-categories

Every diagram $(\mathcal C_j)$ of small categories that is indexed by a small category has a colimit in $\mathbf{Cat}$.

1. The set of objects of the colimit is $\operatorname{colim}_j\operatorname{ob}\mathcal C_j$, and its set of connected components is $\operatorname{colim}_j\pi_0(\mathcal C_j)$.
1. Every morphism of the colimit is a composite of images of morphisms of the categories $\mathcal C_j$.
1. The coproduct of a family of small categories is their disjoint union, in which there are no morphisms between objects of different categories of the family.

:::

:::{prf:proof}
By {prf:ref}`cor-categories-reflective-in-simplicial-sets` the colimit exists and is the homotopy category of the simplicial set $X=\operatorname{colim}_jN\mathcal C_j$. Its morphisms are the composites of the classes of edges of $X$ by {prf:ref}`def-homotopy-category-simplicial-set`. By {prf:ref}`prop-simplicial-limits-colimits`(1) every edge of $X$ is the image of an edge of some $N\mathcal C_j$, that is, of a morphism of $\mathcal C_j$. This proves (2). The functors $\operatorname{ob}$ and $\pi_0$ have right adjoints by {prf:ref}`thm-sets-and-small-categories`, so they preserve colimits by {prf:ref}`thm-adjoints-preserve-limits`. This proves (1). A family of functors $\mathcal C_j\to\mathcal D$ is the same thing as a functor from the disjoint union to $\mathcal D$, which proves (3).
:::

:::{prf:theorem} Small categories are Cartesian closed
:label: thm-small-categories-cartesian-closed

Let $\mathcal C$, $\mathcal D$, and $\mathcal E$ be small categories.

1. There is an isomorphism of categories

   $$
   \mathcal E^{\mathcal C\times\mathcal D}\to(\mathcal E^{\mathcal D})^{\mathcal C},\qquad H\mapsto\bigl(c\mapsto H(c,-)\bigr).
   $$

   It is natural in the three categories.
1. The category $\mathbf{Cat}$ is Cartesian closed, and the exponential of $\mathcal E$ by $\mathcal D$ is the functor category $\mathcal E^{\mathcal D}$ with the evaluation functor $\mathcal E^{\mathcal D}\times\mathcal D\to\mathcal E$.
1. There is an isomorphism $(\mathcal E^{\mathcal D})^{\mathcal C}\cong(\mathcal E^{\mathcal C})^{\mathcal D}$ that sends $G$ to the functor $d\mapsto G(-)(d)$.

:::

:::{prf:proof}
(1) A morphism $f\colon c\to c'$ gives the natural transformation $H(c,-)\Rightarrow H(c',-)$ with the components $H(f,1_d)$. The naturality is the equation $H(f,1_{d'})\,H(1_c,g)=H(1_{c'},g)\,H(f,1_d)$ for $g\colon d\to d'$, whose two sides are $H(f,g)$. So we obtain a functor $\mathcal C\to\mathcal E^{\mathcal D}$. Conversely, a functor $G\colon\mathcal C\to\mathcal E^{\mathcal D}$ gives the functor $H$ with $H(c,d)=G(c)(d)$ and $H(f,g)=G(f)_{d'}\,G(c)(g)=G(c')(g)\,G(f)_d$. It preserves composites, since for $f'\colon c'\to c''$ and
$g'\colon d'\to d''$ we have

$$
\begin{aligned}
H(f'f,g'g)&=G(f')_{d''}\,G(f)_{d''}\,G(c)(g')\,G(c)(g)\\
&=G(f')_{d''}\,G(c')(g')\,G(f)_{d'}\,G(c)(g)=H(f',g')\,H(f,g).
\end{aligned}
$$

The two constructions are inverse to each other. A natural transformation $H\Rightarrow H'$ is a family of morphisms $H(c,d)\to H'(c,d)$ that is natural in $c$ and in $d$, since every morphism $(f,g)$ is the composite of $(f,1)$ and $(1,g)$. The same families are the natural transformations between the corresponding functors $\mathcal C\to\mathcal E^{\mathcal D}$. The naturality is clear.

(2) The category $\mathcal E^{\mathcal D}$ is small, since $\mathcal D$ and $\mathcal E$ are small. The bijection on objects in (1) says that $\mathcal E\mapsto\mathcal E^{\mathcal D}$ is right adjoint to $\mathcal C\mapsto\mathcal C\times\mathcal D$. Finite products exist by {prf:ref}`prop-limits-of-small-categories`. The counit belongs to the identity functor of $\mathcal E^{\mathcal D}$, so it is $(G,d)\mapsto G(d)$ on objects.

(3) We compose the isomorphisms of (1) for $\mathcal C\times\mathcal D$ and for $\mathcal D\times\mathcal C$.
:::

:::{prf:proposition} Opposite categories
:label: prop-opposite-as-involution

The rules $\mathcal C\mapsto\mathcal C^{\mathrm{op}}$ and $F\mapsto F^{\mathrm{op}}$ define an isomorphism of categories $\mathbf{Cat}\to\mathbf{Cat}$ that is its own inverse. Together with $\alpha\mapsto\alpha^{\mathrm{op}}$, where $\alpha\colon F\Rightarrow G$ gives $\alpha^{\mathrm{op}}\colon G^{\mathrm{op}}\Rightarrow F^{\mathrm{op}}$ with the same components, they define an isomorphism of $2$-categories $\mathbf{Cat}^{\mathrm{co}}\to\mathbf{Cat}$. In particular, $F\dashv G$ is an adjunction if and only if
$G^{\mathrm{op}}\dashv F^{\mathrm{op}}$ is one.
:::

:::{prf:proof}
The functor $F^{\mathrm{op}}$ has the same values as $F$, so $(GF)^{\mathrm{op}}=G^{\mathrm{op}}F^{\mathrm{op}}$ and $(F^{\mathrm{op}})^{\mathrm{op}}=F$. The naturality square of $\alpha$ for a morphism $f\colon c\to c'$ is the naturality square of $\alpha^{\mathrm{op}}$ for the morphism $f\colon c'\to c$ of $\mathcal C^{\mathrm{op}}$, with the arrows reversed. The components of $\beta*\alpha$ and of $\beta^{\mathrm{op}}*\alpha^{\mathrm{op}}$ agree. The last statement follows from {prf:ref}`prop-adjunctions-in-bicategories-basic`, since an adjunction $F\dashv G$ in $\mathbf{Cat}$ is an adjunction $G\dashv F$ in $\mathbf{Cat}^{\mathrm{co}}$.
:::

The categories $\mathcal C$ and $\mathcal C^{\mathrm{op}}$ need not be equivalent. For example, the ordered set of the natural numbers has a least element and no greatest element.

:::{prf:example} Pushouts and equivalences
:label: ex-category-of-small-categories

Let $\mathbf1$ be the terminal category and let $D\{0,1\}\to\mathbf1$ be the unique functor.

1. The pushout of $\mathbf1\leftarrow D\{0,1\}\to[1]$ is the additive monoid $\mathbb N$, regarded as a category with one object. Indeed, a functor from the pushout to $\mathcal C$ is a morphism of $\mathcal C$ whose source is equal to its target, and it is determined by the image of $1$ in $\mathbb N$.
1. In the same way, the pushout of $\mathbf1\leftarrow D\{0,1\}\to\Delta(\{0,1\})$ is the group $\mathbb Z$, regarded as a category with one object, since a functor from $\Delta(\{0,1\})$ to $\mathcal C$ is an isomorphism of $\mathcal C$.
1. The functor $\Delta(\{0,1\})\to\mathbf1$ is an equivalence of categories, but the pushout of $\mathbf1\leftarrow D\{0,1\}\to\mathbf1$ is $\mathbf1$, which is not equivalent to $\mathbb Z$. So colimits in $\mathbf{Cat}$ are not compatible with equivalences.

:::

% history

The second edition of Riehl's book describes the limits of small categories and deduces the existence of colimits from the fact that the nerve identifies small categories with a reflective subcategory of the category of simplicial sets (Propositions 3.6.6 and 4.5.14 and Corollary 4.5.15 of {cite}`Riehl2026`). The adjoints of the functor of objects are an exercise in the book (Exercise 4.1.ii of {cite}`Riehl2026`). The nerve and its left adjoint are treated on the page about the homotopy category of a simplicial set.

% formalisation-note

In Mathlib, the category of small categories is by Yury Kudryashov in `Mathlib/CategoryTheory/Category/Cat.lean`. Its limits are by Kim Morrison, its colimits by Mario Carneiro and Emily Riehl, the Cartesian closed structure by Riehl, the terminal object by Robin Carlier and Riehl, the first two adjunctions with sets by Nicolas Rolland, and the passage to opposite categories by Jakob von Raumer, all in files of the folder `Mathlib/CategoryTheory/Category/Cat`. The functor $\Delta$ and its adjunction are by Alvaro Belmonte and Joël Riou in `Mathlib/CategoryTheory/CodiscreteCategory.lean`, and the disjoint unions are by Bhavik Mehta in `Mathlib/CategoryTheory/Sigma/Basic.lean`. The links do not cover {prf:ref}`thm-sets-and-small-categories`(2), {prf:ref}`prop-colimits-of-small-categories`(1) and (2), and
{prf:ref}`ex-category-of-small-categories`.
