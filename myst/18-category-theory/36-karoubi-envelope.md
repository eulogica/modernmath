(sec-karoubi-envelope)=
# Idempotents and the Karoubi envelope

An idempotent matrix is the projection of a vector space to a subspace, and it is determined by its image and its kernel. In a category, an idempotent is an endomorphism $e$ with $ee=e$, and it splits if it is the
projection of an object to a retract of this object.

Idempotents do not split in every category. The free modules of finite rank over a ring are an example: the image of an idempotent matrix is a projective module, which need not be free. The Karoubi envelope adds to a category an object for
each idempotent, and it is the universal category in which the idempotents of the given category split. For the free modules of finite rank it gives the finitely generated projective modules.

This page contains the following statements.

* {prf:ref}`def-split-idempotent` describes idempotents, retracts, and idempotent complete categories.
* {prf:ref}`prop-split-idempotent` characterises split idempotents by equalisers and coequalisers.
* {prf:ref}`prop-idempotents-additive` describes idempotents in preadditive categories.
* {prf:ref}`def-karoubi-envelope` describes the Karoubi envelope, and {prf:ref}`thm-karoubi-envelope` gives its basic properties.
* {prf:ref}`thm-karoubi-universal` gives its universal property, and {prf:ref}`cor-karoubi-characterisation` characterises it.
* {prf:ref}`prop-karoubi-functor-category` describes idempotents in functor categories.
* {prf:ref}`prop-karoubi-additive` describes the envelope of an additive category.
* {prf:ref}`ex-karoubi` describes the envelope of some categories.

:::{prf:definition} Split idempotents and idempotent complete categories
:label: def-split-idempotent

Let $\mathcal C$ be a category.

1. An *idempotent* of an object $X$ is a morphism $e\colon X\to X$ with $ee=e$.
1. An object $Y$ is a *retract* of $X$ if there are morphisms $i\colon Y\to X$ and $r\colon X\to Y$ with $ri=1_Y$. Then $ir$ is an idempotent of $X$, because $irir=ir$.
1. An idempotent $e$ of $X$ *splits* if $e=ir$ for some $i\colon Y\to X$ and $r\colon X\to Y$ with $ri=1_Y$. The triple $(Y,i,r)$ is a *splitting* of $e$.
1. The category $\mathcal C$ is *idempotent complete* if every idempotent of $\mathcal C$ splits. Such a category is also called *Karoubian* or *Cauchy complete*.
:::

:::{prf:proposition} Splittings as equalisers and coequalisers
:label: prop-split-idempotent

Let $e\colon X\to X$ be an idempotent of a category $\mathcal C$. The following conditions are equivalent.

1. The idempotent $e$ splits.
1. The morphisms $e$ and $1_X$ have an equaliser.
1. The morphisms $e$ and $1_X$ have a coequaliser.

If $(Y,i,r)$ is a splitting of $e$, then $i$ is an equaliser of $e$ and $1_X$, and $r$ is a coequaliser of $e$ and $1_X$. In particular, a splitting is unique up to a unique isomorphism, every functor preserves this
equaliser and this coequaliser, and $\mathcal C$ is idempotent complete if and only if $\mathcal C^{\mathrm{op}}$ is.
:::

:::{prf:proof}
Let $(Y,i,r)$ be a splitting. Then $ei=iri=i$. If $eh=h$, then $h=i(rh)$, and $rh$ is the only morphism $k$ with $ik=h$, because $ik=h$ gives $k=rik=rh$. So $i$ is an equaliser of $e$ and $1_X$. Dually, $r$ is a coequaliser.

Let $i\colon Y\to X$ be an equaliser of $e$ and $1_X$. Since $ee=e$, there is a unique $r\colon X\to Y$ with $ir=e$. Then $iri=ei=i$, and hence $ri=1_Y$, as $i$ is a monomorphism. So $(Y,i,r)$ is a splitting of $e$. The argument for a coequaliser is
dual.

If $(Y,i,r)$ and $(Y',i',r')$ are splittings of $e$, then the uniqueness of equalisers gives a unique isomorphism $t\colon Y\to Y'$ with $i't=i$, and $i'tr=ir=e=i'r'$ gives $tr=r'$. If $F$ is a functor, then $(FY,Fi,Fr)$ is a splitting of $Fe$, so $Fi$ and $Fr$ are an
equaliser and a coequaliser of $Fe$ and $1_{FX}$. The last statement holds because the definition of a splitting is self-dual.
:::

:::{prf:proposition} Idempotents in preadditive categories
:label: prop-idempotents-additive

Let $e\colon X\to X$ be an idempotent of a preadditive category $\mathcal C$.

1. The morphism $1-e$ is an idempotent, and $e(1-e)=(1-e)e=0$.
1. The idempotent $e$ splits if and only if $1-e$ has a kernel. So $\mathcal C$ is idempotent complete if and only if every idempotent of $\mathcal C$ has a kernel. In particular, every abelian category is idempotent complete. Here a kernel of a
   morphism $f$ is an equaliser of $f$ and $0$, also if $\mathcal C$ has no zero object.
1. If $(Y,i,r)$ is a splitting of $e$ and $(Z,j,s)$ is a splitting of $1-e$, then $X$ with the morphisms $i$, $j$, $r$, and $s$ is a biproduct of $Y$ and $Z$.
:::

:::{prf:proof}
The first part holds because $(1-e)(1-e)=1-e-e+ee=1-e$ and $e(1-e)=e-ee=0$. A morphism $h$ to $X$ satisfies $eh=h$ if and only if $(1-e)h=0$. So a kernel of $1-e$ is the same as an equaliser of $e$ and $1_X$, and the second part follows from
{prf:ref}`prop-split-idempotent`, applied to all idempotents $e$ and $1-e$.

For the third part, $ri=1$, $sj=1$, and $ir+js=e+(1-e)=1$. Moreover $rj=(ri)(rj)(sj)=r(ir)(js)j=r\,e(1-e)\,j=0$, and in the same way $si=0$. These are the equations of a biproduct.
:::

:::{prf:definition} Karoubi envelope
:label: def-karoubi-envelope

Let $\mathcal C$ be a category. The *Karoubi envelope* $\mathrm{Kar}(\mathcal C)$ is the following category. Its objects are the pairs $(X,e)$ of an object $X$ of $\mathcal C$ and an idempotent $e$ of $X$. A morphism from $(X,e)$ to $(X',e')$ is a
morphism $f\colon X\to X'$ of $\mathcal C$ with $e'fe=f$. Composition is that of $\mathcal C$, and the identity of $(X,e)$ is $e$. The functor $J\colon\mathcal C\to\mathrm{Kar}(\mathcal C)$ sends $X$ to $(X,1_X)$ and a morphism $f$ to $f$.
:::

The condition $e'fe=f$ is equivalent to $e'f=f=fe$. If also $e''ge'=g$, then $e''(gf)e=gf$, so composition is well defined, and $e$ is an identity because $e'f=f=fe$. The category $\mathrm{Kar}(\mathcal C)$ is also called the
*idempotent completion* of $\mathcal C$.

:::{prf:theorem} Properties of the Karoubi envelope
:label: thm-karoubi-envelope

Let $\mathcal C$ be a category.

1. The functor $J\colon\mathcal C\to\mathrm{Kar}(\mathcal C)$ is fully faithful.
1. Let $(X,e)$ be an object of $\mathrm{Kar}(\mathcal C)$. The morphism $e$ of $\mathcal C$ is a morphism $i\colon(X,e)\to JX$ and a morphism $r\colon JX\to(X,e)$, and these satisfy $ri=1$ and $ir=Je$. So every object of
   $\mathrm{Kar}(\mathcal C)$ is a retract of an object $JX$.
1. The category $\mathrm{Kar}(\mathcal C)$ is idempotent complete.
1. The functor $J$ is an equivalence of categories if and only if $\mathcal C$ is idempotent complete.
:::

:::{prf:proof}
Every morphism $f\colon X\to X'$ satisfies $1f1=f$, so $J$ is fully faithful. In the second part, $1\,e\,e=e$ and $e\,e\,1=e$, so $e$ is a morphism in both directions. The composite $ri$ is $ee=e$, which is the identity of $(X,e)$, and $ir=ee=e=Je$.

Let $f$ be an idempotent of an object $(X,e)$ of $\mathrm{Kar}(\mathcal C)$. Then $ff=f$ and $ef=f=fe$. So $(X,f)$ is an object, and $f$ is a morphism $(X,f)\to(X,e)$ and a morphism $(X,e)\to(X,f)$. The composite
$(X,f)\to(X,e)\to(X,f)$ is $ff=f$, the identity of $(X,f)$, and the other composite is the given idempotent $f$. So $f$ splits.

Let $\mathcal C$ be idempotent complete, let $(X,e)$ be an object of $\mathrm{Kar}(\mathcal C)$, and let $(Y,i,r)$ be a splitting of $e$ in $\mathcal C$. Then $ei=i$ and $re=r$, so $i$ is a morphism $JY\to(X,e)$ and $r$ is a morphism
$(X,e)\to JY$. Since $ri=1_Y$ and $ir=e$, they are inverse isomorphisms. So $J$ is essentially surjective, and it is an equivalence by {prf:ref}`thm-equivalence-criterion`.

Conversely, let $J$ be an equivalence and let $e$ be an idempotent of $\mathcal C$. By the third part $Je$ splits, and since $J$ is essentially surjective, it has a splitting $(JY,i',r')$. As $J$ is fully faithful, $i'=Ji$ and $r'=Jr$ with $ri=1_Y$ and
$ir=e$. So $e$ splits.
:::

:::{prf:theorem} Universal property of the Karoubi envelope
:label: thm-karoubi-universal

Let $\mathcal C$ be a category and let $\mathcal D$ be an idempotent complete category. Composition with $J$ is an equivalence from the category of functors $\mathrm{Kar}(\mathcal C)\to\mathcal D$ to the category of functors $\mathcal C\to\mathcal D$. Explicitly:

1. for every functor $F\colon\mathcal C\to\mathcal D$ there is a functor $\widehat F\colon\mathrm{Kar}(\mathcal C)\to\mathcal D$ with $\widehat FJ=F$;
1. for all functors $G,H\colon\mathrm{Kar}(\mathcal C)\to\mathcal D$ and every natural transformation $\alpha\colon GJ\to HJ$ there is a unique natural transformation $\tau\colon G\to H$ with $\tau_{JX}=\alpha_X$ for all $X$.
:::

:::{prf:proof}
For an object $P=(X,e)$ of $\mathrm{Kar}(\mathcal C)$, let $i_P\colon P\to JX$ and $r_P\colon JX\to P$ be the morphisms of {prf:ref}`thm-karoubi-envelope`. If $f\colon P\to P'$ is a morphism, with $P'=(X',e')$ and $f\colon X\to X'$, then
$i_{P'}fr_P=e'fe=Jf$.

For the second part, let $\tau\colon G\to H$ be natural with $\tau_{JX}=\alpha_X$. Then $\tau_P=H(r_Pi_P)\tau_P=H(r_P)\,\alpha_X\,G(i_P)$, so $\tau$ is unique. Conversely, define $\tau_P$ by this formula. For $P=JX$ it gives $\alpha_X$. For a morphism
$f\colon P\to P'$ as above, $i_{P'}f=i_{P'}fr_Pi_P=J(f)i_P$ and $fr_P=r_{P'}i_{P'}fr_P=r_{P'}J(f)$. Therefore

$$
\begin{aligned}
\tau_{P'}G(f)&=H(r_{P'})\alpha_{X'}G(i_{P'}f)=H(r_{P'})\alpha_{X'}GJ(f)G(i_P)\\
&=H(r_{P'})HJ(f)\alpha_XG(i_P)=H(fr_P)\alpha_XG(i_P)=H(f)\tau_P ,
\end{aligned}
$$

and $\tau$ is natural.

For the first part, choose for every object $P=(X,e)$ a splitting $(\widehat FP,\iota_P,\rho_P)$ of the idempotent $Fe$, with $\widehat FP=FX$ and $\iota_P=\rho_P=1$ if $e=1_X$. For $f\colon P\to P'$ put
$\widehat F(f)=\rho_{P'}F(f)\iota_P$. The identity $e$ of $P$ goes to $\rho_P\iota_P\rho_P\iota_P=1$. If $g\colon P'\to P''$ is a morphism, then

$$
\widehat F(g)\widehat F(f)=\rho_{P''}F(g)\iota_{P'}\rho_{P'}F(f)\iota_P=\rho_{P''}F(ge'f)\iota_P=\rho_{P''}F(gf)\iota_P=\widehat F(gf).
$$

So $\widehat F$ is a functor, and $\widehat FJ=F$. The two parts show that composition with $J$ is fully faithful and surjective on objects, so it is an equivalence by {prf:ref}`thm-equivalence-criterion`.
:::

:::{prf:corollary} Characterisation of the Karoubi envelope
:label: cor-karoubi-characterisation

Let $K\colon\mathcal C\to\mathcal E$ be a fully faithful functor to an idempotent complete category such that every object of $\mathcal E$ is a retract of an object $KX$ with $X$ in $\mathcal C$. Then there is an equivalence of categories
$\Phi\colon\mathrm{Kar}(\mathcal C)\to\mathcal E$ with $\Phi J=K$.
:::

:::{prf:proof}
By {prf:ref}`thm-karoubi-universal` there is a functor $\Phi$ with $\Phi J=K$. For an object $P=(X,e)$ of $\mathrm{Kar}(\mathcal C)$ let $i_P\colon P\to JX$ and $r_P\colon JX\to P$ be as in {prf:ref}`thm-karoubi-envelope`, with $r_Pi_P=1$. Let $P'=(X',e')$ be another
object.

If $f,g\colon P\to P'$ satisfy $\Phi f=\Phi g$, then $\Phi(i_{P'}fr_P)=\Phi(i_{P'}gr_P)$. As $\Phi J=K$ is faithful and $J$ is full, $i_{P'}fr_P=i_{P'}gr_P$, and hence $f=g$. Let $h\colon\Phi P\to\Phi P'$ be a morphism. As $K$ is full, there is
$k\colon JX\to JX'$ with $\Phi(k)=\Phi(i_{P'})h\Phi(r_P)$, and then $\Phi(r_{P'}ki_P)=h$. So $\Phi$ is fully faithful.

Let $Y$ be an object of $\mathcal E$, and let $i\colon Y\to KX$ and $r\colon KX\to Y$ satisfy $ri=1$. As $K$ is fully faithful, $ir=Ke$ for an idempotent $e$ of $X$. By {prf:ref}`thm-karoubi-envelope`, $Je$ has a splitting with object
$P=(X,e)$. So $\Phi P$ and $Y$ are both objects of splittings of $\Phi Je=Ke$, and they are isomorphic by {prf:ref}`prop-split-idempotent`. Hence $\Phi$ is essentially surjective, and it is an equivalence by
{prf:ref}`thm-equivalence-criterion`.
:::

:::{prf:proposition} Idempotents in functor categories
:label: prop-karoubi-functor-category

Let $\mathcal A$ be a small category and $\mathcal C$ a category.

1. If $\mathcal C$ is idempotent complete, then so is the category of functors $\mathcal A\to\mathcal C$.
1. Let $\varepsilon$ be an idempotent of a functor $F\colon\mathcal A\to\mathcal C$. Sending an object $a$ to $(Fa,\varepsilon_a)$ and a morphism $u\colon a\to b$ to $F(u)\varepsilon_a$ is a functor $\mathcal A\to\mathrm{Kar}(\mathcal C)$. If a morphism $\varphi$ of the envelope goes to the natural transformation with the components $\varphi_a$, this defines
   a fully faithful functor from the Karoubi envelope of the category of functors $\mathcal A\to\mathcal C$ to the category of functors $\mathcal A\to\mathrm{Kar}(\mathcal C)$.
:::

:::{prf:proof}
Let $\varepsilon$ be an idempotent of $F\colon\mathcal A\to\mathcal C$. If $\mathcal C$ is idempotent complete, then $\varepsilon_a$ and $1_{Fa}$ have an equaliser for every $a$, by {prf:ref}`prop-split-idempotent`. So $\varepsilon$ and $1_F$ have an equaliser by
{prf:ref}`prop-limits-functor-categories`, and $\varepsilon$ splits by {prf:ref}`prop-split-idempotent`.

For the second part, naturality of $\varepsilon$ gives $F(u)\varepsilon_a=\varepsilon_bF(u)=\varepsilon_bF(u)\varepsilon_a$, so $F(u)\varepsilon_a$ is a morphism $(Fa,\varepsilon_a)\to(Fb,\varepsilon_b)$. It is $\varepsilon_a$, an identity, for $u=1_a$, and
$F(v)\varepsilon_bF(u)\varepsilon_a=F(vu)\varepsilon_a$ for $v\colon b\to c$. So this is a functor. Let $\delta$ be an idempotent of $G\colon\mathcal A\to\mathcal C$. A morphism $\varphi\colon(F,\varepsilon)\to(G,\delta)$ of the envelope is a natural transformation
$\varphi\colon F\to G$ with $\delta\varphi\varepsilon=\varphi$. Its components are morphisms $\varphi_a\colon(Fa,\varepsilon_a)\to(Ga,\delta_a)$ of $\mathrm{Kar}(\mathcal C)$. A family of such morphisms satisfies $\varphi_bF(u)\varepsilon_a=\varphi_b\varepsilon_bF(u)=\varphi_bF(u)$ and
$G(u)\delta_a\varphi_a=G(u)\varphi_a$. So it is natural for the functors to $\mathrm{Kar}(\mathcal C)$ if and only if it is natural as a family of morphisms $Fa\to Ga$. This proves that the functor is fully faithful.
:::

:::{prf:proposition} Karoubi envelope of an additive category
:label: prop-karoubi-additive

Let $\mathcal C$ be an additive category.

1. The category $\mathrm{Kar}(\mathcal C)$, with the addition of morphisms of $\mathcal C$, is an additive category, and the functor $J$ is additive. The object $(X\oplus X',e\oplus e')$ is a biproduct of $(X,e)$ and $(X',e')$.
1. For every object $(X,e)$ of $\mathrm{Kar}(\mathcal C)$, the object $JX$ is a biproduct of $(X,e)$ and $(X,1-e)$.
:::

:::{prf:proof}
The morphisms $f\colon X\to X'$ with $e'fe=f$ form a subgroup of the group of all morphisms $X\to X'$, and composition is bilinear. The object $(0,0)$ is a zero object. Let $s,s'$ and $p,p'$ be the injections and projections of the biproduct $X\oplus X'$ in
$\mathcal C$, and let $d=e\oplus e'=sep+s'e'p'$. Since $ps=1$, $p's'=1$, $ps'=0$, and $p's=0$, one has $dd=d$. Moreover $dse=se$ and $epd=ep$, so $se\colon(X,e)\to(X\oplus X',d)$ and $ep\colon(X\oplus X',d)\to(X,e)$ are morphisms, and so are $s'e'$ and $e'p'$. They satisfy $(ep)(se)=e$, $(e'p')(s'e')=e'$, $(ep)(s'e')=0$, $(e'p')(se)=0$, and
$(se)(ep)+(s'e')(e'p')=d$. As $e$, $e'$, and $d$ are the identities of the three objects, these are the equations of a biproduct. The functor $J$ is additive by definition.

The idempotents $Je$ and $J(1-e)=1-Je$ of $JX$ have splittings with the objects $(X,e)$ and $(X,1-e)$ by {prf:ref}`thm-karoubi-envelope`. So the second part follows from {prf:ref}`prop-idempotents-additive`.
:::

:::{prf:example} Karoubi envelopes
:label: ex-karoubi

1. Let $R$ be a ring. The category of finitely generated projective left $R$-modules is idempotent complete, since a direct summand of such a module is of the same kind, and each of its objects is a direct summand of a free module $R^n$. By
   {prf:ref}`cor-karoubi-characterisation`, it is equivalent to the Karoubi envelope of the category of free left $R$-modules of finite rank.
1. Let $R=\mathbb Z/6$. Multiplication by $3$ is an idempotent of $R$, because $9=3$ in $R$. Its image has two elements, and a free module of rank $n$ has $6^n$ elements. So this idempotent does not split in the category of free $R$-modules of finite rank.
1. Let $\mathcal C$ have one object $X$ and the two morphisms $1$ and $e$, with $ee=e$. Its Karoubi envelope has the two objects $(X,1)$ and $(X,e)$, and $(X,e)$ is a retract of $(X,1)$. By {prf:ref}`thm-karoubi-universal`, a functor from the envelope to an idempotent complete category is, up to
   isomorphism, an object with an idempotent.
1. A category with equalisers, or with coequalisers, is idempotent complete by {prf:ref}`prop-split-idempotent`.
:::

% history

Freyd constructed the category of the pairs $(X,e)$ for an arbitrary category, and extended functors to it, in an exercise of a book of 1964 (Exercise 2-B, p. 61 of {cite}`Freyd1964`). Karoubi called an additive category pseudo-abelian if every idempotent has a
kernel, and constructed the pseudo-abelian category associated with an additive category for the study of $K$-theory (Définition 1.2.1 and Lemme 1.2.2 of {cite}`Karoubi1968`). The morphisms there are equivalence classes of morphisms that commute with the
idempotents. Each class contains exactly one morphism $f$ with $e'fe=f$, so the construction agrees with {prf:ref}`def-karoubi-envelope`. The seminar SGA 4 uses the name Karoubi envelope, and states the universal property as an equivalence of categories of
functors (Exposé I, Exercice 8.7.8, and Exposé IV, Exercice 7.5 of {cite}`ArtinGrothendieckVerdier1972`). Bühler works out the additive case and extends it to exact categories (Section 6 of {cite}`Buhler2010`), and Kashiwara and Schapira treat the
decomposition given by an idempotent in an exercise (Exercise 8.5 of {cite}`KashiwaraSchapira2006`).

Borceux proves the characterisation of split idempotents, and constructs the envelope of a small category as a full subcategory of the category of presheaves (Section 6.5 of {cite}`Borceux1994Vol1`). There an idempotent complete category is called Cauchy complete.

% formalisation-note

In Mathlib, idempotent complete categories and the Karoubi envelope are due to Joël Riou, in the files of the folder `Mathlib/CategoryTheory/Idempotents`. The universal property is in `FunctorExtension.lean`, functor categories are in
`FunctorCategories.lean`, and additive categories are in `Biproducts.lean`. Retracts are defined by Jack McKoen in `Mathlib/CategoryTheory/Retract.lean`. The links do not cover {prf:ref}`cor-karoubi-characterisation` or
{prf:ref}`ex-karoubi`.
