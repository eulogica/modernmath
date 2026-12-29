(sec-group-objects)=
# Group objects and ring objects

A group object in a category with finite products is an object with a multiplication, a unit, and an inverse that satisfy the axioms of a group, written as equations between morphisms. The group objects in the category of topological spaces are the topological groups.

By the Yoneda lemma a structure of a group object on an object is the same thing as a natural structure of a group on the sets of morphisms to it. So the elementary properties of groups hold for group objects, and they can be proved by calculations with elements. The same method applies to monoids, rings, actions, and normal subgroups.

This page contains the following statements.

* {prf:ref}`def-group-object` introduces group objects, and {prf:ref}`thm-group-objects-and-representable-functors` describes them by representable functors.
* {prf:ref}`prop-group-objects-basic` contains criteria for commutativity, functors, and limits.
* {prf:ref}`prop-actions-of-group-objects` is about actions, and {prf:ref}`thm-normal-subgroup-objects` about normal subgroups, which are introduced in {prf:ref}`def-normal-subgroup-object`.
* {prf:ref}`def-ring-object` introduces ring objects, and {prf:ref}`prop-ring-objects` and {prf:ref}`rem-representable-functors-to-rings` describe them by representable functors.
* {prf:ref}`ex-group-objects` contains topological groups, commutative groups, Hopf monoids, and commutative Hopf algebras.

In what follows, $\mathcal C$ is a locally small category with finite products, regarded as a Cartesian monoidal category. We write $1$ for the terminal object, $X\times Y$ for the product with the projections $p$ and $q$, and $(f,g)\colon X\to Y\times Z$ for the morphism with the components $f$ and $g$. The unique morphism $X\to1$ is denoted by $!$.

## Group objects and the Yoneda lemma

:::{prf:definition} Group object
:label: def-group-object

A *group object* of $\mathcal C$ is a monoid $(G,\mu,\eta)$ in $\mathcal C$ with a morphism $\iota\colon G\to G$, the *inverse*, such that

$$
\mu\,(\iota,1_G)=\eta\,{!}=\mu\,(1_G,\iota)\colon G\to G.
$$

A *homomorphism* of group objects is a homomorphism of monoids. The category of group objects is denoted by $\mathrm{Grp}(\mathcal C)$. A group object is *commutative* if the monoid is commutative, that is, if $\mu\,(q,p)=\mu$. For morphisms $x,y\colon X\to G$ we write $x\cdot y=\mu\,(x,y)$ and $e=\eta\,{!}\colon X\to G$.
:::

:::{prf:theorem} Group objects and representable functors
:label: thm-group-objects-and-representable-functors

Let $G$ be an object of $\mathcal C$.

1. The structures $(\mu,\eta)$ of a monoid on $G$ correspond to the families of structures of a monoid on the sets $\mathcal C(X,G)$ for which all maps $\mathcal C(u,G)\colon\mathcal C(Y,G)\to\mathcal C(X,G)$ with $u\colon X\to Y$ are homomorphisms. The monoid $G$ belongs to the family of the multiplications $(x,y)\mapsto\mu\,(x,y)$ with the units $\eta\,{!}$.
1. The monoid $G$ is commutative if and only if all monoids $\mathcal C(X,G)$ are commutative. It has an inverse $\iota$ that makes it a group object if and only if all monoids $\mathcal C(X,G)$ are groups. Then $\iota$ is unique, and $\iota x$ is the inverse of $x$ in $\mathcal C(X,G)$.
1. A morphism $f\colon G\to H$ between monoids is a homomorphism if and only if all maps $\mathcal C(X,G)\to\mathcal C(X,H)$ with $x\mapsto fx$ are homomorphisms.
1. The assignment $G\mapsto\mathcal C(-,G)$ defines fully faithful functors from $\mathrm{Mon}(\mathcal C)$ to the category of functors from $\mathcal C^{\mathrm{op}}$ to the category of monoids and from $\mathrm{Grp}(\mathcal C)$ to the category of functors from $\mathcal C^{\mathrm{op}}$ to the category of groups. A functor to monoids or groups is isomorphic to one in the image if and only if the underlying functor $\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ is representable.

:::

:::{prf:proof}
(1) Let $(\mu,\eta)$ be a structure of a monoid. The functor $\mathcal C(X,-)\colon\mathcal C\to\mathbf{Set}$ preserves finite products, and the maps $\mathcal C(u,-)$ are natural transformations between such functors. So by {prf:ref}`thm-functors-of-cartesian-monoidal-categories` and {prf:ref}`thm-monoidal-functors-preserve-monoids` the sets $\mathcal C(X,G)$ are monoids with the stated operations, and the maps $\mathcal C(u,G)$ are homomorphisms.

Conversely, let a family of structures be given. Let $\mu=p\cdot q$ in $\mathcal C(G\times G,G)$, and let $\eta$ be the unit of $\mathcal C(1,G)$. Since the maps $\mathcal C(u,G)$ are homomorphisms, $\mu\,(x,y)=(p\cdot q)(x,y)=x\cdot y$ for all $x,y\in\mathcal C(X,G)$, and $\eta\,{!}$ is the unit of $\mathcal C(X,G)$. The axioms of a monoid for $(\mu,\eta)$ are equations between morphisms from $G\times G\times G$ and from $G$ to $G$, and they hold because $\mathcal C(G\times G\times G,G)$ and $\mathcal C(G,G)$ are monoids. The two constructions are inverse to each other, since $\mu\,(p,q)=\mu$.

(2) We have $\mu\,(q,p)=q\cdot p$ and $\mu=p\cdot q$. So $G$ is commutative if $\mathcal C(G\times G,G)$ is, and if $q\cdot p=p\cdot q$, then composition with $(x,y)$ gives $y\cdot x=x\cdot y$ for all $x$ and $y$. If $\iota$ is an inverse, then composition of the equations in {prf:ref}`def-group-object` with $x$ gives $\iota x\cdot x=e=x\cdot\iota x$. Conversely, if all $\mathcal C(X,G)$ are groups, then the inverse $\iota$ of $1_G$ in $\mathcal C(G,G)$ satisfies the equations. The inverse of $1_G$ is unique.

(3) If $f$ is a homomorphism, then $f\,\mu\,(x,y)=\mu\,(fx,fy)$ and $f\,\eta\,{!}=\eta\,{!}$. For the converse we take $x=p$ and $y=q$ in $\mathcal C(G\times G,G)$, and the unit of $\mathcal C(1,G)$.

(4) By the Yoneda lemma every natural transformation $\mathcal C(-,G)\Rightarrow\mathcal C(-,H)$ is composition with a unique morphism $f$, and by (3) it consists of homomorphisms if and only if $f$ is a homomorphism. If $F$ is a functor to monoids and $\mathcal C(-,G)\cong F$ is an isomorphism of functors to $\mathbf{Set}$, then the structures of monoids on the sets $F(X)$ give such structures on the sets $\mathcal C(X,G)$, and by (1) and (2) they come from a monoid or a group object $G$.
:::

:::{prf:proposition} Properties of group objects
:label: prop-group-objects-basic

1. We have $\iota^2=1_G$ and $\iota\eta=\eta$ for every group object $G$, and $f\iota=\iota f$ for every homomorphism $f$ of group objects.
1. For a group object $G$ the following conditions are equivalent: $G$ is commutative; $\iota\colon G\to G$ is a homomorphism; the *commutator* $p\cdot q\cdot\iota p\cdot\iota q\colon G\times G\to G$ is equal to $e$; the *conjugation* $p\cdot q\cdot\iota p\colon G\times G\to G$ is equal to $q$.
1. Let $\mathcal D$ be a category with finite products. A functor $F\colon\mathcal C\to\mathcal D$ that preserves finite products sends group objects to group objects and defines a functor $\mathrm{Grp}(\mathcal C)\to\mathrm{Grp}(\mathcal D)$. It sends commutative group objects to commutative group objects.
1. The forgetful functor $\mathrm{Grp}(\mathcal C)\to\mathcal C$ creates all limits, and $1$ is both an initial and a terminal object of $\mathrm{Grp}(\mathcal C)$. For every small category $\mathcal J$ we have $\mathrm{Grp}(\mathcal C^{\mathcal J})\cong\mathrm{Grp}(\mathcal C)^{\mathcal J}$.
1. The monoids in the Cartesian monoidal category $\mathrm{Grp}(\mathcal C)$ are the commutative group objects of $\mathcal C$, with the same multiplication.

:::

:::{prf:proof}
(1) and (2) By {prf:ref}`thm-group-objects-and-representable-functors` we can verify the equations in the groups $\mathcal C(X,G)$. There they are elementary properties of groups. For example, the map $x\mapsto x^{-1}$ of a group is a homomorphism if and only if the group is commutative.

(3) By {prf:ref}`thm-functors-of-cartesian-monoidal-categories`(2) the functor is braided and strong monoidal, so it sends monoids to monoids and commutative monoids to commutative monoids. The equations for $\iota$ are preserved, because $F$ preserves the morphisms $(\iota,1_G)$ and $(1_G,\iota)$ up to the comparison isomorphisms.

(4) By {prf:ref}`thm-limits-of-monoid-objects` the forgetful functor $\mathrm{Mon}(\mathcal C)\to\mathcal C$ creates limits. Let $L$ be a limit of the underlying objects of group objects $G_j$, with the structure of a monoid for which the projections are homomorphisms. Then $\mathcal C(X,L)$ is a limit of the groups $\mathcal C(X,G_j)$ in the category of monoids, so it is a group. Hence $L$ is a group object by {prf:ref}`thm-group-objects-and-representable-functors`(2). The object $1$ is terminal, and it is initial by {prf:ref}`prop-monoid-objects-basic`(3). A monoid in $\mathcal C^{\mathcal J}$ is a functor $\mathcal J\to\mathrm{Mon}(\mathcal C)$ by {prf:ref}`prop-monoids-in-functor-categories`. The inverses of its values are natural by (1), so it is a group object if and only if its values are group objects.

(5) By (4) the products in $\mathrm{Grp}(\mathcal C)$ are the products in $\mathcal C$, with the structure of a product of monoids. So the assertion follows from {prf:ref}`thm-eckmann-hilton-for-monoids`.
:::

## Actions and normal subgroups

:::{prf:proposition} Actions of group objects
:label: prop-actions-of-group-objects

Let $G$ be a monoid in $\mathcal C$, and let $X$ and $Y$ be objects.

1. The structures $a\colon G\times X\to X$ of a left $G$-module on $X$ correspond to the families of actions of the monoids $\mathcal C(T,G)$ on the sets $\mathcal C(T,X)$ that are natural in $T$, by $g\cdot x=a\,(g,x)$. If $G$ is a group object, then these are actions of groups. We say that $G$ *acts* on $X$.
1. Let $G$ act on $X$ and on $Y$. A morphism $f\colon X\to Y$ is a morphism of $G$-modules if and only if $f(g\cdot x)=g\cdot fx$ for all objects $T$ and all $g\in\mathcal C(T,G)$ and $x\in\mathcal C(T,X)$.
1. Let $G$ act on $X$ by $a$. The morphism $(a,q)\colon G\times X\to X\times X$ is an isomorphism if and only if for all objects $T$ and all $x,y\in\mathcal C(T,X)$ there is exactly one $g\in\mathcal C(T,G)$ with $g\cdot y=x$.

:::

:::{prf:proof}
(1) By the Yoneda lemma the morphisms $a$ correspond to the natural families of maps $\mathcal C(T,G)\times\mathcal C(T,X)\to\mathcal C(T,X)$. The equations of a module hold for $a$ if and only if they hold for all $T$, since they can be tested on the projections of $G\times G\times X$ and on $1_X$.

(2) The equation $fa=a\,(1_G\times f)$ holds if and only if it holds after composition with all $(g,x)\colon T\to G\times X$.

(3) By the Yoneda lemma the morphism is an isomorphism if and only if all the maps $\mathcal C(T,G)\times\mathcal C(T,X)\to\mathcal C(T,X)\times\mathcal C(T,X)$ with $(g,y)\mapsto(g\cdot y,y)$ are bijective.
:::

:::{prf:definition} Normal subgroup
:label: def-normal-subgroup-object

Let $G$ and $H$ be group objects. A homomorphism $\varphi\colon H\to G$ is the inclusion of a *normal subgroup* if it is a monomorphism of $\mathcal C$ and if there is a morphism $\psi\colon G\times H\to H$ with

$$
\varphi\,\psi=p\cdot\varphi q\cdot\iota p\colon G\times H\to G.
$$

:::

:::{prf:theorem} Normal subgroups and kernels
:label: thm-normal-subgroup-objects

Let $\varphi\colon H\to G$ be a homomorphism of group objects that is a monomorphism of $\mathcal C$.

1. The homomorphism $\varphi$ is the inclusion of a normal subgroup if and only if for every object $X$ the image of $\mathcal C(X,H)\to\mathcal C(X,G)$ is a normal subgroup of the group $\mathcal C(X,G)$.
1. If $G$ is commutative, then $\varphi$ is the inclusion of a normal subgroup.
1. Let $f\colon G\to K$ be a homomorphism of group objects, and suppose that $\varphi$ is a pullback of $\eta\colon1\to K$ along $f$. Then $\varphi$ is the inclusion of a normal subgroup.

:::

:::{prf:proof}
(1) If $\psi$ exists, then for $g\in\mathcal C(X,G)$ and $h\in\mathcal C(X,H)$ we have $g\cdot\varphi h\cdot g^{-1}=\varphi\,\psi\,(g,h)$, and this is an element of the image. Conversely, for $X=G\times H$ the element $p\cdot\varphi q\cdot(p)^{-1}$ belongs to the image, so it is equal to $\varphi\psi$ for a morphism $\psi$.

(2) follows from (1).

(3) An element $g\in\mathcal C(X,G)$ belongs to the image of $\mathcal C(X,H)$ if and only if $fg=e$, by the universal property of the pullback. So the image is the kernel of the homomorphism $\mathcal C(X,G)\to\mathcal C(X,K)$, and the assertion follows from (1).
:::

## Ring objects

:::{prf:definition} Ring object
:label: def-ring-object

A *ring object* of $\mathcal C$ is an object $R$ with a structure of a commutative group object, with the multiplication written as $\sigma\colon R\times R\to R$ and $x+y=\sigma\,(x,y)$, and with a structure $(\mu,\eta)$ of a monoid, written as $x\cdot y=\mu\,(x,y)$, such that

$$
r_1\cdot(r_2+r_3)=r_1\cdot r_2+r_1\cdot r_3,\qquad(r_1+r_2)\cdot r_3=r_1\cdot r_3+r_2\cdot r_3
$$

for the three projections $r_1,r_2,r_3\colon R\times R\times R\to R$. It is *commutative* if $(\mu,\eta)$ is commutative. A *homomorphism* of ring objects is a morphism that is a homomorphism for both structures.
:::

:::{prf:proposition} Ring objects and representable functors
:label: prop-ring-objects

Let $R$ be a ring object of $\mathcal C$ with the operations $\sigma$ and $\mu$. For every object $X$ the set $\mathcal C(X,R)$ is a ring with $x+y=\sigma\,(x,y)$ and $x\cdot y=\mu\,(x,y)$, and for every morphism $u\colon X\to Y$ the map $\mathcal C(u,R)\colon\mathcal C(Y,R)\to\mathcal C(X,R)$ is a homomorphism of rings. A homomorphism $f\colon R\to S$ of ring objects gives homomorphisms of rings $\mathcal C(X,R)\to\mathcal C(X,S)$ with $x\mapsto fx$. So $R\mapsto\mathcal C(-,R)$ is a functor from the category of ring objects of $\mathcal C$ to the category of functors from $\mathcal C^{\mathrm{op}}$ to the category of rings. If the ring object $R$ is commutative, then so are all rings $\mathcal C(X,R)$.
:::

:::{prf:proof}
By {prf:ref}`thm-group-objects-and-representable-functors` the two structures on $R$ give natural structures of a commutative group and of a monoid on the sets $\mathcal C(X,R)$, homomorphisms of ring objects give homomorphisms for both structures, and the monoids are commutative if $(\mu,\eta)$ is commutative. The distributive laws in {prf:ref}`def-ring-object` are the distributive laws for the elements $r_1,r_2,r_3$ of $\mathcal C(R\times R\times R,R)$. By composition with $(x,y,z)\colon X\to R\times R\times R$ they imply the distributive laws in all $\mathcal C(X,R)$.
:::

:::{prf:remark} Representable functors to rings
:label: rem-representable-functors-to-rings

{prf:ref}`thm-group-objects-and-representable-functors` also gives the converse of {prf:ref}`prop-ring-objects`. Let every set $\mathcal C(X,R)$ have a structure of a ring for which all maps $\mathcal C(u,R)$ are homomorphisms of rings. Then the additions and the multiplications come from unique structures of a commutative group object and of a monoid on $R$, and the distributive laws for the elements $r_1,r_2,r_3$ of $\mathcal C(R\times R\times R,R)$ say that $R$ is a ring object. The functor $R\mapsto\mathcal C(-,R)$ is fully faithful, and its image consists, up to isomorphism, of the functors to the category of rings for which the underlying functor $\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ is representable. If all rings $\mathcal C(X,R)$ are commutative, then $R$ is commutative.
:::

:::{prf:example} Group objects in concrete categories
:label: ex-group-objects

1. The group objects and the ring objects of the category of sets are the groups and the rings. The group objects of the category of topological spaces are the topological groups of {prf:ref}`def-topological-group`. The group objects of the category of functors $\mathcal J\to\mathbf{Set}$ are the functors from $\mathcal J$ to the category of groups.
1. By {prf:ref}`prop-group-objects-basic`(5) the group objects of the category of groups are the commutative groups.
1. By {prf:ref}`thm-comonoids-in-cartesian-categories` every object of a Cartesian monoidal category has exactly one structure of a comonoid, given by the diagonal, and all morphisms are homomorphisms of comonoids. So a bimonoid is the same thing as a monoid, and a Hopf monoid is the same thing as a group object, where the antipode is the inverse.
1. Let $k$ be a commutative ring. By {prf:ref}`thm-coproducts-of-commutative-monoids` the coproducts in the category of commutative $k$-algebras are the tensor products. So a group object in the opposite category is a commutative $k$-algebra $H$ with homomorphisms $\Delta\colon H\to H\otimes_kH$, $\epsilon\colon H\to k$, and $S\colon H\to H$ that satisfy the dual equations. This is a commutative Hopf algebra over $k$, and $\mathrm{Hom}(H,A)$ is a group for every commutative $k$-algebra $A$. For example, $H=k[t,t^{-1}]$ with $\Delta(t)=t\otimes t$ gives the group of units of $A$, and $H=k[t]$ with $\Delta(t)=t\otimes1+1\otimes t$ gives the additive group of $A$. The second algebra is also a ring object in the opposite category, which gives the ring $A$.

:::

% history

Vistoli defines a group object as an object together with a factorisation of its representable functor through the category of groups, derives the description by a multiplication, a unit, and an inverse from the Yoneda lemma, and gives examples of group schemes (Section 2.2 of {cite}`Vistoli2005`). The same section treats actions of group objects and equivariant morphisms.

% formalisation-note

In Mathlib, group objects and commutative group objects are in `Mathlib/CategoryTheory/Monoidal/Grp.lean` and `Mathlib/CategoryTheory/Monoidal/CommGrp_.lean` by Markus Himmel, and the relation with representable functors is in the folder `Mathlib/CategoryTheory/Monoidal/Cartesian` by Markus Himmel, Andrew Yang, and Joël Riou. Normal subgroups are by Thomas Browning and Christian Merten, actions by Paul Lezeau and Christian Merten, and ring objects by Joël Riou. The links do not cover the part (5) of {prf:ref}`prop-group-objects-basic`, of which Mathlib has one direction as an instance without a name. Of {prf:ref}`ex-group-objects` they cover only the groups and the commutative groups of sets.
