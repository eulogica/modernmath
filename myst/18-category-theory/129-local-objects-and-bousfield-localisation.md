(sec-local-objects-and-bousfield-localisation)=
# Local objects and Bousfield localisation

An object of a category is local with respect to a class of arrows if it cannot distinguish the source from the target of these arrows. A Bousfield localisation is a localisation with a right adjoint. It identifies the localised category with the full subcategory of the local objects. For example, let $S$ be a multiplicatively closed subset of a commutative ring $R$. An $R$-module is local with respect to the multiplications $s\colon R\to R$ with $s\in S$ if and only if the elements of $S$ act on it by bijections. So the local modules are the modules over $S^{-1}R$.

This page contains the following statements.

* {prf:ref}`def-local-object` introduces local objects and local equivalences, and {prf:ref}`prop-properties-of-local-equivalences` describes their properties.
* {prf:ref}`thm-local-objects-and-reflective-subcategories` describes local objects and local equivalences for a reflective subcategory.
* {prf:ref}`thm-calculus-of-fractions-from-an-adjunction` derives a calculus of fractions from a pair of adjoint functors.
* {prf:ref}`prop-morphisms-to-local-objects` characterises local objects by the arrows in the localised category.
* {prf:ref}`thm-existence-of-bousfield-localisations` gives conditions for a localisation to have a right adjoint.
* {prf:ref}`thm-localisation-endofunctors` describes Bousfield localisations by endofunctors.
* {prf:ref}`ex-local-objects` contains examples.

We enlarge the universe so that the arrows between two objects form a set in all categories on this page ({prf:ref}`rem-foundations`). Notions of adjunctions are as on [](#sec-adjunctions).

:::{prf:definition} Local objects and local equivalences
:label: def-local-object

Let $\mathcal C$ be a category. An arrow $s\colon Y\to Y'$ and an object $Z$ of $\mathcal C$ are *orthogonal* if the map

$$
\mathcal C(Y',Z)\longrightarrow\mathcal C(Y,Z),\qquad g\mapsto gs,
$$

is bijective. Let $W$ be a class of arrows of $\mathcal C$. An object $Z$ is *$W$-local* if it is orthogonal to all elements of $W$. Let $P$ be a class of objects of $\mathcal C$. An arrow is a *$P$-local equivalence* if it is orthogonal to all elements of $P$. Dually, the *$W$-colocal* objects and the *$P$-colocal equivalences* are the $W^{\mathrm{op}}$-local objects and the $P$-local equivalences of $\mathcal C^{\mathrm{op}}$.
:::

:::{prf:proposition} Properties of local equivalences
:label: prop-properties-of-local-equivalences

Let $\mathcal C$ be a category, $P$ a class of objects, and $W$ a class of arrows of $\mathcal C$.

1. All elements of $P$ are $W$-local if and only if all elements of $W$ are $P$-local equivalences. In particular, all elements of $P$ are local for the class of $P$-local equivalences, and all elements of $W$ are local equivalences for the class of $W$-local objects.
1. The class of $P$-local equivalences contains all isomorphisms. If two of the arrows $s$, $t$, and $ts$ are $P$-local equivalences, then so is the third.
1. A $P$-local equivalence between two elements of $P$ is an isomorphism.
1. The class of $P$-local equivalences is closed under retracts, pushouts, coproducts, and transfinite compositions. More generally, let $\tau\colon F\to F'$ be a natural transformation of diagrams of the same shape in $\mathcal C$ that have colimits. If all components of $\tau$ are $P$-local equivalences, then so is $\mathrm{colim}\,F\to\mathrm{colim}\,F'$.
1. The class of $W$-local objects is closed under retracts and under all limits that exist in $\mathcal C$.

:::

:::{prf:proof}
Assertion (1) is the definition, and (2) follows from the corresponding properties of bijective maps.

(3) Let $s\colon X\to X'$ be a $P$-local equivalence with $X,X'\in P$. There is an arrow $t\colon X'\to X$ with $ts=1_X$. Then $sts=s=1_{X'}s$, and hence $st=1_{X'}$.

(4) A retract of a bijective map is bijective. For $Z\in P$ the map induced by $\mathrm{colim}\,F\to\mathrm{colim}\,F'$ on the arrows to $Z$ is the limit of the maps $\mathcal C(F'j,Z)\to\mathcal C(Fj,Z)$ by {prf:ref}`thm-limits-representable`. So it is bijective if all these maps are. This contains the case of coproducts. For a pushout $Y'\sqcup_YA$ of $s\colon Y\to Y'$ along $a\colon Y\to A$, the map from $\mathcal C(Y'\sqcup_YA,Z)$ to $\mathcal C(A,Z)$ is the pullback of the bijection $\mathcal C(Y',Z)\to\mathcal C(Y,Z)$ along the map $\mathcal C(A,Z)\to\mathcal C(Y,Z)$. So it is bijective. Let $X\colon\lambda\to\mathcal C$ be a $\lambda$-sequence with a colimit $X_\lambda$ such that all arrows $X_\alpha\to X_{\alpha+1}$ are $P$-local equivalences. By transfinite induction $\mathcal C(X_\alpha,Z)\to\mathcal C(X_0,Z)$ is bijective for all $\alpha\le\lambda$. For a limit ordinal $\alpha$, and for $\alpha=\lambda$, the set $\mathcal C(X_\alpha,Z)$ is the limit of the sets $\mathcal C(X_\beta,Z)$ with $\beta<\alpha$, which are all identified with $\mathcal C(X_0,Z)$.

(5) Let $s\colon Y\to Y'$ belong to $W$. By {prf:ref}`thm-limits-representable` the map $\mathcal C(Y',\lim G)\to\mathcal C(Y,\lim G)$ is the limit of the maps $\mathcal C(Y',Gj)\to\mathcal C(Y,Gj)$. For a retract of an object $Z$ the map is a retract of the map for $Z$.
:::

:::{prf:theorem} Local objects and reflective subcategories
:label: thm-local-objects-and-reflective-subcategories

Let $F\colon\mathcal C\to\mathcal D$ be left adjoint to a fully faithful functor $G\colon\mathcal D\to\mathcal C$ with unit $\eta$. Let $P$ be the class of the objects $GY$ for the objects $Y$ of $\mathcal D$.

1. An arrow of $\mathcal C$ is a $P$-local equivalence if and only if $F$ inverts it. For example, all arrows $\eta_X\colon X\to GFX$ are $P$-local equivalences.
1. The functor $F$ is a localisation of $\mathcal C$ at the $P$-local equivalences.
1. For an object $X$ of $\mathcal C$ the following conditions are equivalent.
   1. The object $X$ is local for the class of all arrows that $F$ inverts.
   1. For all objects $Y$ of $\mathcal C$ the map $\mathcal C(GFY,X)\to\mathcal C(Y,X)$, $g\mapsto g\eta_Y$, is bijective.
   1. The arrow $\eta_X\colon X\to GFX$ is an isomorphism.
   1. For all objects $Y$ of $\mathcal C$ the map $\mathcal C(Y,X)\to\mathcal D(FY,FX)$, $f\mapsto Ff$, is bijective.
   1. The object $X$ is isomorphic to an element of $P$.

:::

:::{prf:proof}
(1) Let $s\colon X\to X'$ be an arrow of $\mathcal C$. The map $\mathcal C(X',GY)\to\mathcal C(X,GY)$ is identified with the map $\mathcal D(FX',Y)\to\mathcal D(FX,Y)$ given by $F(s)$. By the Yoneda lemma, this is bijective for all $Y$ if and only if $F(s)$ is an isomorphism. The counit $\epsilon$ is an isomorphism by {prf:ref}`thm-localisation-by-adjoint-functors`, and $\epsilon_{FX}F(\eta_X)=1$. So $F(\eta_X)$ is an isomorphism.

(2) This is {prf:ref}`thm-localisation-by-adjoint-functors` together with (1).

(3) By (1), (a) implies (b). Suppose that (b) holds. There is an arrow $\varphi\colon GFX\to X$ with $\varphi\eta_X=1_X$. Then $\eta_X\varphi\eta_X=\eta_X$. Since $\eta_X$ is a $P$-local equivalence and $GFX\in P$, we find that $\eta_X\varphi=1$. So (c) holds. The composite of the map in (d) with the bijection $\mathcal D(FY,FX)\cong\mathcal C(Y,GFX)$ is $f\mapsto\eta_Xf$. By the Yoneda lemma, (c) and (d) are equivalent. Clearly (c) implies (e). By (1) the elements of $P$ are local for the arrows that $F$ inverts, and hence (e) implies (a).
:::

:::{prf:theorem} Calculus of fractions from an adjunction
:label: thm-calculus-of-fractions-from-an-adjunction

Let $F\colon\mathcal C\to\mathcal D$ be left adjoint to $G\colon\mathcal D\to\mathcal C$ with unit $\eta$. Let $W$ be a class of arrows of $\mathcal C$ that contains all identities, is closed under composition, contains all arrows $\eta_X$, and is inverted by $F$. Then $W$ admits a left calculus of fractions. In particular, if $G$ is fully faithful, then the class of all arrows that $F$ inverts admits a left calculus of fractions. Dually, if $F$ is fully faithful, then the class of all arrows of $\mathcal D$ that $G$ inverts admits a right calculus of fractions.
:::

:::{prf:proof}
Let $A\xleftarrow{s}Y\xrightarrow{g}B$ be a right fraction with $s\in W$. Let $b=\eta_B\colon B\to GFB$ and $a=G(F(g)F(s)^{-1})\,\eta_A\colon A\to GFB$. The naturality of $\eta$ gives

$$
as=G(F(g)F(s)^{-1})\,GF(s)\,\eta_Y=GF(g)\,\eta_Y=\eta_Bg=bg,
$$

and $b\in W$. This is the square axiom. For the cancellation axiom let $u,v\colon A\to B$ satisfy $us=vs$ with $s\in W$. Then $F(u)F(s)=F(v)F(s)$, and hence $F(u)=F(v)$. So $\eta_Bu=GF(u)\eta_A=GF(v)\eta_A=\eta_Bv$, and we can take $t=\eta_B$. If $G$ is fully faithful, then $F$ inverts all $\eta_X$ by {prf:ref}`thm-local-objects-and-reflective-subcategories`(1).
:::

:::{prf:proposition} Arrows to local objects
:label: prop-morphisms-to-local-objects

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows. An object $X$ of $\mathcal C$ is $W$-local if and only if the map

$$
\mathcal C(Y,X)\longrightarrow\mathcal D(LY,LX),\qquad f\mapsto L(f),
$$

is bijective for every object $Y$ of $\mathcal C$.
:::

:::{prf:proof}
Suppose that the maps are bijective, and let $s\colon Y\to Y'$ belong to $W$. They identify the map $\mathcal C(Y',X)\to\mathcal C(Y,X)$ given by $s$ with the map $\mathcal D(LY',LX)\to\mathcal D(LY,LX)$ given by the isomorphism $L(s)$. So $X$ is $W$-local.

Conversely, let $X$ be $W$-local. The functor $\mathcal C(-,X)\colon\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ inverts $W^{\mathrm{op}}$, and $L^{\mathrm{op}}$ is a localisation at $W^{\mathrm{op}}$ by {prf:ref}`prop-localisations-and-equivalences`(3). By {prf:ref}`thm-categorical-localisation-universal-property` there are a functor $H\colon\mathcal D^{\mathrm{op}}\to\mathbf{Set}$ and natural bijections $\theta_Y\colon\mathcal C(Y,X)\to H(LY)$. The maps in the statement are the components of a natural transformation from $\mathcal C(-,X)$ to $\mathcal D(L-,LX)$. So by the same theorem there is a natural transformation $\sigma\colon H\to\mathcal D(-,LX)$ with $\sigma_{LY}\theta_Y(f)=L(f)$. Let $x=\theta_X(1_X)\in H(LX)$, and let $\tau\colon\mathcal D(-,LX)\to H$ be the natural transformation $\varphi\mapsto H(\varphi)(x)$. Then $\sigma\tau$ maps $1_{LX}$ to $\sigma(x)=L(1_X)=1_{LX}$. Hence $\sigma\tau=1$ by the Yoneda lemma. For $f\colon Y\to X$ we have $\tau_{LY}(L(f))=H(L(f))(x)=\theta_Y(f)$ by the naturality of $\theta$. So $\tau_{LY}\sigma_{LY}\theta_Y=\theta_Y$, and $\tau_{LY}\sigma_{LY}=1$. Hence $\sigma_{LY}$ and $\sigma_{LY}\theta_Y$ are bijective.
:::

:::{prf:theorem} Existence of Bousfield localisations
:label: thm-existence-of-bousfield-localisations

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows. The following conditions are equivalent.

1. The functor $L$ has a right adjoint.
1. For every object $X$ of $\mathcal C$ there is an arrow $X\to X'$ to a $W$-local object $X'$ that $L$ inverts.
1. The full subcategory of the $W$-local objects is reflective in $\mathcal C$, and $L$ inverts the arrows $X\to X'$ of the reflections.

If these conditions hold, then $L$ is called a *Bousfield localisation*. In this case the right adjoint $R$ of $L$ is fully faithful, and it is an equivalence from $\mathcal D$ to the full subcategory of the $W$-local objects. The arrows that $L$ inverts are the local equivalences for the class of $W$-local objects.
:::

:::{prf:proof}
Suppose that $L$ has a right adjoint $R$ with unit $\eta$. By {prf:ref}`thm-localisation-by-adjoint-functors` it is fully faithful, and $L$ inverts the arrows $\eta_X\colon X\to RLX$. By {prf:ref}`thm-local-objects-and-reflective-subcategories` the objects $RZ$ are local for all arrows that $L$ inverts, and in particular for $W$. So (2) holds. Let $X$ be $W$-local. For all $Y$ the map $\mathcal C(Y,X)\to\mathcal D(LY,LX)$ is bijective by {prf:ref}`prop-morphisms-to-local-objects`. So $X$ satisfies condition (d) of {prf:ref}`thm-local-objects-and-reflective-subcategories`(3), and $\eta_X$ is an isomorphism. Hence the $W$-local objects are the objects isomorphic to an object $RZ$. So $R$ is an equivalence onto the full subcategory of the $W$-local objects, and this subcategory is reflective with the arrows $\eta_X$ as reflections. This proves (3) and the first two of the last assertions. The remaining one is {prf:ref}`thm-local-objects-and-reflective-subcategories`(1), because the class of local equivalences does not change if a class of objects is closed under isomorphisms.

Clearly (3) implies (2). Suppose that (2) holds. Every object of $\mathcal D$ is isomorphic to an object $LX$. Let $u\colon X\to X'$ be an arrow as in (2). For all objects $Y$ of $\mathcal C$ we have bijections

$$
\mathcal D(LY,LX)\cong\mathcal D(LY,LX')\cong\mathcal C(Y,X'),
$$

by $L(u)$ and by {prf:ref}`prop-morphisms-to-local-objects`, which are natural in $Y$. By {prf:ref}`prop-adjoint-universal-arrows`, in its dual form, $L$ has a right adjoint.
:::

:::{prf:theorem} Localisations as endofunctors
:label: thm-localisation-endofunctors

Let $T\colon\mathcal C\to\mathcal C$ be a functor, and let $\eta\colon1_{\mathcal C}\to T$ be a natural transformation. The following conditions are equivalent.

1. We have $T\eta=\eta T$, and this natural transformation $T\to T^2$ is an isomorphism.
1. There are a functor $F\colon\mathcal C\to\mathcal D$ with a fully faithful right adjoint $G$ and an isomorphism $T\cong GF$ that maps $\eta$ to the unit of the adjunction.
1. For every object $X$ of $\mathcal C$ the arrow $\eta_{TX}$ is an isomorphism, and for every object $Y$ for which $\eta_Y$ is an isomorphism the map $\mathcal C(TX,Y)\to\mathcal C(X,Y)$, $g\mapsto g\eta_X$, is bijective.

In this case the full subcategory of the objects $X$ for which $\eta_X$ is an isomorphism is reflective in $\mathcal C$ with the reflector $T$ and the unit $\eta$. Every reflective subcategory that is closed under isomorphisms arises in this way.
:::

:::{prf:proof}
Suppose that (1) holds. Then $\eta_{TX}$ is an isomorphism for all $X$. Let $\eta_Y$ be an isomorphism. For $f\colon X\to Y$ the arrow $g=\eta_Y^{-1}T(f)$ satisfies $g\eta_X=\eta_Y^{-1}\eta_Yf=f$. If $g\eta_X=g'\eta_X$, then $T(g)=T(g')$, since $T(\eta_X)$ is an isomorphism. So $\eta_Yg=T(g)\eta_{TX}=T(g')\eta_{TX}=\eta_Yg'$, and $g=g'$. This proves (3).

Suppose that (3) holds, and let $\mathcal D$ be the full subcategory of the objects $Y$ for which $\eta_Y$ is an isomorphism. It contains all objects $TX$. By (3) the functor $T\colon\mathcal C\to\mathcal D$ is left adjoint to the inclusion with unit $\eta$. This proves (2) and the first of the last assertions.

Suppose that (2) holds. We may assume that $T=GF$ and that $\eta$ is the unit. By {prf:ref}`thm-localisation-by-adjoint-functors` the counit $\epsilon$ is an isomorphism. The triangle identities say that $F\eta$ and $\eta G$ are inverse to $\epsilon F$ and $G\epsilon$. So $GF\eta=(G\epsilon F)^{-1}=\eta GF$. This proves (1). The last assertion is the case in which $G$ is the inclusion of a reflective subcategory, because then the objects of the subcategory are those for which $\eta_X$ is an isomorphism by {prf:ref}`thm-local-objects-and-reflective-subcategories`(3).
:::

:::{prf:example} Local objects
:label: ex-local-objects

1. Let $S$ be a multiplicatively closed subset of a commutative ring $R$. The modules on which $S$ acts by bijections are the local objects for the multiplications $s\colon R\to R$ with $s\in S$. They form a reflective subcategory of the category of $R$-modules with the reflector $M\mapsto S^{-1}M$.
1. Let $\mathcal S$ be a set of arrows of a locally presentable category. By {prf:ref}`thm-orthogonality-reflective` the $\mathcal S$-local objects form a reflective subcategory. The reflector is the localisation at the local equivalences for the class of $\mathcal S$-local objects.
1. Let $(\mathcal C,J)$ be a site. A presheaf $F$ on $\mathcal C$ is a sheaf if and only if it is local for the inclusions $R\to\mathcal C(-,X)$ of the covering sieves $R$ of the objects $X$. By {prf:ref}`thm-associated-sheaf` the associated sheaf functor is a Bousfield localisation.
1. A localisation need not have a right adjoint. Let $\mathcal C$ be the category of finitely generated abelian groups, and let $W$ be the class of the homomorphisms with a finite kernel and a finite cokernel. Let $X$ be a $W$-local object. The multiplication by $n\ge1$ on $\mathbb Z$ belongs to $W$. So the multiplication by $n$ on $X$ is bijective for all $n\ge1$, and hence $X=0$. If the localisation $L$ at $W$ had a right adjoint, then all objects $LX$ would be isomorphic to $L0$ by {prf:ref}`thm-existence-of-bousfield-localisations`. But the functor $X\mapsto X\otimes\mathbb Q$ inverts $W$, and it does not map $\mathbb Z$ to $0$.

:::

% history

The characterisation of the localisations with a right adjoint is contained in the work of Gabriel and Zisman on the calculus of fractions, to which Krause refers (Proposition 2.3.1 and Section 2.11 of {cite}`Krause2010`). The name refers to Bousfield, who studied localisations of the category of spectra with respect to homology theories in 1979. Krause explains that in stable homotopy theory it is common to regard localisations as endofunctors, as in the work of Bousfield, and that this explains the term Bousfield localisation (Section 4.17 of {cite}`Krause2010`). The statements on local objects on this page follow Krause's survey (Sections 2.3 to 2.6 and 3.2 of {cite}`Krause2010`). The survey proves the statements on the arrows into local objects and on the existence of a right adjoint for classes with a calculus of left fractions.

% formalisation-note

In Mathlib, Joël Riou defines local objects and local equivalences in the file `Mathlib/CategoryTheory/Localization/Bousfield.lean`, with their closure properties and the description of the local equivalences for a fully faithful right adjoint. The closure under transfinite compositions is in the file `BousfieldTransfiniteComposition.lean`, and the calculus of fractions in the file `OfAdjunction.lean`. The links do not cover {prf:ref}`thm-existence-of-bousfield-localisations` and {prf:ref}`thm-localisation-endofunctors`, {prf:ref}`prop-morphisms-to-local-objects`, and the examples.
