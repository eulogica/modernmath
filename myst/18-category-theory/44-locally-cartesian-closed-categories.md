(sec-locally-cartesian-closed-categories)=
# Locally Cartesian closed categories

A locally Cartesian closed category is a category with pullbacks in which every slice category is Cartesian closed, so that there are objects of maps not only between two objects but also between two families of objects with the same index object. For example, let
$(A_i)_{i\in I}$ and $(B_i)_{i\in I}$ be families of sets, given by maps $A\to I$ and $B\to I$. The family of the sets of all maps from $A_i$ to $B_i$ is an exponential in the category of sets over $I$.

There is an equivalent description by pullback functors. In a locally Cartesian closed category, the pullback along every morphism has a right adjoint. In the case of sets, this right adjoint forms the products of the members of a family over the fibres of a map.

This page contains the following statements.

* {prf:ref}`def-exponentiable-morphism` introduces exponentiable objects and morphisms, and {prf:ref}`prop-exponentiable-morphism` shows that exponentiable morphisms can be composed.
* {prf:ref}`thm-object-of-sections` describes exponentiable objects by objects of sections.
* {prf:ref}`def-locally-cartesian-closed` introduces locally Cartesian closed categories, and {prf:ref}`thm-locally-cartesian-closed` characterises them by exponentiable morphisms.
* {prf:ref}`prop-locally-cartesian-closed-colimits` shows that colimits in such categories are universal.
* {prf:ref}`ex-locally-cartesian-closed` treats sets, presheaves, and small categories.

Slice categories and the functors $\Sigma_f$ and $f^*$ are introduced on [](#sec-comma-categories), and Cartesian closed categories on [](#sec-cartesian-closed-categories-of-spaces). The functor $f^*\colon\mathcal C/d\to\mathcal C/c$ is the pullback along
$f\colon c\to d$, and it is right adjoint to $\Sigma_f$, the composition with $f$.

:::{prf:definition} Exponentiable objects and morphisms
:label: def-exponentiable-morphism

Let $\mathcal C$ be a category.

1. Suppose that $\mathcal C$ has finite products. An object $c$ of $\mathcal C$ is *exponentiable* if the functor $x\mapsto x\times c$ has a right adjoint. Its values are the exponentials $x\mapsto x^c$.
1. Let $f\colon c\to d$ be a morphism that has a pullback along every morphism to $d$. The morphism $f$ is *exponentiable* if the functor $f^*\colon\mathcal C/d\to\mathcal C/c$ has a right adjoint. The right adjoint is denoted by
   $\Pi_f\colon\mathcal C/c\to\mathcal C/d$, and it is called the *dependent product* along $f$.
:::

So $\mathcal C$ is Cartesian closed if and only if all its objects are exponentiable. For an exponentiable morphism $f$ there are two adjunctions $\Sigma_f\dashv f^*\dashv\Pi_f$.

:::{prf:proposition} Composition of exponentiable morphisms
:label: prop-exponentiable-morphism

Let $\mathcal C$ be a category with pullbacks.

1. The identity morphism of every object $c$ is exponentiable, and $\Pi_{1_c}$ is isomorphic to the identity functor of $\mathcal C/c$.
1. If $f\colon c\to d$ and $g\colon d\to e$ are exponentiable, then $gf$ is exponentiable, and $\Pi_{gf}\cong\Pi_g\Pi_f$.
:::

:::{prf:proof}
By {prf:ref}`prop-base-change` there are isomorphisms $1_c^*\cong1$ and $(gf)^*\cong f^*g^*$. The identity functor is right adjoint to itself. This proves the first part. For the second part, $\Pi_g\Pi_f$ is right adjoint to $f^*g^*$ by {prf:ref}`prop-adjoints-unique`, so it is right adjoint to $(gf)^*$. Right adjoints are unique up to isomorphism.
:::

Every isomorphism $f$ of $\mathcal C$ is exponentiable as well, because $f^*$ is then an equivalence of categories with the quasi-inverse $(f^{-1})^*$.

:::{prf:theorem} Objects of sections
:label: thm-object-of-sections

Let $\mathcal C$ be a category with finite limits, let $c$ be an object of $\mathcal C$, and let $c^*\colon\mathcal C\to\mathcal C/c$ be the functor that sends $x$ to $x\times c$ with its projection to $c$. The following conditions are equivalent.

1. The object $c$ is exponentiable.
1. The functor $c^*$ has a right adjoint $\Pi_c\colon\mathcal C/c\to\mathcal C$.
1. The morphism $c\to1$ is exponentiable.

If they hold, then $\Pi_c(a,p)$, for a morphism $p\colon a\to c$, is the pullback of $p^c\colon a^c\to c^c$ along the morphism $1\to c^c$ that corresponds to the projection $1\times c\to c$. Moreover $x^c\cong\Pi_c(c^*x)$ for every object $x$.
:::

:::{prf:proof}
By {prf:ref}`prop-slice-basic` the forgetful functor $\mathcal C/1\to\mathcal C$ is an isomorphism of categories. Under this isomorphism the pullback along $c\to1$ is the functor $c^*$. So the second and the third condition are equivalent.

Suppose that $c$ is exponentiable, and let $\Pi_c(a,p)$ be the pullback described in the statement. A morphism from $x$ to it is a morphism $x\to a^c$ whose composite with $p^c$ is the composite of $x\to1$ and $1\to c^c$. By the adjunction this is a morphism $h\colon x\times c\to a$
such that $ph$ is the projection $x\times c\to c$, that is, a morphism from $c^*x$ to $(a,p)$ in $\mathcal C/c$. This bijection is natural in $x$ and in $(a,p)$. So $\Pi_c$ is right adjoint to $c^*$.

Conversely, suppose that $c^*$ has the right adjoint $\Pi_c$. The functor $x\mapsto x\times c$ is the composite of $c^*$ and the forgetful functor $\mathcal C/c\to\mathcal C$, which has the right adjoint $c^*$ by {prf:ref}`prop-base-change`. By
{prf:ref}`prop-adjoints-unique` the functor $\Pi_cc^*$ is right adjoint to this composite. So $c$ is exponentiable and $x^c\cong\Pi_c(c^*x)$.
:::

A morphism from $1$ to $\Pi_c(a,p)$ is a morphism $s\colon c\to a$ with $ps=1_c$, a section of $p$. This explains the name.

:::{prf:definition} Locally Cartesian closed category
:label: def-locally-cartesian-closed

A category $\mathcal C$ with pullbacks is *locally Cartesian closed* if the slice category $\mathcal C/c$ is Cartesian closed for every object $c$ of $\mathcal C$.
:::

The slice categories have finite products by {prf:ref}`thm-slice-limits`, and the product of $(x,f)$ and $(y,g)$ in $\mathcal C/c$ is the pullback $x\times_cy$. If $\mathcal C$ has a terminal object, then $\mathcal C$ is isomorphic to $\mathcal C/1$. So a locally Cartesian closed
category with a terminal object is Cartesian closed.

:::{prf:theorem} Characterisation by exponentiable morphisms
:label: thm-locally-cartesian-closed

Let $\mathcal C$ be a category with pullbacks.

1. A morphism $f\colon c\to d$ of $\mathcal C$ is exponentiable if and only if the object $(c,f)$ of $\mathcal C/d$ is exponentiable. The exponential of an object $(x,g)$ of $\mathcal C/d$ is then $\Pi_ff^*(x,g)$.
1. The category $\mathcal C$ is locally Cartesian closed if and only if every morphism of $\mathcal C$ is exponentiable.
1. If $\mathcal C$ is locally Cartesian closed, then so is every slice category $\mathcal C/c$.
:::

:::{prf:proof}
The category $\mathcal C/d$ has finite limits by {prf:ref}`thm-slice-limits`. By {prf:ref}`thm-object-of-sections`, applied to $\mathcal C/d$, the object $(c,f)$ is exponentiable if and only if the functor $\mathcal C/d\to(\mathcal C/d)/(c,f)$ that sends $(x,g)$ to the
product with $(c,f)$ has a right adjoint. By {prf:ref}`prop-slice-basic` the target is isomorphic to $\mathcal C/c$. The product of $(x,g)$ and $(c,f)$ is the pullback $x\times_dc$, and its projection to $(c,f)$ corresponds to the object $x\times_dc\to c$ of
$\mathcal C/c$. So the functor becomes $f^*$. This proves the first part, and the formula for the exponential is the one in {prf:ref}`thm-object-of-sections`.

The second part follows, since every object of $\mathcal C/d$ is a pair $(c,f)$. For the third part, the slice categories of $\mathcal C/c$ are isomorphic to slice categories of $\mathcal C$ by {prf:ref}`prop-slice-basic`, and $\mathcal C/c$ has pullbacks because it has finite
limits. A category isomorphic to a Cartesian closed category is Cartesian closed.
:::

:::{prf:proposition} Colimits in locally Cartesian closed categories
:label: prop-locally-cartesian-closed-colimits

Let $\mathcal C$ be a locally Cartesian closed category with a terminal object.

1. For every morphism $f\colon c\to d$ of $\mathcal C$ the functor $f^*\colon\mathcal C/d\to\mathcal C/c$ preserves colimits. Every colimit cone of $\mathcal C$ is universal.
1. An initial object of $\mathcal C$ is strict.
1. If $\mathcal C$ has finite coproducts and the coproducts of two objects are disjoint, then $\mathcal C$ is extensive.
:::

:::{prf:proof}
The functor $f^*$ has a right adjoint by {prf:ref}`thm-locally-cartesian-closed`. So it preserves colimits by {prf:ref}`thm-adjoints-preserve-limits`. Let $\lambda$ be a colimit cone under a diagram $F$ in $\mathcal C$ with summit $d$. The morphisms $\lambda_j$ make $F$ into a
diagram in $\mathcal C/d$, and $(d,1_d)$ is its colimit, because the forgetful functor $\mathcal C/d\to\mathcal C$ creates colimits by {prf:ref}`thm-slice-limits`. So for every $f\colon c\to d$ the object $f^*(d,1_d)=(c,1_c)$ is a colimit in $\mathcal C/c$ of the objects
$c\times_dFj$. The category $\mathcal C$ has finite products, because it has pullbacks and a terminal object. So the forgetful functor $\mathcal C/c\to\mathcal C$ has a right adjoint by {prf:ref}`prop-base-change`, and it preserves this colimit. So $c$ is a colimit of the pullbacks $c\times_dFj$, and $\lambda$ is universal by {prf:ref}`prop-van-kampen-colimit`.

The second part is the first part for the empty diagram, by {prf:ref}`prop-van-kampen-colimit`. The third part follows from the first one and {prf:ref}`thm-extensive-category`.
:::

:::{prf:example} Sets, presheaves, and small categories
:label: ex-locally-cartesian-closed

1. The category of sets is locally Cartesian closed. Let $f\colon I\to J$ be a map, and let $p\colon A\to I$ be a map with the fibres $A_i=p^{-1}(i)$. The fibre of $\Pi_f(A,p)$ over $j\in J$ is the product $\prod_{i\in f^{-1}(j)}A_i$. Indeed, for a map $q\colon X\to J$, a map
   $f^*(X,q)\to(A,p)$ over $I$ assigns to each $i\in I$ and each $x\in q^{-1}(f(i))$ an element of $A_i$, and this is the same as a map over $J$ from $X$ to the union of these products. The fibre of $\Sigma_f(A,p)$ over $j$ is the disjoint union of the sets $A_i$ with $i\in f^{-1}(j)$.
1. The category of presheaves of sets on a small category $\mathcal C$ is locally Cartesian closed. By {prf:ref}`thm-slice-of-presheaves` its slice category over $P$ is equivalent to the category of presheaves on the category of elements of $P$, which is Cartesian closed by
   {prf:ref}`thm-presheaf-exponentials`.
1. The category of small categories is Cartesian closed, but it is not locally Cartesian closed. For $n\geq0$ let $[n]$ be the ordered set $\{0<1<\dots<n\}$, regarded as a category. The category $[2]$ is the pushout of $\{0<1\}$ and $\{1<2\}$ over $\{1\}$. The pullbacks of these
   categories along the functor $[1]\to[2]$ with the values $0$ and $2$ are $\{0\}$, $\{1\}$, and the empty category. Their pushout is the discrete category with two objects and not $[1]$. So this colimit is not universal, and {prf:ref}`prop-locally-cartesian-closed-colimits` does
   not hold for this category.
:::

% history

The description of exponentiable objects by objects of sections, and the characterisation of locally Cartesian closed categories by right adjoints of pullback functors, are given on this page as in the book of Johnstone (Lemma A1.5.2 and Corollary A1.5.3 of {cite}`Johnstone2002Vol1`).
Johnstone requires that a locally Cartesian closed category has a terminal object. The book derives from the preservation of colimits that a locally Cartesian closed category with coequalisers is regular (Lemma A1.5.13 of {cite}`Johnstone2002Vol1`), and it notes that the category of small
categories is not locally Cartesian closed (Section A1.5, p. 48 of {cite}`Johnstone2002Vol1`).

% formalisation-note

In Mathlib, exponentiable morphisms and objects of sections are treated by Sina Hazratpour in the folder `Mathlib/CategoryTheory/LocallyCartesianClosed`. There, pullbacks along a morphism are given by a chosen functor. The exponentials of presheaves are constructed by
Jack McKoen in `Mathlib/CategoryTheory/Monoidal/Closed/FunctorToTypes.lean`. A class of locally Cartesian closed categories is not defined there at the commit used here, and the links do not cover {prf:ref}`thm-locally-cartesian-closed`.
