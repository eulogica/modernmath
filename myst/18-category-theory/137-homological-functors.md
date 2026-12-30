(sec-homological-functors)=
# Homological functors

A homological functor on a triangulated category is a functor to an abelian category that maps every distinguished triangle to an exact sequence. By rotation the triangle then gives a long exact sequence. The main examples are the functors that are represented by an object, and the cohomology of complexes on the homotopy category and on the derived category of an abelian category.

This page contains the following statements.

* {prf:ref}`def-homological-functor` introduces homological functors, and {prf:ref}`prop-operations-on-homological-functors` contains their basic properties.
* {prf:ref}`thm-long-exact-sequence-of-a-homological-functor` is the long exact sequence, and {prf:ref}`prop-criteria-from-long-exact-sequences` contains criteria that follow from it.
* {prf:ref}`thm-representable-functors-are-homological` is about functors that are represented by an object.
* {prf:ref}`prop-weak-kernels-in-triangulated-categories` is about weak kernels, monomorphisms, and epimorphisms.
* {prf:ref}`ex-homological-functors` is about the cohomology of complexes.

We use the notation of [](#sec-triangulated-categories). So $\mathcal C$ is a pretriangulated category with the shifts $X\mapsto X[n]$ and the isomorphisms $e$ and $d_{m,n}$.

:::{prf:definition} Homological functor
:label: def-homological-functor

Let $\mathcal C$ be a pretriangulated category and let $\mathcal A$ be an abelian category. A functor $H\colon\mathcal C\to\mathcal A$ is *homological* if for every distinguished triangle $X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1]$ in $\mathcal C$ the sequence

$$
H(X)\xrightarrow{\;H(f)\;}H(Y)\xrightarrow{\;H(g)\;}H(Z)
$$

is exact. We write $H^n(X)=H(X[n])$ and $H^n(f)=H(f[n])$ for $n\in\mathbb Z$. A functor $H\colon\mathcal C^{\mathrm{op}}\to\mathcal A$ is *cohomological* if it is homological for the structure of a pretriangulated category on $\mathcal C^{\mathrm{op}}$ of {prf:ref}`thm-opposite-triangulated-category`.
:::

So a contravariant functor $H$ is cohomological if and only if $H(Z)\to H(Y)\to H(X)$ is exact for every distinguished triangle.

:::{prf:proposition} Operations on homological functors
:label: prop-operations-on-homological-functors

Let $H\colon\mathcal C\to\mathcal A$ be a functor from a pretriangulated category to an abelian category.

1. If $H$ is homological, then $H$ is additive.
1. If $H$ is homological and $H\cong H'$, then $H'$ is homological. The functors $H^n$ are homological.
1. If $H$ is homological, $F\colon\mathcal C'\to\mathcal C$ is a triangulated functor, and $G\colon\mathcal A\to\mathcal A'$ is an exact functor between abelian categories, then $GHF$ is homological.
1. Let $F\colon\mathcal C'\to\mathcal C$ be a triangulated functor such that every arrow of $\mathcal C$ is isomorphic to $F(f)$ for an arrow $f$ of $\mathcal C'$. If $HF$ is homological, then so is $H$.

:::

:::{prf:proof}
(1) The triangle $0\to0\to0\to0[1]$ is distinguished, and so the composite of two identities of $H(0)$ is zero. Hence $H(0)$ is a zero object, and $H$ maps zero arrows to zero arrows. For objects $X$ and $Z$ with the biproduct $Y$, the inclusions $f$ and $s$, and the projections $r$ and $g$, the triangle $X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{0}X[1]$ is distinguished. We have $H(r)H(f)=1$, $H(g)H(s)=1$, and $H(r)H(s)=0$. The arrow $q=1-H(f)H(r)-H(s)H(g)$ satisfies $H(g)q=0$ and $H(r)q=0$. The arrow $H(f)$ is a monomorphism, and so $q=H(f)t$ by exactness. Then $t=H(r)q=0$. So $H(Y)$ is a biproduct of $H(X)$ and $H(Z)$, and $H$ is additive by {prf:ref}`prop-additive-structure-unique`.

(2) The first assertion is clear. The second follows from {prf:ref}`prop-shifts-of-distinguished-triangles`, because the signs do not change kernels and images.

(3) This follows from the definitions.

(4) By {prf:ref}`prop-properties-of-triangulated-functors`(5) every distinguished triangle in $\mathcal C$ is isomorphic to $F(T)$ for a distinguished triangle $T$ in $\mathcal C'$.
:::

:::{prf:theorem} Long exact sequence
:label: thm-long-exact-sequence-of-a-homological-functor

Let $H\colon\mathcal C\to\mathcal A$ be a homological functor, and let $T=(X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1])$ be a distinguished triangle. For $n\in\mathbb Z$ let

$$
\delta^n=H(d_{1,n,X}^{-1}\,h[n])\colon H^n(Z)\to H^{n+1}(X).
$$

The sequence

$$
\cdots\to H^n(X)\xrightarrow{H^n(f)}H^n(Y)\xrightarrow{H^n(g)}H^n(Z)\xrightarrow{\;\delta^n\;}H^{n+1}(X)\to\cdots
$$

is exact. A morphism of distinguished triangles induces a morphism of these sequences.
:::

:::{prf:proof}
We apply $H$ to $T$ and to its first and second rotation. This shows that

$$
H(X)\to H(Y)\to H(Z)\to H(X[1])\xrightarrow{H(f[1])}H(Y[1])
$$

is exact, since the sign of $-f[1]$ does not change its kernel and its image. By {prf:ref}`prop-shifts-of-distinguished-triangles` we may apply this to $T[n]$, and we may again ignore the signs. The composition with the isomorphisms $X[n][1]\cong X[1+n]$ and $Y[n][1]\cong Y[1+n]$ gives the asserted sequence, because $d_{n,1,X}^{-1}\,\kappa_{n,X}=d_{1,n,X}^{-1}$ and $d_{n,1}$ is natural. The last assertion follows from the naturality of $d_{1,n}$.
:::

:::{prf:proposition} Criteria from the long exact sequence
:label: prop-criteria-from-long-exact-sequences

In the situation of {prf:ref}`thm-long-exact-sequence-of-a-homological-functor` let $n$ be an integer.

1. The arrow $H^n(f)$ is an epimorphism if and only if $H^n(g)=0$, and it is a monomorphism if and only if $\delta^{n-1}=0$.
1. The arrow $H^n(g)$ is an epimorphism if and only if $\delta^n=0$, and it is a monomorphism if and only if $H^n(f)=0$.
1. The arrow $H^n(f)$ is an isomorphism for every $n$ if and only if $H^n(Z)=0$ for every $n$.

:::

:::{prf:proof}
Assertions (1) and (2) follow from the exactness of the sequence. If all arrows $H^n(f)$ are isomorphisms, then $H^n(g)=0$ and $\delta^n=0$ by (1). So the identity of $H^n(Z)$ is zero by exactness. The converse is clear.
:::

:::{prf:theorem} Functors represented by an object
:label: thm-representable-functors-are-homological

Let $W$ be an object of a pretriangulated category $\mathcal C$, and let $T=(X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1])$ be a distinguished triangle.

1. The functor $\mathcal C(W,-)$ to the category of abelian groups is homological. Its long exact sequence for $T$ is

   $$
   \cdots\to\mathcal C^n(W,X)\to\mathcal C^n(W,Y)\to\mathcal C^n(W,Z)\xrightarrow{\;u\mapsto h\bullet u\;}\mathcal C^{n+1}(W,X)\to\cdots.
   $$
1. The functor $\mathcal C(-,W)$ is cohomological. With the bijections of {prf:ref}`prop-composition-of-morphisms-of-degree-n`(3) its long exact sequence for $T^{\mathrm{op}}$ is

   $$
   \cdots\to\mathcal C^n(Z,W)\to\mathcal C^n(Y,W)\to\mathcal C^n(X,W)\xrightarrow{\;u\mapsto u\bullet h\;}\mathcal C^{n+1}(Z,W)\to\cdots.
   $$

:::

:::{prf:proof}
(1) The functor is homological by {prf:ref}`thm-representable-exactness-for-triangles`. For $u\colon W\to Z[n]$ we have $\delta^n(u)=d_{1,n,X}^{-1}\,h[n]\,u=h\bullet u$.

(2) By (1) the functor $\mathcal C(-,W)=\mathcal C^{\mathrm{op}}(W,-)$ is homological on $\mathcal C^{\mathrm{op}}$, and its connecting maps for $T^{\mathrm{op}}$ are the compositions with the last arrow $h'$ of $T^{\mathrm{op}}$. The arrow $h'$ is the image of $h\in\mathcal C^1(Z,X)$ under the bijection of {prf:ref}`prop-composition-of-morphisms-of-degree-n`(3), since $\eta_X^{-1}=e_X\,d_{1,-1,X}^{-1}$. As these bijections are compatible with composition, the connecting maps are $u\mapsto u\bullet h$.
:::

:::{prf:proposition} Weak kernels and monomorphisms
:label: prop-weak-kernels-in-triangulated-categories

A *weak kernel* of an arrow $g\colon Y\to Z$ in a preadditive category is an arrow $f\colon X\to Y$ with $gf=0$ such that every arrow $u\colon W\to Y$ with $gu=0$ is of the form $u=fv$ for some arrow $v$, which need not be unique. A *weak cokernel* is a weak kernel in the opposite category. Let $X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}X[1]$ be a distinguished triangle in a pretriangulated category $\mathcal C$.

1. The arrow $f$ is a weak kernel of $g$, and $g$ is a weak cokernel of $f$. So every arrow of $\mathcal C$ has a weak kernel and a weak cokernel.
1. The following conditions are equivalent: the arrow $f$ is a monomorphism; $h=0$; $g$ is an epimorphism; $f$ has a left inverse; $g$ has a right inverse. In this case $Y$ is a biproduct of $X$ and $Z$.

In particular, every monomorphism of $\mathcal C$ has a left inverse and every epimorphism has a right inverse.
:::

:::{prf:proof}
(1) The first assertion follows from {prf:ref}`thm-representable-exactness-for-triangles`. Every arrow is the first arrow of a distinguished triangle and, by rotation, the second arrow of a distinguished triangle.

(2) If $h=0$, then $Y$ is a biproduct of $X$ and $Z$ by {prf:ref}`prop-sums-in-pretriangulated-categories`(1), and all other conditions hold. If $f$ is a monomorphism, then so is $f[1]$, and $f[1]h=0$ implies $h=0$. If $g$ is an epimorphism, then $hg=0$ implies $h=0$. An arrow with a left inverse is a monomorphism, and an arrow with a right inverse is an epimorphism.
:::

:::{prf:example} Cohomology of complexes
:label: ex-homological-functors

Let $\mathcal A$ be an abelian category.

1. The functor $H^0\colon\mathrm K(\mathcal A)\to\mathcal A$ is homological by {prf:ref}`thm-cohomology-of-cones`, and the functor $H^0\colon\mathrm D(\mathcal A)\to\mathcal A$ is homological by {prf:ref}`thm-derived-category-is-triangulated`. In both cases $H^0(X[n])=H^n(X)$ is the cohomology in degree $n$.
1. Let $0\to A\to B\to C\to0$ be an exact sequence in $\mathcal A$, and let $M$ be an object of $\mathcal A$. The sequence defines a distinguished triangle in $\mathrm D(\mathcal A)$ by {prf:ref}`thm-triangle-of-a-short-exact-sequence`, and the long exact sequences of {prf:ref}`thm-representable-functors-are-homological` for $M$ are the long exact sequences of the Ext groups.
1. If the exact sequence in (2) does not split, then $A\to B$ is a monomorphism in $\mathcal A$ but not in $\mathrm D(\mathcal A)$, because its image in $\mathrm D(\mathcal A)$ has no left inverse.

:::

% history

Verdier introduces these functors under the name cohomological functors (Chapter II, Definition 1.1.5 of {cite}`Verdier1996`), and Krause and Yekutieli use the same name (Section 4.4 of {cite}`Krause2010`), (Definition 5.2.5 of {cite}`Yekutieli2020`). The Stacks Project calls a covariant functor homological and a contravariant functor cohomological (Tag 0147 of {cite}`StacksProject`). This page follows that usage. Both Verdier and the Stacks Project define the long exact sequence with the notation $H^n(X)=H(X[n])$.

Krause uses weak kernels to show that the coherent functors on a triangulated category, the cokernels of natural transformations between functors $\mathcal C(-,X)$, form an abelian category (Lemma A.2 of {cite}`Krause2010`).

% formalisation-note

In Mathlib, Joël Riou formalises homological functors in `Mathlib/CategoryTheory/Triangulated/HomologicalFunctor.lean` and functors that are represented by an object in `Yoneda.lean` in the same directory. The file `WeakKernels.lean` by Sophie Morel contains weak kernels. In Mathlib a homological functor preserves zero morphisms by definition, and this page shows that the condition is automatic. The links do not cover the examples.
