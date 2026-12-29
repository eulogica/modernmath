(sec-orthogonal-subcategories)=
# Orthogonal subcategories

The right orthogonal of a class of objects consists of the objects to which there are no non-zero arrows from objects of the class. For a triangulated subcategory, the objects of the right orthogonal are the local objects for the Verdier quotient. If the quotient functor has a right adjoint, then every object is part of a distinguished triangle with one object in the subcategory and one object in its orthogonal. An example is the triangle that is given by a K-injective resolution of a complex.

This page contains the following statements.

* {prf:ref}`def-orthogonal-subcategories` introduces orthogonals, and {prf:ref}`thm-orthogonals-are-thick` shows that they are thick subcategories.
* {prf:ref}`thm-orthogonals-and-local-objects` compares orthogonals with local objects and describes the arrows of the Verdier quotient.
* {prf:ref}`thm-bousfield-localisation-of-triangulated-categories` characterises the triangulated subcategories for which the inclusion or the quotient functor has a right adjoint. {prf:ref}`thm-localisation-triangle` is about the triangle that is defined by these adjoints.
* {prf:ref}`ex-orthogonal-subcategories` is about K-injective complexes and rational localisation.

We use the notation of [](#sec-triangulated-categories) and [](#sec-verdier-quotients). We identify a full subcategory with its class of objects.

:::{prf:definition} Orthogonals
:label: def-orthogonal-subcategories

Let $\mathcal P$ be a class of objects of an additive category $\mathcal C$. The *right orthogonal* $\mathcal P^\perp$ consists of the objects $Y$ with $\mathcal C(X,Y)=0$ for all $X\in\mathcal P$. The *left orthogonal* ${}^\perp\mathcal P$ consists of the objects $X$ with $\mathcal C(X,Y)=0$ for all $Y\in\mathcal P$.
:::

:::{prf:theorem} Orthogonals are thick subcategories
:label: thm-orthogonals-are-thick

Let $\mathcal P$ be a class of objects of a pretriangulated category $\mathcal C$ with $X[n]\in\mathcal P$ for all $X\in\mathcal P$ and $n\in\mathbb Z$.

1. The orthogonals $\mathcal P^\perp$ and ${}^\perp\mathcal P$ are thick subcategories of $\mathcal C$.
1. Let $X\xrightarrow{f}Y\xrightarrow{g}Z\to X[1]$ be a distinguished triangle. The object $Z$ belongs to $\mathcal P^\perp$ if and only if the map $\mathcal C(P,X)\to\mathcal C(P,Y)$, $u\mapsto fu$, is bijective for all $P\in\mathcal P$. The object $X$ belongs to ${}^\perp\mathcal P$ if and only if the map $\mathcal C(Z,P)\to\mathcal C(Y,P)$, $u\mapsto ug$, is bijective for all $P\in\mathcal P$.

:::

:::{prf:proof}
It suffices to prove the assertions on $\mathcal P^\perp$, because the others follow by duality from {prf:ref}`thm-opposite-triangulated-category`. For $P\in\mathcal P$ the groups $\mathcal C(P,Y[n])$ and $\mathcal C(P[-n],Y)$ are isomorphic. So $\mathcal P^\perp$ is the intersection of the kernels of the homological functors $\mathcal C(P,-)$ with $P\in\mathcal P$, and this is a thick subcategory by {prf:ref}`prop-kernels-are-thick-subcategories` and {prf:ref}`prop-operations-on-triangulated-subcategories`. The condition in (2) on all objects $P[-n]$ says that the maps $\mathcal C(P,X[n])\to\mathcal C(P,Y[n])$ are bijective for all $n$, and by {prf:ref}`prop-criteria-from-long-exact-sequences`(3) this means that $\mathcal C(P,Z[n])=0$ for all $n$.
:::

:::{prf:theorem} Orthogonals and local objects
:label: thm-orthogonals-and-local-objects

Let $\mathcal S$ be a triangulated subcategory of a pretriangulated category $\mathcal C$.

1. The $W_{\mathcal S}$-local objects are the objects of $\mathcal S^\perp$, and the $W_{\mathcal S}$-colocal objects are the objects of ${}^\perp\mathcal S$.
1. Let $\mathcal C$ be a triangulated category with the quotient functor $Q\colon\mathcal C\to\mathcal C/\mathcal S$. The map

   $$
   \mathcal C(X,Y)\longrightarrow(\mathcal C/\mathcal S)(QX,QY),\qquad f\mapsto Q(f),
   $$

   is bijective if $Y\in\mathcal S^\perp$ or $X\in{}^\perp\mathcal S$. In particular, the restrictions of $Q$ to $\mathcal S^\perp$ and to ${}^\perp\mathcal S$ are fully faithful.

:::

:::{prf:proof}
(1) Let $Y\in\mathcal S^\perp$ and let $s\colon X\to X'$ be an element of $W_{\mathcal S}$. In a distinguished triangle $X\xrightarrow{s}X'\to S\to X[1]$ we have $S\in\mathcal S$, and the long exact sequence for $\mathcal C(-,Y)$ shows that $\mathcal C(X',Y)\to\mathcal C(X,Y)$ is bijective. Conversely, let $Y$ be $W_{\mathcal S}$-local and let $S\in\mathcal S$. The arrow $S\to0$ belongs to $W_{\mathcal S}$, and so $\mathcal C(S,Y)\cong\mathcal C(0,Y)=0$. The second assertion is dual to the first one.

(2) This follows from (1) and {prf:ref}`prop-morphisms-to-local-objects` for $\mathcal C$ and for $\mathcal C^{\mathrm{op}}$.
:::

:::{prf:theorem} Bousfield localisation of triangulated categories
:label: thm-bousfield-localisation-of-triangulated-categories

Let $\mathcal S$ be a triangulated subcategory of a triangulated category $\mathcal C$, and let $Q\colon\mathcal C\to\mathcal C/\mathcal S$ be the quotient functor.

1. The objects $X$ of $\mathcal C$ for which there is a distinguished triangle $X'\to X\to X''\to X'[1]$ with $X'\in\mathcal S$ and $X''\in\mathcal S^\perp$ form a triangulated subcategory of $\mathcal C$.
1. If this subcategory is $\mathcal C$, then $\mathcal S$ is thick and $\mathcal S={}^\perp(\mathcal S^\perp)$.
1. If $\mathcal S$ is thick, then the following conditions are equivalent.
   1. The inclusion $\mathcal S\to\mathcal C$ has a right adjoint.
   1. For every object $X$ of $\mathcal C$ there is a distinguished triangle as in (1).
   1. The quotient functor $Q$ has a right adjoint. In other words, $Q$ is a Bousfield localisation.
   1. The restriction of $Q$ to $\mathcal S^\perp$ is an equivalence $\mathcal S^\perp\to\mathcal C/\mathcal S$.
   1. The inclusion $\mathcal S^\perp\to\mathcal C$ has a left adjoint, and $\mathcal S={}^\perp(\mathcal S^\perp)$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-orthogonals-are-thick`(2) the condition on $X$ means that there is an arrow $X'\to X$ with $X'\in\mathcal S$ such that $\mathcal C(S,X')\to\mathcal C(S,X)$ is bijective for all $S\in\mathcal S$. The class of these objects contains the zero objects, and it is closed under isomorphisms and shifts. Let $X_1\xrightarrow{f}X_2\to X_3\to X_1[1]$ be a distinguished triangle such that $X_1$ and $X_2$ satisfy the condition. There is an arrow $f'\colon X_1'\to X_2'$ that is compatible with $f$. We complete it to a distinguished triangle $X_1'\to X_2'\to X_3'\to X_1'[1]$, and there is a morphism of distinguished triangles with an arrow $X_3'\to X_3$. We have $X_3'\in\mathcal S$. The long exact sequences for $\mathcal C(S,-)$ and the five lemma show that $\mathcal C(S,X_3')\to\mathcal C(S,X_3)$ is bijective for all $S\in\mathcal S$. By rotation the class satisfies the third condition of {prf:ref}`def-triangulated-subcategory`.

(2) The inclusion $\mathcal S\subseteq{}^\perp(\mathcal S^\perp)$ is clear. Let $X\in{}^\perp(\mathcal S^\perp)$ and take a triangle as in (1). The arrow $X\to X''$ is zero. By {prf:ref}`prop-weak-kernels-in-triangulated-categories`, applied to the rotated triangle, the arrow $X''\to X'[1]$ has a left inverse. As $\mathcal C(X'[1],X'')=0$, this left inverse is zero, and so $X''=0$ and $X\cong X'\in\mathcal S$. The left orthogonal is thick by {prf:ref}`thm-orthogonals-are-thick`.

(3) Assume (a). Let $\theta\colon\varGamma X\to X$ be the counit at $X$, and let $\varGamma X\xrightarrow{\theta}X\to X''\to(\varGamma X)[1]$ be a distinguished triangle. For $S\in\mathcal S$ the map $\mathcal C(S,\varGamma X)\to\mathcal C(S,X)$ is bijective, and so $X''\in\mathcal S^\perp$ by {prf:ref}`thm-orthogonals-are-thick`(2). This proves (b). Conversely, if (b) holds, then the arrow $X'\to X$ is universal among the arrows from objects of $\mathcal S$ to $X$ by the same theorem. So (a) follows from {prf:ref}`prop-adjoint-universal-arrows`.

Assume (b). The arrow $X\to X''$ belongs to $W_{\mathcal S}$ by {prf:ref}`thm-arrows-with-cone-in-a-subcategory`(1), and $X''$ is $W_{\mathcal S}$-local by {prf:ref}`thm-orthogonals-and-local-objects`. So (c) follows from {prf:ref}`thm-existence-of-bousfield-localisations`.

Assume (c). By {prf:ref}`thm-existence-of-bousfield-localisations` the right adjoint of $Q$ is an equivalence from $\mathcal C/\mathcal S$ to the full subcategory $\mathcal S^\perp$ of the $W_{\mathcal S}$-local objects. The composite of this equivalence with $Q$ is isomorphic to the identity by the counit, and (d) follows.

Assume (d), and let $G\colon\mathcal C/\mathcal S\to\mathcal S^\perp$ be a quasi-inverse. For $X\in\mathcal C$ and $Y\in\mathcal S^\perp$ we have

$$
\mathcal C(GQX,Y)\cong(\mathcal C/\mathcal S)(QX,QY)\cong\mathcal C(X,Y)
$$

by {prf:ref}`thm-orthogonals-and-local-objects`(2). So $GQ$ is left adjoint to the inclusion of $\mathcal S^\perp$. If $X\in{}^\perp(\mathcal S^\perp)$, then these groups are zero for $Y=GQX$. So $GQX=0$ and $QX=0$. Since $\mathcal S$ is thick, $X\in\mathcal S$ by {prf:ref}`thm-properties-of-verdier-quotients`(2). This proves (e).

Assume (e). Let $\eta\colon X\to LX$ be the unit at $X$ and let $X'\to X\xrightarrow{\eta}LX\to X'[1]$ be a distinguished triangle. For $Y\in\mathcal S^\perp$ the map $\mathcal C(LX,Y)\to\mathcal C(X,Y)$ is bijective, and so $X'\in{}^\perp(\mathcal S^\perp)=\mathcal S$ by {prf:ref}`thm-orthogonals-are-thick`(2) for the class $\mathcal S^\perp$. This proves (b).
:::

:::{prf:theorem} Localisation triangle
:label: thm-localisation-triangle

Let $\mathcal S$ be a thick subcategory of a triangulated category $\mathcal C$ that satisfies the conditions of {prf:ref}`thm-bousfield-localisation-of-triangulated-categories`(3). Let $\varGamma\colon\mathcal C\to\mathcal S$ be the right adjoint of the inclusion with the counit $\theta$, and let $L\colon\mathcal C\to\mathcal S^\perp$ be the left adjoint of the inclusion with the unit $\eta$.

1. For every object $X$ of $\mathcal C$ there is a unique arrow $\delta_X\colon LX\to(\varGamma X)[1]$ for which

   $$
   \varGamma X\xrightarrow{\;\theta_X\;}X\xrightarrow{\;\eta_X\;}LX\xrightarrow{\;\delta_X\;}(\varGamma X)[1]
   $$

   is a distinguished triangle. The arrow $\delta_X$ is natural in $X$.
1. For every distinguished triangle $X'\to X\to X''\to X'[1]$ with $X'\in\mathcal S$ and $X''\in\mathcal S^\perp$ there is a unique isomorphism to the triangle in (1) that is the identity on $X$.
1. The functors $\varGamma$ and $L$ are triangulated for the commutation structures for which $\theta$ and $\eta$ commute with shifts.
1. The composite $\mathcal S\to\mathcal C\to\mathcal C/\mathcal S^\perp$ is an equivalence.

:::

:::{prf:proof}
Let $X'\to X\to X''\xrightarrow{h}X'[1]$ be as in (2), and let $Y'\to Y\to Y''\to Y'[1]$ be a triangle of the same form for an object $Y$. For every arrow $f\colon X\to Y$ there are unique arrows $f'$ and $f''$ for which the first two squares commute, because $X'\to X$ and $X\to X''$ have the universal properties of the counit and the unit by {prf:ref}`thm-orthogonals-are-thick`(2). There is a morphism of distinguished triangles $(f',f,c)$, and we have $c=f''$ by the uniqueness of $f''$. So $(f',f,f'')$ is a morphism of distinguished triangles. This shows that the third arrow is natural. For $f=1_X$ the arrows $f'$ and $f''$ are isomorphisms. As a triangle of this form exists for every $X$, we may replace $X'$ by $\varGamma X$ and $X''$ by $LX$. The case $f=1_X$ for two triangles with the same first two arrows shows that $\delta_X$ is unique. This proves (1) and (2).

(3) The inclusions of $\mathcal S$ and $\mathcal S^\perp$ are triangulated functors. So the assertion follows from {prf:ref}`thm-adjoints-of-triangulated-functors`.

(4) The subcategory $\mathcal S^\perp$ is thick, and for every object $X$ there is a distinguished triangle whose first object belongs to $\mathcal S={}^\perp(\mathcal S^\perp)$ and whose second object is $X$ and whose third object belongs to $\mathcal S^\perp$. In $\mathcal C^{\mathrm{op}}$ this is condition (b) of {prf:ref}`thm-bousfield-localisation-of-triangulated-categories`(3) for the thick subcategory $(\mathcal S^\perp)^{\mathrm{op}}$, whose right orthogonal is $\mathcal S^{\mathrm{op}}$. So the assertion is condition (d).
:::

:::{prf:example} Orthogonal subcategories
:label: ex-orthogonal-subcategories

1. Let $\mathcal A$ be an abelian category and let $\mathcal N$ be the subcategory of the acyclic complexes in $\mathrm K(\mathcal A)$. The objects of $\mathcal N^\perp$ are the K-injective complexes, and the objects of ${}^\perp\mathcal N$ are the K-projective complexes. The conditions of {prf:ref}`thm-bousfield-localisation-of-triangulated-categories`(3) say that every complex has a K-injective resolution $X\to I$. In this case the K-injective complexes form a triangulated category that is equivalent to $\mathrm D(\mathcal A)$, and $L$ maps a complex to its K-injective resolution.
1. Let $\mathcal S$ be the subcategory of $\mathrm D(\mathbb Z)$ of the complexes of abelian groups whose cohomology groups are torsion groups. For a complex $X$ the kernel and the cokernel of $H^n(X)\to H^n(X)\otimes\mathbb Q$ are torsion groups. So the third object of a distinguished triangle with the first arrow $X\to X\otimes\mathbb Q$ belongs to $\mathcal S$. The exact functor $-\otimes\mathbb Q$ to rational vector spaces is left adjoint to the exact inclusion, and the same holds for the functors on the derived categories. So a complex of rational vector spaces belongs to $\mathcal S^\perp$. Hence $LX=X\otimes\mathbb Q$, and $\mathrm D(\mathbb Z)/\mathcal S$ is equivalent to $\mathrm D(\mathbb Q)$.

:::

% history

Verdier proves that the quotient functor induces bijections on the arrows to objects of the right orthogonal (Chapter II, Proposition 2.3.3 of {cite}`Verdier1996`). Krause lists conditions that are equivalent to the existence of a right adjoint of the inclusion, and studies the localisation triangle (Sections 4.8 to 4.11 of {cite}`Krause2010`). These sections treat localisations as endofunctors of a triangulated category.

A triangulated subcategory whose inclusion has a right adjoint is called right admissible in the Stacks Project, and a triangulated subcategory whose inclusion has a left adjoint is called left admissible (Tag 0FXD of {cite}`StacksProject`).

% formalisation-note

In Mathlib, Joël Riou formalises orthogonals of triangulated subcategories and their relation to local objects in `Mathlib/CategoryTheory/Triangulated/Orthogonal.lean`. The links do not cover {prf:ref}`thm-bousfield-localisation-of-triangulated-categories` and {prf:ref}`thm-localisation-triangle` and the examples.
