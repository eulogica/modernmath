(sec-t-exact-functors-and-spectral-objects)=
# t-exact functors and spectral objects

A triangulated functor between categories with t-structures is t-exact if it maps the two subcategories of one t-structure to those of the other. Such a functor commutes with the truncations and induces an exact functor between the hearts. The truncations of an object form a spectral object, and every homological functor maps it to a spectral object in an abelian category. This gives spectral sequences whose terms are computed from the cohomology with values in the heart.

This page contains the following statements.

* {prf:ref}`def-t-exact-functor` introduces t-exact functors. {prf:ref}`thm-t-exact-functors-and-hearts` is about the functors that they induce on the hearts, and {prf:ref}`thm-adjoint-t-exact-functors` is about adjoint functors.
* {prf:ref}`thm-induced-t-structures` is about t-structures on triangulated subcategories.
* {prf:ref}`def-spectral-object-in-a-triangulated-category` introduces spectral objects in triangulated categories, and {prf:ref}`prop-images-of-spectral-objects` is about their images under functors.
* {prf:ref}`thm-spectral-object-of-truncations` constructs the spectral object of the truncations, and {prf:ref}`cor-spectral-sequence-of-a-t-structure` is the spectral sequence that belongs to it.
* {prf:ref}`ex-t-exact-functors` is about derived functors.

We use the notation of [](#sec-t-structures) and [](#sec-heart-of-a-t-structure).

## t-exact functors

:::{prf:definition} t-exact functor
:label: def-t-exact-functor

Let $\mathcal C$ and $\mathcal D$ be pretriangulated categories with t-structures, and let $F\colon\mathcal C\to\mathcal D$ be a triangulated functor. The functor $F$ is *left t-exact* if $F(\mathcal C^{\ge0})\subseteq\mathcal D^{\ge0}$, it is *right t-exact* if $F(\mathcal C^{\le0})\subseteq\mathcal D^{\le0}$, and it is *t-exact* if it is left and right t-exact.
:::

As $F$ commutes with shifts, a left t-exact functor maps $\mathcal C^{\ge n}$ to $\mathcal D^{\ge n}$, and a right t-exact functor maps $\mathcal C^{\le n}$ to $\mathcal D^{\le n}$, for every $n\in\mathbb Z$. Composites of left t-exact functors are left t-exact, and composites of right t-exact functors are right t-exact.

:::{prf:theorem} t-exact functors and hearts
:label: thm-t-exact-functors-and-hearts

Let $F\colon\mathcal C\to\mathcal D$ be a triangulated functor between triangulated categories with t-structures, and let ${}^{\mathrm p}F\colon\mathcal C^\heartsuit\to\mathcal D^\heartsuit$ be the functor $A\mapsto H^0(FA)$.

1. If $F$ is left t-exact, then ${}^{\mathrm p}F$ is left exact, and for $X\in\mathcal C^{\ge0}$ the arrow $H^0(X)\to X$ induces an isomorphism ${}^{\mathrm p}F(H^0(X))\cong H^0(FX)$.
1. If $F$ is right t-exact, then ${}^{\mathrm p}F$ is right exact, and for $X\in\mathcal C^{\le0}$ the arrow $X\to H^0(X)$ induces an isomorphism $H^0(FX)\cong{}^{\mathrm p}F(H^0(X))$.
1. If $F$ and $G\colon\mathcal D\to\mathcal E$ are both left t-exact or both right t-exact, then ${}^{\mathrm p}(GF)$ is naturally isomorphic to ${}^{\mathrm p}G\,{}^{\mathrm p}F$.
1. If $F$ is t-exact, then $F$ maps $\mathcal C^\heartsuit$ to $\mathcal D^\heartsuit$, and its restriction $\mathcal C^\heartsuit\to\mathcal D^\heartsuit$ is an exact functor that is isomorphic to ${}^{\mathrm p}F$. For every object $X$ of $\mathcal C$ and $n\in\mathbb Z$ there are natural isomorphisms

   $$
   \begin{gathered}
   F(\tau^{\le n}X)\cong\tau^{\le n}(FX),\qquad F(\tau^{\ge n}X)\cong\tau^{\ge n}(FX),\\
   F(H^n(X))\cong H^n(FX).
   \end{gathered}
   $$
1. Let $F$ be t-exact, and suppose that $FX=0$ implies $X=0$ for every object $X$ of $\mathcal C$. Then $X\in\mathcal C^{\le n}$ if and only if $FX\in\mathcal D^{\le n}$, and $X\in\mathcal C^{\ge n}$ if and only if $FX\in\mathcal D^{\ge n}$.

:::

:::{prf:proof}
(1) Let $0\to A\to B\to C\to0$ be an exact sequence in $\mathcal C^\heartsuit$. By {prf:ref}`thm-heart-of-a-t-structure` it is part of a distinguished triangle. Its image under $F$ is a distinguished triangle, and $H^{-1}(FC)=0$ since $FC\in\mathcal D^{\ge0}$. So $0\to H^0(FA)\to H^0(FB)\to H^0(FC)$ is exact. An additive functor with this property for all short exact sequences is left exact. For if $0\to A\to B\to C$ is exact and $C'$ is the image of $B\to C$, then the arrow ${}^{\mathrm p}F(C')\to{}^{\mathrm p}F(C)$ is a monomorphism. For $X\in\mathcal C^{\ge0}$ we have $H^0(X)\cong\tau^{\le0}X$ and a distinguished triangle $H^0(X)\to X\to\tau^{\ge1}X\to H^0(X)[1]$. As $F(\tau^{\ge1}X)\in\mathcal D^{\ge1}$, its cohomology vanishes in the degrees $-1$ and $0$, and the long exact sequence gives the isomorphism.

(2) This is dual to (1).

(3) Let $F$ and $G$ be left t-exact, and let $A\in\mathcal C^\heartsuit$. As $FA\in\mathcal D^{\ge0}$, (1) for $G$ gives ${}^{\mathrm p}G(H^0(FA))\cong H^0(GFA)$. The other case is dual.

(4) For $A\in\mathcal C^\heartsuit$ the object $FA$ belongs to $\mathcal D^\heartsuit$, and so $H^0(FA)\cong FA$. The restriction is exact by (1) and (2). The image under $F$ of the triangle of {prf:ref}`thm-truncation-functors` for $X$ is a distinguished triangle with $F(\tau^{\le n}X)\in\mathcal D^{\le n}$ and $F(\tau^{\ge n+1}X)\in\mathcal D^{\ge n+1}$. By {prf:ref}`thm-truncation-functors`(3) it is isomorphic to the triangle for $FX$. This gives the first two isomorphisms, and the third one follows.

(5) If $FX\in\mathcal D^{\le n}$, then $F(\tau^{\ge n+1}X)\cong\tau^{\ge n+1}(FX)=0$. So $\tau^{\ge n+1}X=0$ and $X\in\mathcal C^{\le n}$ by {prf:ref}`thm-orthogonality-for-t-structures`(1). The other assertion is dual.
:::

:::{prf:theorem} Adjoint functors and t-exactness
:label: thm-adjoint-t-exact-functors

Let $\mathcal C$ and $\mathcal D$ be triangulated categories with t-structures, and let $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal C$ be triangulated functors such that $F$ is left adjoint to $G$. The functor $F$ is right t-exact if and only if $G$ is left t-exact. In this case ${}^{\mathrm p}F\colon\mathcal C^\heartsuit\to\mathcal D^\heartsuit$ is left adjoint to ${}^{\mathrm p}G\colon\mathcal D^\heartsuit\to\mathcal C^\heartsuit$.
:::

:::{prf:proof}
By {prf:ref}`thm-orthogonality-for-t-structures`(1) the functor $G$ maps $\mathcal D^{\ge1}$ to $\mathcal C^{\ge1}$ if and only if $\mathcal C(X,GY)\cong\mathcal D(FX,Y)$ is zero for all $X\in\mathcal C^{\le0}$ and $Y\in\mathcal D^{\ge1}$, and this holds if and only if $F$ maps $\mathcal C^{\le0}$ to $\mathcal D^{\le0}$. In this case let $A\in\mathcal C^\heartsuit$ and $B\in\mathcal D^\heartsuit$. As $FA\in\mathcal D^{\le0}$ and $GB\in\mathcal C^{\ge0}$, we have $H^0(FA)\cong\tau^{\ge0}FA$ and $H^0(GB)\cong\tau^{\le0}GB$. So

$$
\mathcal D(H^0(FA),B)\cong\mathcal D(FA,B)\cong\mathcal C(A,GB)\cong\mathcal C(A,H^0(GB)),
$$

and these bijections are natural.
:::

:::{prf:theorem} Induced t-structures
:label: thm-induced-t-structures

Let $\mathcal S$ be a triangulated subcategory of a pretriangulated category $\mathcal C$ with a t-structure.

1. The pair $(\mathcal S\cap\mathcal C^{\le0},\mathcal S\cap\mathcal C^{\ge0})$ is a t-structure on $\mathcal S$ if and only if $\tau^{\le0}X\in\mathcal S$ for all $X\in\mathcal S$. It is called the *induced t-structure*. In this case the truncation functors of $\mathcal C$ map $\mathcal S$ to itself, their restrictions are the truncation functors of $\mathcal S$, and the inclusion $\mathcal S\to\mathcal C$ is t-exact. If $\mathcal C$ is a triangulated category, then the heart of $\mathcal S$ is $\mathcal S\cap\mathcal C^\heartsuit$.
1. If two triangulated subcategories have induced t-structures, then so does their intersection.
1. The subcategories $\mathcal C^+$, $\mathcal C^-$, and $\mathcal C^b$ have induced t-structures.

:::

:::{prf:proof}
(1) The first two axioms hold for the pair, because $\mathcal S$ is closed under shifts. If $\tau^{\le0}X\in\mathcal S$ for all $X\in\mathcal S$, then also $\tau^{\ge1}X\in\mathcal S$ by {prf:ref}`thm-triangulated-structure-of-a-subcategory`(1), and the triangle of {prf:ref}`thm-truncation-functors` gives the third axiom. Conversely, if the pair is a t-structure and $X\in\mathcal S$, then there is a distinguished triangle $A\to X\to B\to A[1]$ in $\mathcal S$ with $A\in\mathcal C^{\le0}$ and $B\in\mathcal C^{\ge1}$, and $A\cong\tau^{\le0}X$ by {prf:ref}`thm-truncation-functors`(3). The other assertions follow from the same theorem and by shifts.

(2) This follows from (1), and (3) follows from (1) and {prf:ref}`prop-bounded-objects-of-a-t-structure`.
:::

## Spectral objects

:::{prf:definition} Spectral object in a triangulated category
:label: def-spectral-object-in-a-triangulated-category

Let $\mathcal C$ be a pretriangulated category and let $I$ be a partially ordered set. A *spectral object* $X$ in $\mathcal C$ indexed by $I$ consists of

1. objects $X(i,j)$ of $\mathcal C$ for all $i\le j$ in $I$;
1. arrows $X(i,j)\to X(i',j')$ for all $i\le j$ and $i'\le j'$ with $i\le i'$ and $j\le j'$, which are the identity for $(i,j)=(i',j')$ and compatible with composition;
1. arrows $\delta\colon X(j,k)\to X(i,j)[1]$ for all $i\le j\le k$, which commute with the arrows in (2) for $i\le i'$, $j\le j'$, and $k\le k'$,

such that for all $i\le j\le k$ the triangle

$$
X(i,j)\to X(i,k)\to X(j,k)\xrightarrow{\;\delta\;}X(i,j)[1]
$$

is distinguished. A *morphism* of spectral objects is a family of arrows $X(i,j)\to X'(i,j)$ that commute with the arrows in (2) and (3).
:::

For $i=j=k$ the triangle shows that $X(i,i)=0$, because two successive identities in a distinguished triangle have the composite zero.

:::{prf:proposition} Images of spectral objects
:label: prop-images-of-spectral-objects

Let $X$ be a spectral object in a pretriangulated category $\mathcal C$ indexed by $I$.

1. An order-preserving map $u\colon I'\to I$ gives a spectral object $X(u(i),u(j))$ indexed by $I'$.
1. If $F\colon\mathcal C\to\mathcal D$ is a triangulated functor, then the objects $F(X(i,j))$ and the composites $F(X(j,k))\to F(X(i,j)[1])\cong F(X(i,j))[1]$ form a spectral object in $\mathcal D$.
1. If $H\colon\mathcal C\to\mathcal A$ is a homological functor, then the objects $H^n(i,j)=H(X(i,j)[n])$ and the arrows $\delta^n$ of {prf:ref}`thm-long-exact-sequence-of-a-homological-functor` for the triangles of $X$ form a spectral object in $\mathcal A$ in the sense of {prf:ref}`def-spectral-object`.

:::

:::{prf:proof}
Assertions (1) and (2) follow from the definitions. Assertion (3) follows from {prf:ref}`thm-long-exact-sequence-of-a-homological-functor`, because for $i\le i'$, $j\le j'$, and $k\le k'$ the arrows in (2) and (3) of {prf:ref}`def-spectral-object-in-a-triangulated-category` give a morphism of distinguished triangles.
:::

:::{prf:theorem} Spectral object of the truncations
:label: thm-spectral-object-of-truncations

Let $\mathcal C$ be a triangulated category with a t-structure, and let $X$ be an object of $\mathcal C$. Let $I=\mathbb Z\cup\{-\infty,\infty\}$. For $i\le j$ in $I$ let

$$
X(i,j)=\tau^{\ge i}\tau^{\le j-1}X,
$$

where $\tau^{\ge-\infty}$ and $\tau^{\le\infty}$ are the identity, $\tau^{\ge\infty}$ and $\tau^{\le-\infty}$ are zero, and $\pm\infty-1=\pm\infty$. These objects with the canonical arrows are part of a unique spectral object in $\mathcal C$ indexed by $I$. It is natural in $X$, and

$$
X(-\infty,\infty)=X,\qquad X(n,n+1)\cong H^n(X)[-n]\quad\text{for }n\in\mathbb Z.
$$

:::

:::{prf:proof}
For $i\le i'$ and $j\le j'$ the canonical arrows $\tau^{\le j-1}X\to\tau^{\le j'-1}X$ and $\tau^{\ge i}Y\to\tau^{\ge i'}Y$ define the arrow $X(i,j)\to X(i',j')$, and the universal properties of the truncations show that these arrows are compatible with composition.

Let $i\le j\le k$, and let $Y=X(i,k)$. If $j$ is an integer, then {prf:ref}`thm-composition-of-truncations` gives natural isomorphisms $\tau^{\le j-1}Y\cong\tau^{\ge i}\tau^{\le j-1}\tau^{\le k-1}X\cong X(i,j)$ and $\tau^{\ge j}Y\cong\tau^{\ge j}\tau^{\le k-1}X=X(j,k)$, which are compatible with the canonical arrows. So the triangle of {prf:ref}`thm-truncation-functors` for $Y$ and $n=j-1$ gives an arrow $\delta$ for which the triangle of $X(i,j)$, $X(i,k)$, and $X(j,k)$ is distinguished. If $j=-\infty$, then $X(i,j)=0$ and $X(i,k)=X(j,k)$, and if $j=\infty$, then $X(j,k)=0$ and $X(i,j)=X(i,k)$. In these cases $\delta=0$ has this property.

Let $X'$ be another object with an arrow $f\colon X\to X'$, let $i\le i'$, $j\le j'$, and $k\le k'$, and let $\delta$ and $\delta'$ be arrows for which the triangles for $(i,j,k)$ and $X$ and for $(i',j',k')$ and $X'$ are distinguished. The arrows $a\colon X(i,j)\to X'(i',j')$, $b\colon X(i,k)\to X'(i',k')$, and $c\colon X(j,k)\to X'(j',k')$ that are induced by $f$ commute with the first two arrows of the triangles. There is a morphism $(a,b,c')$ of distinguished triangles. The composite of $c-c'$ with $X(i,k)\to X(j,k)$ is zero, and so $c-c'$ factors through $X(i,j)[1]$. We have $\mathcal C(X(i,j)[1],X'(j',k'))=0$, because one of the two objects is zero if $j$ or $j'$ is not an integer, and otherwise $X(i,j)[1]\in\mathcal C^{\le j-2}$ and $X'(j',k')\in\mathcal C^{\ge j'}$. So $c=c'$, and $(a,b,c)$ is a morphism of triangles. For $f=1_X$ and equal indices this shows that $\delta$ is unique. The general case shows that the arrows $\delta$ commute with the arrows in (2) of {prf:ref}`def-spectral-object-in-a-triangulated-category` and are natural in $X$.

The first equality at the end holds by definition, and $X(n,n+1)=\tau^{\ge n}\tau^{\le n}X\cong H^n(X)[-n]$.
:::

:::{prf:corollary} Spectral sequence of a t-structure
:label: cor-spectral-sequence-of-a-t-structure

Let $\mathcal C$ be a triangulated category with a t-structure, and let $K\colon\mathcal C\to\mathcal B$ be a homological functor to an abelian category. We write $K^n(X)=K(X[n])$. Let $X$ be an object of $\mathcal C$ such that for every $n$ there are integers $a$ and $b$ with $K^n(\tau^{\le i}X)=0$ for all $i\le a$ and $K^n(\tau^{\ge i}X)=0$ for all $i\ge b$. There is a convergent spectral sequence

$$
E_2^{p,q}=K^p(H^q(X))\Rightarrow K^{p+q}(X).
$$

It is natural in $X$. The hypothesis holds for every bounded object $X$.
:::

:::{prf:proof}
By {prf:ref}`thm-spectral-object-of-truncations` and {prf:ref}`prop-images-of-spectral-objects`(3) the objects $K^n(i,j)=K^n(X(i,j))$ form a spectral object in $\mathcal B$ that is indexed by $\mathbb Z\cup\{-\infty,\infty\}$. We have $K^n(-\infty,i)=K^n(\tau^{\le i-1}X)$, $K^n(j,\infty)=K^n(\tau^{\ge j}X)$, and

$$
K^{p+q}(q,q+1)\cong K^{p+q}(H^q(X)[-q])\cong K^p(H^q(X)).
$$

So the assertion is the second spectral sequence of {prf:ref}`thm-convergence-of-the-spectral-sequence-of-a-spectral-object`. If $X\in\mathcal C^{\ge a}\cap\mathcal C^{\le b}$, then $\tau^{\le i}X=0$ for $i<a$ and $\tau^{\ge i}X=0$ for $i>b$.
:::

:::{prf:example} t-exact functors
:label: ex-t-exact-functors

Let $\mathcal A$ and $\mathcal B$ be abelian categories, and consider the natural t-structures.

1. An exact functor $\mathcal A\to\mathcal B$ induces a t-exact functor $\mathrm D(\mathcal A)\to\mathrm D(\mathcal B)$ by {prf:ref}`thm-exact-functors-and-derived-categories`.
1. Suppose that $\mathcal A$ has enough injectives, and let $G\colon\mathcal A\to\mathcal B$ be a left exact functor. The right derived functor $\mathrm RG\colon\mathrm D^+(\mathcal A)\to\mathrm D(\mathcal B)$ is left t-exact, and ${}^{\mathrm p}(\mathrm RG)$ corresponds to $G$. Let $X$ be an object of $\mathrm D^{\ge a}(\mathcal A)$ and let $K=H^0\,\mathrm RG$. Then $\tau^{\le i}X=0$ for $i<a$, and $K^n(\tau^{\ge i}X)=0$ for $i>n$ because $\mathrm RG$ is left t-exact. So {prf:ref}`cor-spectral-sequence-of-a-t-structure` applies to $X$. Its spectral sequence is the spectral sequence $\mathrm R^pG(H^q(X))\Rightarrow\mathrm R^{p+q}G(X)$ of {prf:ref}`thm-spectral-sequence-of-a-derived-functor`.
1. Let $\mathcal S$ be a Serre class in $\mathcal A$. By the long exact cohomology sequence the complexes whose cohomology objects belong to $\mathcal S$ form a triangulated subcategory $\mathrm D_{\mathcal S}(\mathcal A)$ of $\mathrm D(\mathcal A)$. It is stable under the truncations. So it has an induced t-structure, and its heart is equivalent to $\mathcal S$.

:::

% history

Beilinson, Bernstein, and Deligne define t-exact functors, and they prove the statements on the functors between the hearts, on adjoint functors, and on induced t-structures (Sections 1.3.16 to 1.3.19 of {cite}`BeilinsonBernsteinDeligne1982`). The superscript $\mathrm p$ in the notation refers to perverse sheaves (Section 2.1.7 of {cite}`BeilinsonBernsteinDeligne1982`).

Verdier defines spectral objects in triangulated categories and in abelian categories, and constructs the spectral sequence of a spectral object (Chapter II, Section 4 of {cite}`Verdier1996`). The same work applies this to the canonical truncations in a derived category (Chapter III, 4.3 and 4.4 of {cite}`Verdier1996`).

% formalisation-note

In Mathlib, Joël Riou formalises t-exact functors, induced t-structures, and the spectral object of the truncations in `Mathlib/CategoryTheory/Triangulated/TStructure/TExact.lean`, `Induced.lean`, and `SpectralObject.lean`. Spectral objects in triangulated categories are in `Mathlib/CategoryTheory/Triangulated/SpectralObject.lean`. The links do not cover the statements on the functors between the hearts, on adjoint functors, and on the spectral sequence, and the examples.
