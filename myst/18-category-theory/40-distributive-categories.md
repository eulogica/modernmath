(sec-distributive-categories)=
# Strict initial objects and distributive categories

A distributive category is a category with finite products and finite coproducts in which products distribute over coproducts, as multiplication distributes over addition for natural numbers. For example, a pair whose second member belongs to the disjoint
union of two sets $B$ and $C$ is either a pair with second member in $B$ or a pair with second member in $C$, so the category of sets is distributive.

In the category of sets, the empty set receives no function from a nonempty set, the inclusions of $B$ and $C$ in their disjoint union are injective, and their images do not meet. These three properties of coproducts also make sense in other categories. The first two hold
in every distributive category, and the third one does not.

This page contains the following statements.

* {prf:ref}`def-strict-initial-object` introduces strict initial objects, and {prf:ref}`prop-strict-initial-object` describes their products and their relation to monomorphisms.
* {prf:ref}`def-disjoint-coproduct` introduces disjoint coproducts, and {prf:ref}`prop-monic-coprojections` says when coprojections are monomorphisms.
* {prf:ref}`def-distributive-category` introduces distributive categories, and {prf:ref}`thm-distributive-category` shows that their initial objects are strict and that their coprojections are monic.
* {prf:ref}`prop-closed-distributive` shows that Cartesian closed categories with finite coproducts are distributive.
* {prf:ref}`ex-distributive-categories` describes distributive categories that are ordered sets, and categories that are not distributive.

An empty coproduct is an initial object, and it is denoted by $0$. A terminal object is denoted by $1$. The category of topological spaces is distributive too. This follows from the results on extensive categories of
[](#sec-extensive-categories), where coproducts are required to be compatible with pullbacks.

:::{prf:definition} Strict initial object
:label: def-strict-initial-object

An initial object $0$ of a category $\mathcal C$ is *strict* if every morphism $X\to0$ of $\mathcal C$ is an isomorphism. A terminal object is *strict* if it is a strict initial object of $\mathcal C^{\mathrm{op}}$, that is, if every morphism
$1\to X$ is an isomorphism.
:::

Initial objects are isomorphic to each other. So if one of them is strict, then all initial objects are strict.

:::{prf:proposition} Properties of strict initial objects
:label: prop-strict-initial-object

Let $0$ be an initial object of a category $\mathcal C$.

1. Suppose that $0$ is strict. If there is a morphism from $X$ to $0$, then $X$ is initial.
1. Suppose that $0$ is strict. For every object $Y$ the morphism $0\to Y$ is a monomorphism. Its pullback along any morphism $f\colon X\to Y$ is $0\to X$.
1. Suppose that $0$ is strict. For every object $X$ the object $0$, with $1_0$ and $0\to X$ as projections, is a product of $0$ and $X$.
1. Conversely, suppose that for every object $X$ the product $X\times0$ exists and is an initial object. Then $0$ is strict.
:::

:::{prf:proof}
The first part holds because an object isomorphic to an initial object is initial. For the second part, let $u,v\colon T\to0$ be two morphisms. Then $T$ is initial, so $u=v$. Hence every morphism with domain $0$ is a monomorphism. Let $b\colon T\to X$ and
$c\colon T\to0$ be morphisms whose composites with $f$ and with $0\to Y$ agree. By the first part $T$ is initial. So $c$ is the only morphism $T\to0$, and its composite with $0\to X$ is $b$. This is the universal property of the pullback. For the third part, let
$c\colon T\to0$ and $b\colon T\to X$ be morphisms. Again $T$ is initial, so $c$ is the only morphism $T\to0$, and its composite with $0\to X$ is $b$.

For the fourth part, let $f\colon X\to0$ be a morphism, and let $p\colon X\times0\to X$ be the projection. Let $s\colon X\to X\times0$ be the morphism with components $1_X$ and $f$. Then $ps=1_X$, and $sp$ is an endomorphism of an initial object, so
$sp=1$. So $X$ is isomorphic to $X\times0$ and is initial. A morphism between two initial objects is an isomorphism.
:::

:::{prf:definition} Disjoint coproducts
:label: def-disjoint-coproduct

Let $(X_i)_{i\in I}$ be a family of objects of a category $\mathcal C$ with a coproduct $X$ and coprojections $s_i\colon X_i\to X$. The coproduct is *disjoint* if every $s_i$ is a monomorphism and if, for $i\neq j$, the pullback of $s_i$ and $s_j$ exists
and is an initial object of $\mathcal C$.
:::

This property does not depend on the choice of the coproduct. If the coproduct is disjoint and two morphisms $f\colon T\to X_i$ and $g\colon T\to X_j$ with $i\neq j$ satisfy $s_if=s_jg$, then there is a morphism from $T$ to an initial object. If the initial object is
strict, then $T$ is initial.

:::{prf:proposition} Monic coprojections
:label: prop-monic-coprojections

Let $\mathcal C$ be a category.

1. If $\mathcal C$ has an object that is initial and terminal, then the coprojections of every coproduct in $\mathcal C$ are split monomorphisms.
1. Suppose that the coprojections of every coproduct of two objects of $\mathcal C$ are monomorphisms. Let $(X_i)_{i\in I}$ be a family of objects, let $J$ be a subset of $I$, and suppose that the subfamilies indexed by $I$, $J$, and
   $I\setminus J$ have coproducts. Then the canonical morphism $\coprod_{j\in J}X_j\to\coprod_{i\in I}X_i$ is a monomorphism.
1. Suppose that $0$ is an initial object of $\mathcal C$ and that coproducts of two objects of $\mathcal C$, if they exist, are disjoint. Then $0\to Y$ is a monomorphism for every object $Y$.
:::

:::{prf:proof}
For the first part, let $X$ be a coproduct of a family $(X_i)_{i\in I}$ with coprojections $s_i$, let $0$ be an object that is initial and terminal, and fix $i\in I$. For $j\neq i$ let $r_j$ be the composite $X_j\to0\to X_i$, and put $r_i=1_{X_i}$. These
morphisms define a morphism $r\colon X\to X_i$ with $rs_i=1_{X_i}$.

For the second part, the object $\coprod_{i\in I}X_i$ is a coproduct of $\coprod_{j\in J}X_j$ and $\coprod_{i\in I\setminus J}X_i$, since a morphism from it is the same as a pair of morphisms from these two objects. The canonical morphism is one of the two
coprojections. For the third part, the object $Y$ with the morphisms $0\to Y$ and $1_Y$ is a coproduct of $0$ and $Y$. So $0\to Y$ is a coprojection of a disjoint coproduct.
:::

:::{prf:definition} Distributive category
:label: def-distributive-category

Let $\mathcal C$ be a category with finite products and finite coproducts. It is *distributive* if for all objects $A$, $B$, and $C$ the canonical morphism

$$
\delta_{A,B,C}\colon(A\times B)+(A\times C)\longrightarrow A\times(B+C)
$$

is an isomorphism. Its components are $1_A\times i$ and $1_A\times j$, where $i\colon B\to B+C$ and $j\colon C\to B+C$ are the coprojections.

More generally, a monoidal category in which any two objects have a coproduct is *left distributive* if for all $A$, $B$, and $C$ the canonical morphism $(A\otimes B)+(A\otimes C)\to A\otimes(B+C)$ is an isomorphism, *right distributive* if the canonical
morphism $(B\otimes A)+(C\otimes A)\to(B+C)\otimes A$ is an isomorphism, and *distributive* if it has both properties.
:::

A category with finite products and finite coproducts is monoidal with $\otimes=\times$. Since $A\times B\cong B\times A$, all three notions of the second part then agree with the first one. The morphism $\delta_{A,B,C}$ is an isomorphism if and only if $A\times(B+C)$ is a coproduct of
$A\times B$ and $A\times C$ with the coprojections $1_A\times i$ and $1_A\times j$.

:::{prf:theorem} Initial objects and coprojections of a distributive category
:label: thm-distributive-category

Let $\mathcal C$ be a distributive category.

1. For every object $A$ the product $A\times0$ is an initial object.
1. The initial object $0$ is strict.
1. The coprojections of every finite coproduct are monomorphisms.
:::

:::{prf:proof}
The two coprojections $0\to0+0$ are equal, because $0$ is initial. So the morphisms $1_A\times i$ and $1_A\times j$ from $A\times0$ to $A\times(0+0)$ are equal. Since $\mathcal C$ is distributive, these are the coprojections of a coproduct of $A\times0$ with itself. Let
$u,v\colon A\times0\to Y$ be two morphisms, and let $w$ be the morphism from this coproduct with components $u$ and $v$. Then $u=w(1_A\times i)=w(1_A\times j)=v$. There is a morphism $A\times0\to0\to Y$. So $A\times0$ is initial. By
{prf:ref}`prop-strict-initial-object` the object $0$ is strict.

For the third part, let $i\colon A\to A+B$ be a coprojection. Let $r\colon A\times(A+B)\to A$ be the morphism whose composite with $1_A\times i\colon A\times A\to A\times(A+B)$ is the second projection $q\colon A\times A\to A$, and whose composite with
$1_A\times j\colon A\times B\to A\times(A+B)$ is the first projection. It exists because $\mathcal C$ is distributive. Let $u,v\colon T\to A$ be morphisms with $iu=iv$. Then

$$
u=q(u,u)=r(1_A\times i)(u,u)=r(u,iu)=r(u,iv)=r(1_A\times i)(u,v)=q(u,v)=v .
$$

So $i$ is a monomorphism, and the same holds for $j$ because $A+B$ is also a coproduct of $B$ and $A$. The coprojections of a finite coproduct are monomorphisms by {prf:ref}`prop-monic-coprojections`, applied to subfamilies with one member.
:::

:::{prf:proposition} Closed categories are distributive
:label: prop-closed-distributive

1. Let $\mathcal C$ be a monoidal category in which any two objects have a coproduct. If the functor $A\otimes{-}$ has a right adjoint for every object $A$, then $\mathcal C$ is left distributive. If ${-}\otimes A$ has a right adjoint for every $A$, then
   $\mathcal C$ is right distributive.
1. A Cartesian closed category with finite coproducts is distributive.
1. An initial object of a Cartesian closed category is strict, and its morphisms to other objects are monomorphisms.
:::

:::{prf:proof}
A functor with a right adjoint preserves colimits by {prf:ref}`thm-adjoints-preserve-limits`. So $A\otimes(B+C)$, with the images of the two coprojections, is a coproduct of $A\otimes B$ and $A\otimes C$. This is the first part, and the argument for
${-}\otimes A$ is the same. The second part is a special case. For the third part, let $0$ be an initial object. For every object $X$ the product $0\times X$ is initial by {prf:ref}`prop-cartesian-closed-categories`, and it is isomorphic to $X\times0$. So
the statement follows from {prf:ref}`prop-strict-initial-object`.
:::

:::{prf:example} Ordered sets, and categories that are not distributive
:label: ex-distributive-categories

1. A partially ordered set $L$ is a category with one morphism $a\to b$ if $a\leq b$. Products are greatest lower bounds, and coproducts are least upper bounds. So $L$ has finite products and finite coproducts if and only if it is a lattice with a smallest and
   a largest element, and it is distributive as a category if and only if $a\wedge(b\vee c)=(a\wedge b)\vee(a\wedge c)$ for all elements. The coproduct $a\vee b$ is disjoint if and only if $a\wedge b$ is the smallest element. So coproducts in a
   distributive category need not be disjoint.
1. Suppose that a distributive category has a morphism $1\to0$. Then every object has a morphism to $0$, so all objects are isomorphic to $0$. It follows that the categories of groups, of abelian groups, and of pointed sets are not distributive, although they have
   finite products and finite coproducts, and their coprojections are monomorphisms by {prf:ref}`prop-monic-coprojections`.
1. In the category of commutative rings with a unit, the zero ring is a strict terminal object. Indeed, a ring $R$ with a homomorphism $0\to R$ satisfies $1=0$. The dual of this category has a strict initial object.
1. The category of sets is Cartesian closed, so it is distributive. The same holds for the category of small categories.
:::

% history

Lack defines distributive categories by the condition of {prf:ref}`def-distributive-category` and refers to the papers of Carboni, Lack, and Walters and of Cockett for their theory (Introduction of {cite}`Lack2012`). The article credits Cockett with the
observation that $A\times0$ is initial, and Carboni, Lack, and Walters with the result that initial objects are strict (Introduction and Section 1 of {cite}`Lack2012`). It shows that a natural isomorphism between $(A\times B)+(A\times C)$ and $A\times(B+C)$ makes the category distributive even if the isomorphism is not assumed to be the canonical
one (Theorem 4 of {cite}`Lack2012`).

Strict initial objects and disjoint coproducts are treated by Johnstone for coherent categories (Section A1.4 of {cite}`Johnstone2002Vol1`), and strict initial objects of Cartesian closed categories in (Lemma A1.5.12 of {cite}`Johnstone2002Vol1`). Mac Lane
and Moerdijk prove that the initial object of a topos is strict (Proposition IV.7.4 and Corollary IV.7.5 of {cite}`MacLaneMoerdijk1992`).

% formalisation-note

In Mathlib, strict initial objects are treated by Bhavik Mehta in `Mathlib/CategoryTheory/Limits/Shapes/StrictInitial.lean`, disjoint coproducts by Bhavik Mehta and Christian Merten in
`Mathlib/CategoryTheory/Limits/Shapes/DisjointCoproduct.lean`, and monic coprojections by Joël Riou in `Mathlib/CategoryTheory/Limits/MonoCoprod.lean`. Distributive categories are treated by Sina Hazratpour in the folder
`Mathlib/CategoryTheory/Distributive`.
