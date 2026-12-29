(sec-projective-objects)=
# Projective and injective objects

An object of a category is projective if morphisms from it lift along epimorphisms, and injective if morphisms to it extend along monomorphisms. This page treats these notions in an arbitrary category and compares them with the usual conditions in abelian categories. It also describes the epimorphisms with an injective kernel, which are the morphisms with the right lifting property with respect to all monomorphisms.

This page contains the following statements.

* {prf:ref}`def-projective-object` introduces projective and injective objects in arbitrary categories.
* {prf:ref}`thm-characterisations-of-projective-objects` and {prf:ref}`thm-projective-objects-in-abelian-categories` give equivalent conditions.
* {prf:ref}`prop-closure-properties-of-projective-objects` is about retracts and coproducts, and {prf:ref}`thm-projective-objects-and-adjoint-functors` is about adjoint functors.
* {prf:ref}`thm-epimorphisms-with-injective-kernel` characterises the epimorphisms with an injective kernel.
* {prf:ref}`def-internally-projective-object` and {prf:ref}`prop-internally-projective-objects` treat internally projective objects of closed monoidal categories.
* {prf:ref}`ex-projective-objects` contains examples.

## Projective objects in a category

:::{prf:definition} Projective and injective objects of a category
:label: def-projective-object

Let $\mathcal C$ be a category. An object $P$ of $\mathcal C$ is *projective* if for every epimorphism $e\colon E\to X$ and every morphism $f\colon P\to X$ there is a morphism $g\colon P\to E$ with $eg=f$. The category $\mathcal C$ has *enough projectives* if for every object $X$ there is an epimorphism $P\to X$ with a projective object $P$.

An object $I$ of $\mathcal C$ is *injective* if it is a projective object of $\mathcal C^{\mathrm{op}}$. This means that for every monomorphism $m\colon A\to B$ and every morphism $f\colon A\to I$ there is a morphism $g\colon B\to I$ with $gm=f$. The category $\mathcal C$ has *enough injectives* if $\mathcal C^{\mathrm{op}}$ has enough projectives.
:::

In an abelian category these notions agree with those of {prf:ref}`def-projective-injective`, by {prf:ref}`thm-projective-objects-in-abelian-categories`. In a quasi-abelian category, or in an exact category, one uses only the epimorphisms that are cokernels of admissible monomorphisms, and so the two notions can be different.

:::{prf:theorem} Characterisations of projective objects
:label: thm-characterisations-of-projective-objects

Let $P$ be an object of a category $\mathcal C$.

1. The object $P$ is projective if and only if the functor $\mathcal C(P,-)\colon\mathcal C\to\mathbf{Set}$ maps epimorphisms to surjective maps.
1. If $\mathcal C$ has an initial object $0$, then $P$ is projective if and only if the morphism $0\to P$ has the left lifting property with respect to all epimorphisms. That is, for every epimorphism $e\colon E\to X$ and all morphisms $u\colon0\to E$ and $f\colon P\to X$ there is a morphism $g\colon P\to E$ with $eg=f$ whose restriction to $0$ is $u$.
1. If $P$ is projective, then every epimorphism $e\colon E\to P$ is split, that is, it has a right inverse. The converse holds if $\mathcal C$ has enough projectives. It also holds if $\mathcal C$ has pullbacks and every pullback of an epimorphism is an epimorphism.

:::

:::{prf:proof}
(1) This is the definition. (2) There is only one morphism from $0$ to $E$, and so the condition on the restriction to $0$ is always satisfied.

(3) If $P$ is projective, then the identity of $P$ lifts along $e$. Conversely, suppose that every epimorphism to $P$ is split. If there is an epimorphism $Q\to P$ with a projective object $Q$, then $P$ is a retract of $Q$, and so $P$ is projective by {prf:ref}`prop-closure-properties-of-projective-objects`(1). In the other case, let $e\colon E\to X$ be an epimorphism and let $f\colon P\to X$ be a morphism. The projection $E\times_XP\to P$ is an epimorphism, and so it has a right inverse. The composite of this right inverse with the projection $E\times_XP\to E$ is a morphism $g$ with $eg=f$.
:::

:::{prf:theorem} Projective objects in abelian categories
:label: thm-projective-objects-in-abelian-categories

Let $\mathcal A$ be an abelian category. For an object $P$ of $\mathcal A$ the following conditions are equivalent.

1. The object $P$ is projective.
1. The functor $\mathcal A(P,-)\colon\mathcal A\to\mathbf{Ab}$ is exact.
1. The functor $\mathcal A(P,-)\colon\mathcal A\to\mathbf{Ab}$ preserves finite colimits.
1. Every short exact sequence $0\to A\to B\to P\to0$ splits.

Dually, an object $I$ is injective if and only if $\mathcal A(-,I)$ is an exact functor $\mathcal A^{\mathrm{op}}\to\mathbf{Ab}$, and if and only if every short exact sequence $0\to I\to B\to C\to0$ splits.
:::

:::{prf:proof}
The functor $\mathcal A(P,-)$ is left exact by {prf:ref}`prop-representables-preserve-limits`. So it is exact if and only if it maps epimorphisms to surjective maps, and (1) and (2) are equivalent by {prf:ref}`thm-characterisations-of-projective-objects`(1). An additive functor preserves finite direct sums. So it preserves finite colimits if and only if it preserves cokernels, by the dual of {prf:ref}`thm-limits-products-equalisers`. A left exact additive functor that preserves cokernels is exact, and an exact functor preserves cokernels. So (2) and (3) are equivalent. By {prf:ref}`thm-abelian-properties` pullbacks of epimorphisms in $\mathcal A$ are epimorphisms, and every epimorphism is the cokernel of its kernel. So (1) and (4) are equivalent by {prf:ref}`thm-characterisations-of-projective-objects`(3).
:::

The groups $\mathrm{Ext}^n$ give a further characterisation. The object $P$ is projective if and only if $\mathrm{Ext}^1(P,B)=0$ for all objects $B$ ({prf:ref}`thm-projective-objects-and-ext`).

:::{prf:proposition} Retracts and coproducts
:label: prop-closure-properties-of-projective-objects

Let $\mathcal C$ be a category.

1. A retract of a projective object is projective. In particular, projectivity is invariant under isomorphisms.
1. A coproduct of a family of projective objects is projective, if it exists. An initial object is projective.
1. If $\mathcal C$ has zero morphisms, then a coproduct $\coprod_iP_i$ is projective if and only if all $P_i$ are projective.
1. Let $\mathcal P$ be a class of projective objects such that for every object $X$ there is an epimorphism $P\to X$ with $P\in\mathcal P$. Then an object is projective if and only if it is a retract of an object of $\mathcal P$.

:::

:::{prf:proof}
(1) Let $s\colon P\to Q$ and $r\colon Q\to P$ be morphisms with $rs=1$, and let $Q$ be projective. For an epimorphism $e\colon E\to X$ and a morphism $f\colon P\to X$ there is a morphism $h\colon Q\to E$ with $eh=fr$, and $ehs=frs=f$.

(2) Lifts of the components of a morphism $\coprod_iP_i\to X$ are the components of a lift. For the empty family this is the statement on initial objects.

(3) The object $P_i$ is a retract of the coproduct, by the inclusion and the morphism that is the identity on $P_i$ and zero on the other summands. So the statement follows from (1) and (2).

(4) If $P$ is projective and $P'\to P$ is an epimorphism with $P'\in\mathcal P$, then a lift of the identity of $P$ shows that $P$ is a retract of $P'$. The converse is (1).
:::

:::{prf:theorem} Projective objects and adjoint functors
:label: thm-projective-objects-and-adjoint-functors

Let $F\colon\mathcal C\to\mathcal D$ be a functor with a right adjoint $G\colon\mathcal D\to\mathcal C$.

1. If $G$ preserves epimorphisms, then $F$ preserves projective objects.
1. If $\mathcal C$ has enough projectives and $F$ preserves projective objects, then $G$ preserves epimorphisms.
1. If $F$ is fully faithful and $F(P)$ is projective, then $P$ is projective.
1. If $G$ is faithful and preserves epimorphisms, and if $\mathcal C$ has enough projectives, then $\mathcal D$ has enough projectives. The projective objects of $\mathcal D$ are the retracts of the objects $F(P)$ with projective objects $P$ of $\mathcal C$.

In particular, an equivalence of categories preserves and reflects projective objects, and it preserves the property to have enough projectives.
:::

:::{prf:proof}
(1) Let $P$ be a projective object of $\mathcal C$, let $e\colon E\to X$ be an epimorphism of $\mathcal D$, and let $f\colon F(P)\to X$ be a morphism. The corresponding morphism $P\to G(X)$ lifts along the epimorphism $G(e)$ to a morphism $P\to G(E)$. The corresponding morphism $F(P)\to E$ is a lift of $f$.

(2) Let $e\colon E\to X$ be an epimorphism of $\mathcal D$, and let $p\colon P\to G(X)$ be an epimorphism with a projective object $P$. The corresponding morphism $F(P)\to X$ lifts along $e$, because $F(P)$ is projective. So there is a morphism $q\colon P\to G(E)$ with $G(e)q=p$. As $p$ is an epimorphism, so is $G(e)$.

(3) The functor $F$ preserves epimorphisms, because it is a left adjoint. Let $e\colon E\to X$ be an epimorphism of $\mathcal C$, and let $f\colon P\to X$ be a morphism. There is a morphism $h\colon F(P)\to F(E)$ with $F(e)h=F(f)$. We have $h=F(g)$ for a morphism $g\colon P\to E$, and $eg=f$.

(4) Let $Y$ be an object of $\mathcal D$, and let $p\colon P\to G(Y)$ be an epimorphism with a projective object $P$. The counit $FG(Y)\to Y$ is an epimorphism, because $G$ is faithful. So the composite $F(P)\to FG(Y)\to Y$ is an epimorphism. The object $F(P)$ is projective by (1). The second statement follows from {prf:ref}`prop-closure-properties-of-projective-objects`(4).

An equivalence is a left adjoint of its quasi-inverse, and both functors are fully faithful and preserve epimorphisms.
:::

Dually, let $G$ be a functor with a left adjoint $F$. If $F$ preserves monomorphisms, then $G$ preserves injective objects. For abelian categories the assumption is satisfied if $F$ is exact.

## Epimorphisms with an injective kernel

:::{prf:theorem} Epimorphisms with an injective kernel
:label: thm-epimorphisms-with-injective-kernel

Let $\mathcal A$ be an abelian category. For a morphism $p\colon X\to Y$ of $\mathcal A$ the following conditions are equivalent.

1. The morphism $p$ is an epimorphism, and its kernel is injective.
1. There are an injective object $I$ and an isomorphism $X\cong I\oplus Y$ that identifies $p$ with the projection.
1. The morphism $p$ has the right lifting property with respect to all monomorphisms. That is, for every monomorphism $i\colon A\to B$ and all morphisms $u\colon A\to X$ and $v\colon B\to Y$ with $pu=vi$ there is a morphism $w\colon B\to X$ with $wi=u$ and $pw=v$.

The class $\mathcal R$ of these morphisms contains all isomorphisms, and it is closed under composition, retracts, and pullbacks. If $\mathcal A$ has enough injectives, then every morphism of $\mathcal A$ is the composite of a monomorphism and a morphism of $\mathcal R$.
:::

:::{prf:proof}
(1) implies (2) by {prf:ref}`thm-projective-objects-in-abelian-categories`, since the sequence $0\to\ker p\to X\to Y\to0$ splits.

(2) implies (3). The component of $u$ in $I$ extends along $i$ to a morphism $B\to I$. With the component $v$ in $Y$ this gives a morphism $w$ with the required properties.

(3) implies (1). For the monomorphism $0\to Y$ and $v=1_Y$ we obtain a right inverse of $p$, and so $p$ is an epimorphism. Let $K$ be the kernel of $p$. Let $i\colon A\to B$ be a monomorphism and $u\colon A\to K$ a morphism. For the composite $A\to K\to X$ and $v=0$ there is a morphism $w\colon B\to X$ with $pw=0$ that extends it. So $w$ factors through $K$ and extends $u$. Hence $K$ is injective.

The closure properties hold for every class that is defined by a right lifting property. For example, let $p\colon X\to Y$ and $q\colon Y\to Z$ be in $\mathcal R$, and let $qpu=vi$. There is a morphism $w'\colon B\to Y$ with $w'i=pu$ and $qw'=v$, and then a morphism $w\colon B\to X$ with $wi=u$ and $pw=w'$. For a retract $p'$ of $p$ one composes a lift for $p$ with the retraction, and for a pullback of $p$ a lift is given by its two components.

Let $f\colon X\to Y$ be a morphism, and let $j\colon X\to I$ be a monomorphism with an injective object $I$. The morphism $X\to I\oplus Y$ with the components $j$ and $f$ is a monomorphism, and its composite with the projection $I\oplus Y\to Y$ is $f$.
:::

So an object $I$ of $\mathcal A$ is injective if and only if the morphism $I\to0$ has the right lifting property with respect to all monomorphisms. The monomorphisms are the morphisms with the left lifting property with respect to $\mathcal R$ if $\mathcal A$ has enough injectives. Indeed, for such a morphism $A\to B$ a monomorphism $A\to I$ to an injective object extends to $B$. {prf:ref}`thm-lifting-properties-of-morphisms-of-complexes` contains a similar statement for complexes.

## Internally projective objects

:::{prf:definition} Internally projective object
:label: def-internally-projective-object

Let $\mathcal C$ be a closed monoidal category with the internal hom $[-,-]$. An object $P$ of $\mathcal C$ is *internally projective* if the functor $[P,-]\colon\mathcal C\to\mathcal C$ preserves epimorphisms.
:::

:::{prf:proposition} Properties of internally projective objects
:label: prop-internally-projective-objects

Let $\mathcal C$ be a closed monoidal category with the unit object $1$.

1. The object $1$ is internally projective, and a retract of an internally projective object is internally projective. If $P$ and $Q$ are internally projective, then so is $P\otimes Q$.
1. If $P$ is internally projective and $Q$ is projective, then $Q\otimes P$ is projective. Conversely, suppose that $\mathcal C$ has enough projectives and that $Q\otimes P$ is projective for every projective object $Q$. Then $P$ is internally projective.
1. If $1$ is projective, then every internally projective object is projective. If moreover $\mathcal C$ has enough projectives and tensor products of projective objects are projective, then an object is internally projective if and only if it is projective.

:::

:::{prf:proof}
(1) The functor $[1,-]$ is isomorphic to the identity functor, and $[P\otimes Q,-]\cong[P,[Q,-]]$ by {prf:ref}`prop-internal-hom-basic`. If $P'$ is a retract of $P$, then $[P',e]$ is a retract of $[P,e]$ for every morphism $e$, and a retract of an epimorphism is an epimorphism.

(2) The functor $-\otimes P$ is a left adjoint of $[P,-]$. So the statements are {prf:ref}`thm-projective-objects-and-adjoint-functors`(1) and (2).

(3) If $1$ is projective and $P$ is internally projective, then $P\cong1\otimes P$ is projective by (2). The second statement also follows from (2).
:::

:::{prf:example} Projective and injective objects
:label: ex-projective-objects

1. By the axiom of choice every set is projective in $\mathbf{Set}$. The injective objects of $\mathbf{Set}$ are the nonempty sets. The empty set is not injective, because the identity of $\emptyset$ does not extend to a map from a nonempty set to $\emptyset$.
1. Let $R$ be a ring. The forgetful functor from left $R$-modules to sets is faithful, it preserves epimorphisms, and its left adjoint maps a set to the free module with this basis. By {prf:ref}`thm-projective-objects-and-adjoint-functors`(4) the projective modules are the retracts, that is, the direct summands, of the free modules. For a commutative ring $R$ the tensor product of projective modules is projective, and so the internally projective modules are the projective modules.
1. Let $\mathcal A$ be the category of finite abelian groups. It has no nonzero projective object and no nonzero injective object. Suppose that $P\neq0$ is projective, and let $p$ be a prime number that divides the order of $P$. There is a surjective homomorphism $f\colon P\to\mathbb Z/p$, and for every $k\ge1$ it lifts to a homomorphism $P\to\mathbb Z/p^k$. The lift is surjective, because every proper subgroup of $\mathbb Z/p^k$ is mapped to $0$ in $\mathbb Z/p$. So the order of $P$ is at least $p^k$ for all $k$, which is a contradiction. The functor $\mathrm{Hom}(-,\mathbb Q/\mathbb Z)$ is an equivalence from $\mathcal A$ to $\mathcal A^{\mathrm{op}}$, and so there is no nonzero injective object.
1. In the category of finitely generated abelian groups the free groups of finite rank are projective, and there are enough of them. The only injective object is $0$. For an injective object $I$ every homomorphism $\mathbb Z\to I$ extends along the multiplication by $n\ge1$ on $\mathbb Z$. So $I$ is divisible, and a nonzero finitely generated abelian group is not divisible, since it has a quotient $\mathbb Z/p$.
1. In the category of compact Hausdorff spaces the epimorphisms are the surjective maps. Indeed, the image of a continuous map $f\colon X\to Y$ is closed, and by Urysohn's lemma for every $y\in Y\setminus f(X)$ there is a continuous function $Y\to[0,1]$ that is $0$ on $f(X)$ and $1$ at $y$. So the projective objects are the extremally disconnected spaces ({prf:ref}`thm-gleason-projective`).

:::

% history

Freyd defines projective objects of abelian categories by the exactness of the functor $\mathcal A(P,-)$, as an example of a property of objects that comes from a property of functors (Section 3.3, p. 67 of {cite}`Freyd1964`). The equivalent lifting property is Proposition 3.31 there, and Proposition 3.32 is about direct sums. The Stacks Project states the corresponding facts, and the preservation of injective objects by a functor with an exact left adjoint (Tags 013A, 0134, and 015Z of {cite}`StacksProject`).

% formalisation-note

In Mathlib, projective and injective objects are in the directories `Mathlib/CategoryTheory/Preadditive/Projective` and `Mathlib/CategoryTheory/Preadditive/Injective`. The basic files are by Markus Himmel and Kim Morrison, and by Jujian Zhang and Kevin Buzzard. The lifting properties and the epimorphisms with an injective kernel are by Joël Riou, the preservation of projective objects by adjoint functors is by Markus Himmel, and the internally projective objects are by Dagur Asgeirsson and Jonas van der Schaaf. The links do not cover the lifting property as a sufficient condition for an epimorphism to have an injective kernel, the factorisation, and all of {prf:ref}`prop-internally-projective-objects` except the statement on retracts.
