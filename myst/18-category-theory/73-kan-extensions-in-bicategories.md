(sec-kan-extensions-in-bicategories)=
# Kan extensions in bicategories

A left Kan extension of a $1$-morphism $g$ along a $1$-morphism $f$ with the same source is the universal extension of $g$ to the target of $f$, up to a $2$-morphism. For example, for rings and bimodules the dual notion of a right Kan extension is given by groups of homomorphisms of modules.

The definition is that of Kan extensions of functors, written for an arbitrary bicategory. In a bicategory the arrows can be reversed, and so there is a second notion, the Kan lift, in which the two $1$-morphisms have the same target. Both notions describe adjunctions: a right adjoint is a Kan extension of the identity that is preserved by every $1$-morphism, and a left adjoint is a Kan lift with the same property.

This page contains the following statements.

* {prf:ref}`def-kan-extension-in-a-bicategory` introduces Kan extensions, and {prf:ref}`def-kan-lift-in-a-bicategory` Kan lifts.
* {prf:ref}`prop-kan-extensions-in-bicategories-basic` contains their uniqueness and their relation to adjoint functors, and {prf:ref}`prop-pasting-kan-extensions` treats extensions in two steps.
* {prf:ref}`thm-adjunctions-as-kan-extensions-in-bicategories` describes adjunctions by absolute Kan extensions and Kan lifts.
* {prf:ref}`prop-left-adjoints-preserve-kan-extensions-in-bicategories` shows that left adjoints preserve left Kan extensions.
* {prf:ref}`ex-kan-extensions-in-bicategories` computes right Kan extensions of bimodules.

In what follows, $\mathcal B$ is a bicategory with the objects $a$, $b$, $c$, $d$, and so on. We write composites of several $1$-morphisms without brackets and omit the associators and the unitors in formulas for $2$-morphisms. This is justified by {prf:ref}`cor-omission-of-associators`.

## Extensions and lifts

:::{prf:definition} Kan extension in a bicategory
:label: def-kan-extension-in-a-bicategory

Let $f\colon a\to b$ and $g\colon a\to c$ be $1$-morphisms of $\mathcal B$. A *left extension* of $g$ along $f$ is a $1$-morphism $h\colon b\to c$ with a $2$-morphism $\eta\colon g\Rightarrow hf$, its *unit*. It is a *left Kan extension* if for every left extension $(k,\beta)$ of $g$ along $f$ there is a unique $2$-morphism $\tau\colon h\Rightarrow k$ with

$$
(\tau f)\,\eta=\beta.
$$

A $1$-morphism $u\colon c\to d$ *preserves* the left Kan extension $(h,\eta)$ if $(uh,u\eta)$ is a left Kan extension of $ug$ along $f$. A left Kan extension is *absolute* if it is preserved by all $1$-morphisms with source $c$.

A *right Kan extension* of $g$ along $f$ is a left Kan extension of $g$ along $f$ in $\mathcal B^{\mathrm{co}}$. So it is a $1$-morphism $h\colon b\to c$ with a $2$-morphism $\varepsilon\colon hf\Rightarrow g$, its *counit*, such that for every $2$-morphism $\beta\colon kf\Rightarrow g$ there is a unique $\tau\colon k\Rightarrow h$ with $\varepsilon\,(\tau f)=\beta$.
:::

:::{prf:definition} Kan lift in a bicategory
:label: def-kan-lift-in-a-bicategory

Let $f\colon b\to a$ and $g\colon c\to a$ be $1$-morphisms of $\mathcal B$. A *left Kan lift* of $g$ along $f$ is a left Kan extension of $g$ along $f$ in $\mathcal B^{\mathrm{op}}$. So it is a $1$-morphism $h\colon c\to b$ with a $2$-morphism $\eta\colon g\Rightarrow fh$ such that for every $1$-morphism $k\colon c\to b$ and every $2$-morphism $\beta\colon g\Rightarrow fk$ there is a unique $2$-morphism $\tau\colon h\Rightarrow k$ with $(f\tau)\,\eta=\beta$. It is *absolute* if $(hu,\eta u)$ is a left Kan lift of $gu$ along $f$ for every $1$-morphism $u$ with target $c$. *Right Kan lifts* are left Kan lifts in $\mathcal B^{\mathrm{co}}$.
:::

In the $2$-category $\mathbf{Cat}$ the left and right Kan extensions are those of {prf:ref}`def-kan-extension`. All statements on left Kan extensions give statements on right Kan extensions and on Kan lifts, by their application to $\mathcal B^{\mathrm{co}}$ and $\mathcal B^{\mathrm{op}}$.

:::{prf:proposition} Basic properties of Kan extensions
:label: prop-kan-extensions-in-bicategories-basic

Let $f\colon a\to b$ and $g\colon a\to c$ be $1$-morphisms.

1. A left extension $(h,\eta)$ of $g$ along $f$ is a left Kan extension if and only if the maps

   $$
   \mathcal B(b,c)(h,k)\to\mathcal B(a,c)(g,kf),\qquad\tau\mapsto(\tau f)\,\eta,
   $$

   are bijective for all $k\colon b\to c$.
1. If $(h,\eta)$ and $(h',\eta')$ are left Kan extensions of $g$ along $f$, then there is a unique isomorphism $\tau\colon h\Rightarrow h'$ with $(\tau f)\eta=\eta'$.
1. Let $(h,\eta)$ be a left Kan extension of $g$ along $f$, and let $\varphi\colon f\Rightarrow f'$, $\gamma\colon g'\Rightarrow g$, and $\chi\colon h\Rightarrow h'$ be isomorphisms. Then $h'$ with the $2$-morphism $(\chi*\varphi)\,\eta\,\gamma$ is a left Kan extension of $g'$ along $f'$. If $(h,\eta)$ is absolute, then so is the new one.
1. The functor $f^*\colon\mathcal B(b,c)\to\mathcal B(a,c)$ has a left adjoint if and only if every $1$-morphism $a\to c$ has a left Kan extension along $f$. The left adjoint sends $g$ to its left Kan extension.

:::

:::{prf:proof}
(1) This is the definition.

(2) The universal properties give unique $2$-morphisms $\tau$ and $\tau'$ with $(\tau f)\eta=\eta'$ and $(\tau'f)\eta'=\eta$. Then $(\tau'\tau f)\eta=\eta$, and hence $\tau'\tau=1$ by the uniqueness. In the same way $\tau\tau'=1$.

(3) The map in (1) for the new extension is $\tau\mapsto(\tau f')(\chi*\varphi)\eta\gamma=(k\varphi)\bigl((\tau\chi)f\bigr)\eta\,\gamma$. It is the composite of the bijection $\tau\mapsto\tau\chi$, of the bijection in (1) for $(h,\eta)$, and of the composition with the isomorphisms $k\varphi$ and $\gamma$. For the last statement we apply this to $(uh,u\eta)$ and to $u\chi$ and $u\gamma$.

(4) A left Kan extension of $g$ along $f$ is a universal arrow from $g$ to the functor $f^*$. So the claim is {prf:ref}`prop-adjoint-universal-arrows`.
:::

:::{prf:proposition} Extensions in two steps
:label: prop-pasting-kan-extensions

Let $f\colon a\to b$, $f'\colon b\to b'$, and $g\colon a\to c$ be $1$-morphisms, and let $(h,\eta)$ be a left Kan extension of $g$ along $f$. Let $(k,\theta)$ be a left extension of $h$ along $f'$. Then $(k,\theta)$ is a left Kan extension of $h$ along $f'$ if and only if $(k,(\theta f)\eta)$ is a left Kan extension of $g$ along $f'f$. If $(h,\eta)$ is absolute, then the same equivalence holds for absolute left Kan extensions.
:::

:::{prf:proof}
For every $m\colon b'\to c$ the map $\tau\mapsto(\tau f'f)(\theta f)\eta$ is the composite

$$
\mathcal B(b',c)(k,m)\to\mathcal B(b,c)(h,mf')\to\mathcal B(a,c)(g,mf'f)
$$

of $\tau\mapsto(\tau f')\theta$ and of $\sigma\mapsto(\sigma f)\eta$. The second map is bijective by {prf:ref}`prop-kan-extensions-in-bicategories-basic`(1). So the first one is bijective if and only if the composite is. If $(h,\eta)$ is absolute, then we apply this to $(uh,u\eta)$ and $(uk,u\theta)$ for all $u$ with source $c$.
:::

## Adjunctions

:::{prf:theorem} Adjunctions as Kan extensions and Kan lifts
:label: thm-adjunctions-as-kan-extensions-in-bicategories

Let $\mathcal B$ be a bicategory.

1. Let $f\dashv g$ be an adjunction with $f\colon a\to b$ and with the unit $\eta$. Then $(g,\eta)$ is an absolute left Kan extension of $1_a$ along $f$, and $(f,\eta)$ is an absolute left Kan lift of $1_a$ along $g$.
1. Let $f\colon a\to b$ be a $1$-morphism, and let $(g,\eta)$ be a left Kan extension of $1_a$ along $f$ that is preserved by $f$. Then $f\dashv g$ is an adjunction with the unit $\eta$.
1. Let $g\colon b\to a$ be a $1$-morphism, and let $(f,\eta)$ be a left Kan lift of $1_a$ along $g$ such that $(fg,\eta g)$ is a left Kan lift of $g$ along $g$. Then $f\dashv g$ is an adjunction with the unit $\eta$.

In particular, $f$ has a right adjoint if and only if $1_a$ has an absolute left Kan extension along $f$, and also if and only if $1_a$ has a left Kan extension along $f$ that $f$ preserves.
:::

:::{prf:proof}
(1) Let $u\colon a\to d$ be a $1$-morphism. By {prf:ref}`prop-adjunction-transposes`(2) the maps $\mathcal B(b,d)(ug,k)\to\mathcal B(a,d)(u,kf)$, $\tau\mapsto(\tau f)(u\eta)$, are bijective. So $(ug,u\eta)$ is a left Kan extension of $u$ along $f$. The second statement is the first one for the adjunction $g\dashv f$ in $\mathcal B^{\mathrm{op}}$, which has the unit $\eta$.

(2) By assumption $(fg,f\eta)$ is a left Kan extension of $f$ along $f$. So the identity of $f$ gives a unique $\varepsilon\colon fg\Rightarrow1_b$ with $(\varepsilon f)(f\eta)=1_f$. The $2$-morphism $\tau=(g\varepsilon)(\eta g)\colon g\Rightarrow g$ satisfies

$$
(\tau f)\,\eta=(g\varepsilon f)(\eta gf)\,\eta=(g\varepsilon f)(gf\eta)\,\eta=\eta .
$$

So $\tau=1_g$ by the uniqueness in the universal property of $(g,\eta)$. This is the other triangle identity.

(3) This is (2) in $\mathcal B^{\mathrm{op}}$.
:::

:::{prf:proposition} Left adjoints preserve left Kan extensions
:label: prop-left-adjoints-preserve-kan-extensions-in-bicategories

Let $(h,\eta)$ be a left Kan extension of $g\colon a\to c$ along $f\colon a\to b$, and let $u\colon c\to d$ be a $1$-morphism with a right adjoint. Then $(uh,u\eta)$ is a left Kan extension of $ug$ along $f$.
:::

:::{prf:proof}
Let $u\dashv v$ with the unit $\iota$. For $k\colon b\to d$ we have the bijections

$$
\mathcal B(b,d)(uh,k)\cong\mathcal B(b,c)(h,vk)\cong\mathcal B(a,c)(g,vkf)\cong\mathcal B(a,d)(ug,kf)
$$

of {prf:ref}`prop-adjunction-transposes`(1) and {prf:ref}`prop-kan-extensions-in-bicategories-basic`(1). The first two send $\tau$ to $(v\tau)(\iota h)$ and then to $(v\tau f)(\iota hf)\eta=(v\tau f)(vu\eta)(\iota g)$. This is also the image of $(\tau f)(u\eta)$ under the inverse of the third bijection. So the composite is $\tau\mapsto(\tau f)(u\eta)$, and the claim follows from {prf:ref}`prop-kan-extensions-in-bicategories-basic`(1).
:::

:::{prf:example} Kan extensions of bimodules
:label: ex-kan-extensions-in-bicategories

Consider the bicategory of bimodules in {prf:ref}`ex-bicategories`. Let $M$ be an $(S,R)$-bimodule and $N$ a $(T,R)$-bimodule, regarded as $1$-morphisms $R\to S$ and $R\to T$. Let $\mathrm{Hom}_R(M,N)$ be the group of homomorphisms of right $R$-modules, which is a $(T,S)$-bimodule with $(t\varphi s)(m)=t\varphi(sm)$. For every $(T,S)$-bimodule $K$ the homomorphisms $K\otimes_SM\to N$ of $(T,R)$-bimodules correspond to the homomorphisms $K\to\mathrm{Hom}_R(M,N)$ of $(T,S)$-bimodules. So
$\mathrm{Hom}_R(M,N)$ with the evaluation $\mathrm{Hom}_R(M,N)\otimes_SM\to N$ is a right Kan extension of $N$ along $M$.

In the same way, if $M$ is an $(S,R)$-bimodule and $N$ an $(S,T)$-bimodule, then the group of homomorphisms $M\to N$ of left $S$-modules is a right Kan lift of $N$ along $M$. By the dual form of {prf:ref}`thm-adjunctions-as-kan-extensions-in-bicategories`, the bimodule $M$ has a left adjoint if and only if $\mathrm{Hom}_R(M,R)$ is a right Kan extension of $R$ along $M$ that is preserved by $M$.
:::

% history

Extensions in a $2$-category that need not be computed by colimits are treated in Lack's survey, which refers for extensions and liftings to a paper of Street and Walters of 1978 {cite:p}`StreetWalters1978` (Sections 2.2 and 2.4 of {cite}`Lack2010`). In the survey the left Kan extensions and left Kan lifts of this page are called left extensions and left liftings. It states that a right extension or a right lifting of an identity belongs to an adjunction if and only if it is absolute (Section 2.2 of {cite}`Lack2010`). For functors, Riehl's book contains the description of adjunctions by absolute Kan extensions and the fact that left adjoints preserve left Kan extensions (Proposition 6.5.2 and Lemma 6.3.2 of {cite}`Riehl2016`). The proofs on this page are the same as for functors, since these use only the equations that hold in every bicategory.

% formalisation-note

In Mathlib, Kan extensions and Kan lifts in bicategories are by Yuma Mizuno. They are defined in `Mathlib/CategoryTheory/Bicategory/Extension.lean` and `Mathlib/CategoryTheory/Bicategory/Kan/IsKan.lean`, and `Mathlib/CategoryTheory/Bicategory/Kan/Adjunction.lean` contains the relation to adjunctions. The file `Mathlib/CategoryTheory/Bicategory/Kan/HasKan.lean` treats the existence and the preservation of left Kan extensions and left Kan lifts. The links do not cover
{prf:ref}`ex-kan-extensions-in-bicategories`.
