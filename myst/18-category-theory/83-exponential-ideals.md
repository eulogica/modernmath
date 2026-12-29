(sec-exponential-ideals)=
# Reflective subcategories of closed categories

A reflective subcategory of a closed monoidal category inherits a closed monoidal structure if it is closed under internal homs from arbitrary objects. Day's reflection theorem gives several equivalent forms of this condition. For Cartesian closed categories the condition says that the reflector preserves finite products, and then the subcategory is called an exponential ideal.

This applies to sheaves in the category of presheaves, to groupoids in the category of small categories, and to modules over a localisation of a commutative ring in the category of all modules over the ring. The page also contains the general relation between the preservation of exponentials by a functor and the behaviour of its left adjoint on products, which is called Frobenius reciprocity.

This page contains the following statements.

* {prf:ref}`thm-day-reflection` is Day's reflection theorem, and {prf:ref}`thm-reflective-monoidal-subcategories` constructs the monoidal structure of the subcategory.
* {prf:ref}`def-exponential-ideal` introduces exponential ideals, and {prf:ref}`thm-exponential-ideals` characterises them by the reflector.
* {prf:ref}`thm-frobenius-reciprocity-for-adjunctions` relates the preservation of exponentials to Frobenius reciprocity.
* {prf:ref}`ex-exponential-ideals` contains sheaves, groupoids, ordered sets, subterminal objects, and modules.

In what follows, $\mathcal A$ is a reflective full subcategory of a category $\mathcal C$ with the inclusion $R\colon\mathcal A\to\mathcal C$, the reflector $L\colon\mathcal C\to\mathcal A$, the unit $u\colon1_{\mathcal C}\Rightarrow RL$, and the counit $\varepsilon\colon LR\Rightarrow1_{\mathcal A}$, which is an isomorphism. An object $X$ of $\mathcal C$ is isomorphic to an object of $\mathcal A$ if and only if $u_X$ is an isomorphism.

## Day's reflection theorem

:::{prf:theorem} Day's reflection theorem
:label: thm-day-reflection

Let $\mathcal C$ be a closed braided monoidal category with the internal homs $[Y,Z]$, and let $\mathcal A$ be a reflective full subcategory. The following conditions are equivalent.

1. For all $Y\in\mathcal C$ and $Z\in\mathcal A$ the morphism $u\colon[Y,RZ]\to RL[Y,RZ]$ is an isomorphism, that is, $[Y,RZ]$ is isomorphic to an object of $\mathcal A$.
1. For all $Y\in\mathcal C$ and $Z\in\mathcal A$ the morphism $[u_Y,1]\colon[RLY,RZ]\to[Y,RZ]$ is an isomorphism.
1. For all $X,Y\in\mathcal C$ the morphism $L(u_X\otimes1_Y)\colon L(X\otimes Y)\to L(RLX\otimes Y)$ is an isomorphism.
1. For all $X,Y\in\mathcal C$ the morphism $L(u_X\otimes u_Y)\colon L(X\otimes Y)\to L(RLX\otimes RLY)$ is an isomorphism.

:::

:::{prf:proof}
For a morphism $f\colon X\to X'$ of $\mathcal C$ the morphism $L(f)$ is an isomorphism if and only if $\mathcal C(f,RZ)\colon\mathcal C(X',RZ)\to\mathcal C(X,RZ)$ is bijective for all $Z\in\mathcal A$, by the adjunction and the Yoneda lemma. In particular $L(u_X)$ is an isomorphism, because $\mathcal C(u_X,RZ)$ is bijective. We use $(*)$ for this criterion.

(1)$\Leftrightarrow$(3). Let $Z\in\mathcal A$. By adjunction $\mathcal C(u_X\otimes1_Y,RZ)$ corresponds to the map

$$
\mathcal C(u_X,[Y,RZ])\colon\mathcal C(RLX,[Y,RZ])\to\mathcal C(X,[Y,RZ]).
$$

If (1) holds, then this map is bijective for all $X$, and (3) follows by $(*)$. Conversely, let (3) hold and let $E=[Y,RZ]$. The map is bijective for $X=E$, so there is a morphism $r\colon RLE\to E$ with $ru_E=1_E$. The morphisms $u_Er$ and $1$ from $RLE$ to $RLE$ have the same composite with $u_E$. Hence they are equal, since $\mathcal C(u_E,RLE)$ is injective. So $u_E$ is an isomorphism.

(2)$\Leftrightarrow$(3). The morphism $[u_Y,1]$ is an isomorphism if and only if $\mathcal C(X,[u_Y,1])$ is bijective for all $X\in\mathcal C$. This map corresponds to $\mathcal C(1_X\otimes u_Y,RZ)$. So by $(*)$ the condition (2) says that $L(1_X\otimes u_Y)$ is an isomorphism for all $X$ and $Y$. By the naturality of the braiding this is equivalent to (3).

(3)$\Leftrightarrow$(4). If (3) holds, then $L(1_{RLX}\otimes u_Y)$ is an isomorphism by the braiding, and so is the composite $L(u_X\otimes u_Y)=L(1_{RLX}\otimes u_Y)\,L(u_X\otimes1_Y)$. Conversely, let (4) hold. We apply it to $RLX$ and $Y$. Since $u_{RLX}$ is an isomorphism, $L(1_{RLX}\otimes u_Y)$ is one. The same composite shows that $L(u_X\otimes1_Y)$ is an isomorphism.
:::

:::{prf:theorem} Monoidal reflective subcategories
:label: thm-reflective-monoidal-subcategories

Let the conditions of {prf:ref}`thm-day-reflection` hold. Then $\mathcal A$ is a closed braided monoidal category with the tensor product, the unit object, and the internal homs

$$
A\otimes_{\mathcal A}B=L(RA\otimes RB),\qquad L(I),\qquad[A,B]_{\mathcal A}=L[RA,RB].
$$

With the comparison maps $L(u_X\otimes u_Y)^{-1}\colon LX\otimes_{\mathcal A}LY\to L(X\otimes Y)$ and $1_{L(I)}$ the functor $L$ is braided and strong monoidal, and $u$ gives isomorphisms $[RA,RB]\cong R[A,B]_{\mathcal A}$. If $\mathcal C$ is symmetric, then so is $\mathcal A$.
:::

:::{prf:proof}
We define the associator $\alpha^{\mathcal A}$, the unitors, and the braiding $c^{\mathcal A}$ of $\mathcal A$ by the equations

$$
\begin{aligned}
\alpha^{\mathcal A}_{A,B,C}\,L(u_{RA\otimes RB}\otimes1_{RC})&=L(1_{RA}\otimes u_{RB\otimes RC})\,L(\alpha_{RA,RB,RC}),\\
\lambda^{\mathcal A}_A\,L(u_I\otimes1_{RA})&=\varepsilon_A\,L(\lambda_{RA}),\\
\rho^{\mathcal A}_A\,L(1_{RA}\otimes u_I)&=\varepsilon_A\,L(\rho_{RA}),\\
c^{\mathcal A}_{A,B}&=L(c_{RA,RB}).
\end{aligned}
$$

The morphisms on the left sides are isomorphisms by {prf:ref}`thm-day-reflection`, so these are natural isomorphisms.

Let $q\colon X\to RA$, $s\colon Y\to RB$, and $t\colon Z\to RC$ be morphisms of $\mathcal C$ whose transposes $LX\to A$, $LY\to B$, and $LZ\to C$ are isomorphisms. Then $L(q)$, $L(s)$, and $L(t)$ are isomorphisms. The transpose of

$$
q\bullet s=u_{RA\otimes RB}\,(q\otimes s)\colon X\otimes Y\to R(A\otimes_{\mathcal A}B)
$$

is $L(q\otimes s)$. It is an isomorphism: since $q=R(q')u_X$ for the transpose $q'$, we have $L(q\otimes s)=L(Rq'\otimes Rs')\,L(u_X\otimes u_Y)$. Moreover the definition of $\alpha^{\mathcal A}$ gives

$$
\begin{aligned}
\alpha^{\mathcal A}_{A,B,C}\,L\bigl((q\bullet s)\otimes t\bigr)&=\alpha^{\mathcal A}_{A,B,C}\,L(u\otimes1)\,L((q\otimes s)\otimes t)\\
&=L(1\otimes u)\,L(\alpha)\,L((q\otimes s)\otimes t)\\
&=L\bigl(q\otimes(s\bullet t)\bigr)\,L(\alpha_{X,Y,Z}).
\end{aligned}
$$

There are analogous equations for the unitors, with $u_I\colon I\to RL(I)$ as one of the morphisms, and for the braiding.

We apply this repeatedly, starting with the identities of the objects $RA_i$ and with $u_I$. For every bracketed product $P$ of objects $A_i$ of $\mathcal A$ and unit objects, let $P'$ be the corresponding product of the objects $RA_i$ and $I$ in $\mathcal C$. We obtain an isomorphism $\kappa_P\colon LP'\to P$, and the equations say that the structural isomorphisms of $\mathcal A$ and their tensor products with identities correspond under the $\kappa_P$ to the images under $L$ of those of $\mathcal C$. So the axioms for $\mathcal A$ follow from the axioms for $\mathcal C$. The equations with $q=u_X$, $s=u_Y$, and $t=u_Z$ are the axioms for the strong monoidal functor $L$, and they show that $L$ is braided.

Finally, for $A$, $B$, and $C$ in $\mathcal A$ we have natural bijections

$$
\begin{aligned}
\mathcal A(L(RA\otimes RB),C)&\cong\mathcal C(RA\otimes RB,RC)\cong\mathcal C(RA,[RB,RC])\\
&\cong\mathcal C(RA,RL[RB,RC])\cong\mathcal A(A,L[RB,RC]),
\end{aligned}
$$

where the third one is given by the isomorphism $u$ of {prf:ref}`thm-day-reflection`(1). So $\mathcal A$ is closed. If $c$ is a symmetry, then $c^{\mathcal A}$ is one.
:::

## Exponential ideals

:::{prf:definition} Exponential ideal
:label: def-exponential-ideal

Let $\mathcal C$ be a Cartesian closed category. A full subcategory $\mathcal A$ of $\mathcal C$ is an *exponential ideal* if for all objects $Y$ of $\mathcal C$ and $Z$ of $\mathcal A$ the exponential $Z^Y$ is isomorphic to an object of $\mathcal A$.
:::

:::{prf:theorem} Exponential ideals and reflectors
:label: thm-exponential-ideals

Let $\mathcal C$ be a Cartesian closed category, and let $\mathcal A$ be a reflective full subcategory with the reflector $L$. Then $\mathcal A$ is an exponential ideal if and only if $L$ preserves finite products. In this case $\mathcal A$ is Cartesian closed, and the inclusion $\mathcal A\to\mathcal C$ preserves finite products and exponentials.
:::

:::{prf:proof}
By {prf:ref}`def-reflective-subcategory` the inclusion $R$ creates limits. So $\mathcal A$ has finite products, and $R$ preserves them. In particular $L$ preserves the terminal object $1$, since $1$ is isomorphic to an object of $\mathcal A$.

The category $\mathcal C$ is a closed symmetric monoidal category with the Cartesian product. The condition (1) of {prf:ref}`thm-day-reflection` says that $\mathcal A$ is an exponential ideal. Let $X,Y\in\mathcal C$, and let $p\colon L(X\times Y)\to LX\times LY$ be the morphism whose components are the images of the projections. The composite

$$
X\times Y\xrightarrow{u}RL(X\times Y)\xrightarrow{R(p)}R(LX\times LY)\cong RLX\times RLY
$$

is $u_X\times u_Y$, by the naturality of $u$ with respect to the projections. The object $RLX\times RLY$ is isomorphic to an object of $\mathcal A$, and $L(u)$ is an isomorphism for every component of $u$. So $L(u_X\times u_Y)$ is an isomorphism if and only if $LR(p)$ is one, and this holds if and only if $p$ is an isomorphism. Hence the condition (4) says that $L$ preserves binary products.

If the conditions hold, then for $Y,Z\in\mathcal A$ the exponential $(RZ)^{RY}$ is isomorphic to $RE$ for an object $E$ of $\mathcal A$. Since $R$ is fully faithful and preserves products, $\mathcal A(X\times Y,Z)\cong\mathcal C(RX\times RY,RZ)\cong\mathcal C(RX,RE)\cong\mathcal A(X,E)$ for all $X\in\mathcal A$, so $E=Z^Y$ in $\mathcal A$.
:::

:::{prf:theorem} Frobenius reciprocity and exponentials
:label: thm-frobenius-reciprocity-for-adjunctions

Let $\mathcal C$ and $\mathcal D$ be Cartesian closed categories, let $F\colon\mathcal C\to\mathcal D$ be a functor that preserves finite products, and let $L\dashv F$ with the counit $\varepsilon$. For objects $Y$ and $Z$ of $\mathcal C$ and $B$ of $\mathcal D$ let

$$
k_{Y,Z}\colon F(Z^Y)\to F(Z)^{F(Y)},\qquad h_{B,Y}\colon L(B\times FY)\to L(B)\times Y
$$

be the morphism that corresponds to $F(Z^Y)\times F(Y)\cong F(Z^Y\times Y)\to F(Z)$, and the morphism with the components $L(\operatorname{pr}_1)$ and $\varepsilon_Y\,L(\operatorname{pr}_2)$.

1. Let $Y$ be an object of $\mathcal C$. The morphisms $k_{Y,Z}$ are isomorphisms for all $Z$ if and only if the morphisms $h_{B,Y}$ are isomorphisms for all $B$.
1. If $F$ is fully faithful and $L$ preserves binary products, then all morphisms $k_{Y,Z}$ and $h_{B,Y}$ are isomorphisms.

:::

:::{prf:proof}
(1) We have the bijections

$$
\begin{aligned}
\mathcal C(L(B)\times Y,Z)&\cong\mathcal C(L(B),Z^Y)\cong\mathcal D(B,F(Z^Y)),\\
\mathcal C(L(B\times FY),Z)&\cong\mathcal D(B\times FY,FZ)\cong\mathcal D(B,F(Z)^{F(Y)}).
\end{aligned}
$$

We show that composition with $h_{B,Y}$ from the first set to the second one corresponds to composition with $k_{Y,Z}$. Then the assertion follows from the Yoneda lemma in $\mathcal C$ and in $\mathcal D$. Let $g\colon L(B)\to Z^Y$ with the transpose $\hat g\colon B\to F(Z^Y)$. The morphism $k_{Y,Z}\hat g$ corresponds to

$$
B\times FY\xrightarrow{\hat g\times1}F(Z^Y)\times F(Y)\cong F(Z^Y\times Y)\xrightarrow{F(\mathrm{ev})}F(Z).
$$

The transpose of this morphism under $L\dashv F$ is $\mathrm{ev}\,w$, where $w\colon L(B\times FY)\to Z^Y\times Y$ is the transpose of the composite of the first two morphisms. The components of $w$ are the transposes of $\hat g\operatorname{pr}_1$ and $\operatorname{pr}_2$, so they are $g\,L(\operatorname{pr}_1)$ and $\varepsilon_YL(\operatorname{pr}_2)$. Hence $\mathrm{ev}\,w=\mathrm{ev}\,(g\times1_Y)\,h_{B,Y}$, and $\mathrm{ev}\,(g\times1_Y)\colon L(B)\times Y\to Z$ is the morphism that corresponds to $g$.

(2) The morphism $h_{B,Y}$ is the composite of the isomorphism $L(B\times FY)\cong L(B)\times LF(Y)$ and $1\times\varepsilon_Y$, and $\varepsilon_Y$ is an isomorphism, because $F$ is fully faithful. So (1) applies.
:::

:::{prf:example} Sheaves, groupoids, and modules
:label: ex-exponential-ideals

1. The sheaves on a small category with a Grothendieck topology are a reflective subcategory of the presheaves, and the associated sheaf functor preserves finite limits by {prf:ref}`thm-associated-sheaf`. The category of presheaves is Cartesian closed by {prf:ref}`thm-presheaf-exponentials`. So the sheaves are an exponential ideal: for a presheaf $P$ and a sheaf $F$ the presheaf $F^P$ is a sheaf.
1. If $\mathcal G$ is a groupoid, then the category of functors $\mathcal C\to\mathcal G$ is a groupoid for every small category $\mathcal C$. So the small groupoids are an exponential ideal in the category of small categories. By {prf:ref}`thm-exponential-ideals` the reflector, which sends $\mathcal C$ to the free groupoid $\mathrm{Gpd}(\mathcal C)$, preserves finite products. In the same way the preordered sets are an exponential ideal in the category of small categories.
1. The subterminal objects of a Cartesian closed category $\mathcal C$ form an exponential ideal. Indeed, if $U$ is subterminal, then two morphisms $X\to U^Y$ correspond to two morphisms $X\times Y\to U$, which are equal.
1. Let $R$ be a commutative ring and let $S\subseteq R$ be a multiplicative subset. The modules on which all elements of $S$ act bijectively form a reflective subcategory of the category of $R$-modules, with the reflector $M\mapsto S^{-1}M$. If $Z$ is such a module, then so is $\operatorname{Hom}_R(Y,Z)$ for every $R$-module $Y$. So the conditions of {prf:ref}`thm-day-reflection` hold. The tensor product of {prf:ref}`thm-reflective-monoidal-subcategories` is $S^{-1}(M\otimes_RN)$, which is the tensor product over the ring $S^{-1}R$.

:::

% history

Lack and Street attribute the reflection theorem to Day and extend it to skew monoidal categories, in which the associator and the unitors need not be invertible {cite:p}`LackStreet2015`. Garner and Lack recall the case of Cartesian closed categories, also with the attribution to Day, and use it for the localisations of toposes and quasitoposes (Section 3 of {cite}`GarnerLack2012Quasitoposes`). Garner and Streicher give a geometric morphism whose inverse image functor embeds a topos as an exponential ideal although the morphism is not locally connected {cite:p}`GarnerStreicher2021`.

% formalisation-note

In Mathlib, Day's reflection theorem is in `Mathlib/CategoryTheory/Monoidal/Braided/Reflection.lean` by Dagur Asgeirsson. Exponential ideals are in `Mathlib/CategoryTheory/Monoidal/Closed/Ideal.lean`, and the comparison of exponentials is in `Mathlib/CategoryTheory/Monoidal/Closed/Functor.lean`, both by Bhavik Mehta. Mathlib proves the reflection theorem for symmetric monoidal categories. The links do not cover the construction of the monoidal structure in {prf:ref}`thm-reflective-monoidal-subcategories` and {prf:ref}`ex-exponential-ideals`, whose third part is an instance without a name in Mathlib.
