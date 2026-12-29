(sec-derived-functors-as-kan-extensions)=
# Derived functors as Kan extensions

A functor that does not invert a class of arrows has no extension to the localised category. Its derived functors are the best approximations from the two sides, and they are defined as Kan extensions along the localisation. For example, the right derived functor of a left exact functor between abelian categories is a Kan extension along the localisation from the homotopy category to the derived category. The same definition applies to functors between model categories.

This page contains the following statements.

* {prf:ref}`def-derived-functor-along-a-localisation` introduces derived functors, and {prf:ref}`prop-basic-properties-of-derived-functors` contains their basic properties.
* {prf:ref}`thm-derived-functors-of-functors-that-invert` shows that a functor that inverts the arrows is its own derived functor.
* {prf:ref}`prop-pointwise-derived-functors` and {prf:ref}`thm-derived-functors-and-fractions` are about pointwise derived functors and a formula for them with a calculus of fractions.
* {prf:ref}`thm-composition-of-derived-functors` is about composites, and {prf:ref}`thm-adjunction-of-derived-functors` about adjoint functors.
* {prf:ref}`def-derived-functors-of-two-variables` is about functors of two variables.
* {prf:ref}`ex-derived-functors-as-kan-extensions` contains examples.

We use the notation of [](#sec-localisation-of-categories) and [](#sec-kan-extensions). For natural transformations $\sigma\colon S\to S'$ of functors on $\mathcal D$ and functors $K$ with target $\mathcal D$ and $H$ on the target of $S$, the transformations $\sigma K$ and $H\sigma$ have the components $\sigma_{KX}$ and $H(\sigma_Y)$. We enlarge the universe so that all categories are small ({prf:ref}`rem-foundations`).

:::{prf:definition} Derived functors along a localisation
:label: def-derived-functor-along-a-localisation

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows, and let $F\colon\mathcal C\to\mathcal E$ be a functor. A *right derived functor* of $F$ with respect to $L$ is a left Kan extension $(\mathrm RF,\xi)$ of $F$ along $L$. So $\mathrm RF\colon\mathcal D\to\mathcal E$ is a functor and $\xi\colon F\to\mathrm RF\,L$ is a natural transformation, and for every functor $G\colon\mathcal D\to\mathcal E$ and every natural transformation $\zeta\colon F\to GL$ there is a unique natural transformation $\sigma\colon\mathrm RF\to G$ with $\sigma L\circ\xi=\zeta$. A *left derived functor* of $F$ is a right Kan extension $(\mathrm LF,\xi)$ of $F$ along $L$, with $\xi\colon\mathrm LF\,L\to F$.

A derived functor is *absolute* if every functor $H\colon\mathcal E\to\mathcal E'$ preserves it, and *pointwise* if it is a pointwise Kan extension. Let $L'\colon\mathcal C'\to\mathcal D'$ be a localisation. A *total right derived functor* of a functor $\Phi\colon\mathcal C\to\mathcal C'$ is a right derived functor $\mathcal D\to\mathcal D'$ of $L'\Phi$, and a *total left derived functor* of $\Phi$ is a left derived functor of $L'\Phi$.
:::

The derived functors in {prf:ref}`def-right-derived-functor` are the total derived functors of the functors $\mathrm K(F)$ between homotopy categories of complexes, with respect to the localisations at the quasi-isomorphisms. A left derived functor of $F$ is a right derived functor of $F^{\mathrm{op}}\colon\mathcal C^{\mathrm{op}}\to\mathcal E^{\mathrm{op}}$, regarded as a functor on $\mathcal D$. So every statement on right derived functors has a dual.

:::{prf:proposition} Basic properties of derived functors
:label: prop-basic-properties-of-derived-functors

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows.

1. Let $(\mathrm RF,\xi)$ and $(\mathrm R'F,\xi')$ be right derived functors of $F\colon\mathcal C\to\mathcal E$. There is a unique isomorphism $\sigma\colon\mathrm RF\to\mathrm R'F$ with $\sigma L\circ\xi=\xi'$.
1. Let $(\mathrm RF,\xi)$ and $(\mathrm RF',\xi')$ be right derived functors of $F$ and $F'$. For every natural transformation $\tau\colon F\to F'$ there is a unique natural transformation $\mathrm R\tau\colon\mathrm RF\to\mathrm RF'$ with $\mathrm R\tau L\circ\xi=\xi'\tau$. We have $\mathrm R1=1$ and $\mathrm R(\tau'\tau)=\mathrm R\tau'\,\mathrm R\tau$. If $\tau$ is an isomorphism, then so is $\mathrm R\tau$.
1. If $(\mathrm RF,\xi)$ is a right derived functor of $F\colon\mathcal C\to\mathcal E$ and $H\colon\mathcal E\to\mathcal E'$ has a right adjoint, then $(H\,\mathrm RF,H\xi)$ is a right derived functor of $HF$.

:::

:::{prf:proof}
The transformation $\mathrm R\tau$ in (2) is the one that corresponds to $\zeta=\xi'\tau$, and the equations follow from the uniqueness. Assertion (1) is the case $\tau=1$. Assertion (3) is {prf:ref}`prop-adjoints-preserve-kan`.
:::

:::{prf:theorem} Functors that invert the arrows
:label: thm-derived-functors-of-functors-that-invert

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows, and let $G\colon\mathcal D\to\mathcal E$ be a functor. Then $G$ with the identity $1\colon GL\to GL$ is a right derived functor and a left derived functor of $GL$, and both are pointwise and absolute. In particular, let $F\colon\mathcal C\to\mathcal E$ be a functor that inverts $W$. A pair $(\mathrm RF,\xi)$ of a functor $\mathrm RF\colon\mathcal D\to\mathcal E$ and a natural transformation $\xi\colon F\to\mathrm RF\,L$ is a right derived functor of $F$ if and only if $\xi$ is an isomorphism.
:::

:::{prf:proof}
We show that $(G,1)$ is a pointwise left Kan extension of $GL$ along $L$. Let $d$ be an object of $\mathcal D$. We may assume that $d=LY$ for an object $Y$ of $\mathcal C$, since every object of $\mathcal D$ is isomorphic to such an object. We have to show that the arrows $G(u)\colon GLX\to GLY$ for the objects $(X,u)$ of $L\downarrow LY$ form a colimit cone. Let the arrows $\varphi_{(X,u)}\colon GLX\to e$ form another cone. Let $t=\varphi_{(Y,1)}$. We claim that $\varphi_{(X,u)}=t\,G(u)$ for all $(X,u)$. For $u=vL(f)$ with an arrow $f\colon X\to X'$ of $\mathcal C$ we have $\varphi_{(X,u)}=\varphi_{(X',v)}GL(f)$. So the claim for $(X',v)$ implies the claim for $(X,u)$. For $u=vL(s)^{-1}$ with $s\colon X'\to X$ in $W$ we have $\varphi_{(X',v)}=\varphi_{(X,u)}GL(s)$, and again the claim for $(X',v)$ implies the claim for $(X,u)$. The claim holds for $(Y,1)$, and so it holds in general by {prf:ref}`lem-induction-on-arrows-of-a-localisation`(1) for $L^{\mathrm{op}}$. Clearly $t$ is the only arrow with this property. By {prf:ref}`thm-pointwise-kan` the pair $(G,1)$ is a right derived functor of $GL$. For every functor $H$ on $\mathcal E$ the pair $(HG,1)$ is a right derived functor of $HGL$ for the same reason. So $(G,1)$ is absolute. The statement on left derived functors is dual.

If $F$ inverts $W$, then by {prf:ref}`thm-categorical-localisation-universal-property` there are a functor $G$ and an isomorphism $\theta\colon F\to GL$, and $(G,\theta)$ is a right derived functor of $F$. If $(\mathrm RF,\xi)$ is one, then $\xi$ is the composite of $\theta$ and an isomorphism by {prf:ref}`prop-basic-properties-of-derived-functors`(1). Conversely, if $\xi$ is an isomorphism, then we can take $G=\mathrm RF$ and $\theta=\xi$.
:::

:::{prf:proposition} Pointwise derived functors
:label: prop-pointwise-derived-functors

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows, and let $F\colon\mathcal C\to\mathcal E$ be a functor. We say that $F$ has a *pointwise right derived functor at* an object $X$ of $\mathcal C$ if the diagram $(Y,u)\mapsto FY$ on $L\downarrow LX$ has a colimit in $\mathcal E$.

1. This condition does not depend on the choice of the localisation $L$. If $s\colon X\to X'$ belongs to $W$, then it holds for $X$ if and only if it holds for $X'$.
1. If the condition holds for all objects $X$ of $\mathcal C$, then $F$ has a right derived functor, and every right derived functor of $F$ is pointwise. In this case $\mathrm RF(LX)$ is the colimit of the diagram $(Y,u)\mapsto FY$ on $L\downarrow LX$.

:::

:::{prf:proof}
(1) Let $L'$ be another localisation at $W$, and let $E$ be an equivalence with $EL\cong L'$. It induces an equivalence $L\downarrow LX\to L'\downarrow L'X$ that is compatible with the diagrams. The isomorphism $L(s)$ induces an isomorphism from $L\downarrow LX$ to $L\downarrow LX'$ that is compatible with the diagrams.

(2) Every object $d$ of $\mathcal D$ is isomorphic to an object $LX$. So all diagrams on the categories $L\downarrow d$ have colimits, and $F$ has a pointwise left Kan extension along $L$ by {prf:ref}`thm-pointwise-kan`(2). By {prf:ref}`prop-basic-properties-of-derived-functors`(1) every right derived functor of $F$ is isomorphic to it, and hence it is pointwise.
:::

:::{prf:theorem} Derived functors and fractions
:label: thm-derived-functors-and-fractions

Let $W$ be a class of arrows of $\mathcal C$ that admits a left calculus of fractions, and let $L\colon\mathcal C\to\mathcal D$ be a localisation at $W$. For an object $X$ of $\mathcal C$ let $X/W$ be the category whose objects are the arrows $s\colon X\to Y$ in $W$, and whose arrows from $s\colon X\to Y$ to $s'\colon X\to Y'$ are the arrows $a\colon Y\to Y'$ of $\mathcal C$ with $as=s'$. The functor

$$
X/W\longrightarrow L\downarrow LX,\qquad(s\colon X\to Y)\mapsto(Y,L(s)^{-1}),
$$

is final. So a functor $F\colon\mathcal C\to\mathcal E$ has a pointwise right derived functor at $X$ if and only if the diagram $s\mapsto FY$ on $X/W$ has a colimit, and then

$$
\mathrm RF(LX)=\operatorname{colim}_{(s\colon X\to Y)\in X/W}FY .
$$

:::

:::{prf:proof}
Let $(Z,u)$ be an object of $L\downarrow LX$. We have to show that the category of the pairs $(s,f)$ of an arrow $s\colon X\to Y$ in $W$ and an arrow $f\colon Z\to Y$ of $\mathcal C$ with $L(s)^{-1}L(f)=u$ is connected. Such pairs are the left fractions that represent $u$, and there is one by {prf:ref}`thm-normal-forms-in-categorical-localisation`. If $(s,f)$ and $(s',f')$ represent $u$, then by the same theorem they have a common refinement. So there are arrows $a$ and $a'$ of $\mathcal C$ with $as=a's'\in W$ and $af=a'f'$. Both pairs have an arrow to $(as,af)$. Hence the functor is final, and the other assertions follow from {prf:ref}`thm-final-functor-colimits`.
:::

:::{prf:theorem} Composition of derived functors
:label: thm-composition-of-derived-functors

Let $L_1\colon\mathcal C_1\to\mathcal D_1$ and $L_2\colon\mathcal C_2\to\mathcal D_2$ be localisations, and let $F\colon\mathcal C_1\to\mathcal C_2$ and $G\colon\mathcal C_2\to\mathcal E$ be functors. Suppose that $F$ has a total right derived functor $\mathrm RF\colon\mathcal D_1\to\mathcal D_2$ with $\xi^F\colon L_2F\to\mathrm RF\,L_1$, and that $G$ and $GF$ have right derived functors $\mathrm RG$ and $\mathrm R(GF)$ with $\xi^G\colon G\to\mathrm RG\,L_2$ and $\xi^{GF}\colon GF\to\mathrm R(GF)L_1$. There is a unique natural transformation

$$
\theta\colon\mathrm R(GF)\longrightarrow\mathrm RG\circ\mathrm RF\qquad\text{with}\qquad\theta_{L_1X}\,\xi^{GF}_X=\mathrm RG(\xi^F_X)\,\xi^G_{FX}
$$

for all objects $X$ of $\mathcal C_1$. If $\xi^F_X$, $\xi^G_{FX}$, and $\xi^{GF}_X$ are isomorphisms, then so is $\theta_{L_1X}$.
:::

:::{prf:proof}
The composite $GF\to\mathrm RG\,L_2F\to\mathrm RG\,\mathrm RF\,L_1$ of $\xi^GF$ and $\mathrm RG(\xi^F)$ is a natural transformation, and $\theta$ corresponds to it by the universal property of $\mathrm R(GF)$. The last assertion follows from the equation for $\theta$.
:::

For derived categories of abelian categories with enough injectives this is {prf:ref}`thm-derived-functors-of-composites`(1).

:::{prf:theorem} Adjunction of derived functors
:label: thm-adjunction-of-derived-functors

Let $L_1\colon\mathcal C_1\to\mathcal D_1$ and $L_2\colon\mathcal C_2\to\mathcal D_2$ be localisations, and let $F\colon\mathcal C_1\to\mathcal C_2$ be left adjoint to $G\colon\mathcal C_2\to\mathcal C_1$ with unit $\eta$ and counit $\epsilon$. Suppose that $F$ has a total left derived functor $\mathrm LF$ with $\alpha\colon\mathrm LF\,L_1\to L_2F$, that $G$ has a total right derived functor $\mathrm RG$ with $\beta\colon L_1G\to\mathrm RG\,L_2$, and that $\mathrm RG$ preserves the Kan extension $(\mathrm LF,\alpha)$ and $\mathrm LF$ preserves the Kan extension $(\mathrm RG,\beta)$. For example, this is the case if both derived functors are absolute. Then $\mathrm LF$ is left adjoint to $\mathrm RG$. The unit $\eta'$ and the counit $\epsilon'$ can be chosen such that

$$
\mathrm RG(\alpha_X)\,\eta'_{L_1X}=\beta_{FX}\,L_1(\eta_X),\qquad\epsilon'_{L_2Y}\,\mathrm LF(\beta_Y)=L_2(\epsilon_Y)\,\alpha_{GY}
$$

for all objects $X$ of $\mathcal C_1$ and $Y$ of $\mathcal C_2$, and they are determined by these equations.
:::

:::{prf:proof}
By hypothesis $(\mathrm RG\,\mathrm LF,\mathrm RG(\alpha))$ is a right Kan extension of $\mathrm RG\,L_2F$ along $L_1$. So there is a unique natural transformation $\eta'\colon1\to\mathrm RG\,\mathrm LF$ that satisfies the first equation, because the right-hand side is a natural transformation $L_1\to\mathrm RG\,L_2F$. In the same way there is a unique $\epsilon'$ that satisfies the second equation.

We verify that $\mathrm RG(\epsilon')\,\eta'\mathrm RG=1$. By the uniqueness in the universal property of $(\mathrm RG,\beta)$ it suffices to show that $\mathrm RG(\epsilon'_{L_2Y})\,\eta'_{\mathrm RG\,L_2Y}\,\beta_Y=\beta_Y$ for all $Y$. The naturality of $\eta'$ for $\beta_Y$ and the two equations give

$$
\begin{aligned}
\mathrm RG(\epsilon'_{L_2Y})\,\eta'_{\mathrm RG\,L_2Y}\,\beta_Y
&=\mathrm RG(\epsilon'_{L_2Y})\,\mathrm RG\,\mathrm LF(\beta_Y)\,\eta'_{L_1GY}\\
&=\mathrm RG(L_2(\epsilon_Y))\,\mathrm RG(\alpha_{GY})\,\eta'_{L_1GY}\\
&=\mathrm RG(L_2(\epsilon_Y))\,\beta_{FGY}\,L_1(\eta_{GY})\\
&=\beta_Y\,L_1(G(\epsilon_Y)\,\eta_{GY})=\beta_Y .
\end{aligned}
$$

The equation $\epsilon'\mathrm LF\,\mathrm LF(\eta')=1$ follows dually from the universal property of $(\mathrm LF,\alpha)$.
:::

:::{prf:definition} Derived functors of two variables
:label: def-derived-functors-of-two-variables

For $j=1,2$ let $L_j\colon\mathcal C_j\to\mathcal D_j$ be a localisation at a class $W_j$ of arrows that contains all identities. A *left derived functor* of a functor $F\colon\mathcal C_1\times\mathcal C_2\to\mathcal E$ of two variables is a left derived functor of $F$ with respect to the localisation $L_1\times L_2$ at $W_1\times W_2$ ({prf:ref}`thm-localisation-of-products`). So it is a functor $\mathrm LF\colon\mathcal D_1\times\mathcal D_2\to\mathcal E$ with a natural transformation

$$
\xi_{X_1,X_2}\colon\mathrm LF(L_1X_1,L_2X_2)\longrightarrow F(X_1,X_2),
$$

through which every natural transformation $G(L_1X_1,L_2X_2)\to F(X_1,X_2)$ for a functor $G\colon\mathcal D_1\times\mathcal D_2\to\mathcal E$ factors uniquely. Right derived functors of $F$ are defined dually.
:::

:::{prf:example} Derived functors
:label: ex-derived-functors-as-kan-extensions

1. Let $F\colon\mathcal A\to\mathcal B$ be an additive functor between abelian categories, and suppose that $\mathcal A$ has enough injectives. By {prf:ref}`thm-existence-of-right-derived-functors` the functor $\gamma\,\mathrm K(F)$ on $\mathrm K^+(\mathcal A)$ has a right derived functor $\mathrm RF$. It is absolute. For let $H$ be a functor on $\mathrm D^+(\mathcal B)$. The composite $H\gamma\,\mathrm K(F)$ inverts all quasi-isomorphisms between bounded below complexes of injective objects, since these are homotopy equivalences. So the argument for the existence of $\mathrm RF$ applies to $H\gamma\,\mathrm K(F)$, and it gives the functor $H\,\mathrm RF$.
1. Let $\mathcal C$ be a category with an initial object $\varnothing$ and a terminal object $*$, and let $W$ be the class of all arrows. The functor $\mathcal C\to\mathbf 1$ to the category with one arrow is a localisation at $W$. For let $F\colon\mathcal C\to\mathcal E$ invert all arrows. The isomorphisms $F(\varnothing)\to F(X)$ are natural in $X$, and so $F$ is isomorphic to a constant functor. A natural transformation between constant functors on $\mathcal C$ is a single arrow, because every object receives an arrow from $\varnothing$. A right derived functor of $F\colon\mathcal C\to\mathcal E$ is a colimit of $F$. Since $*$ is terminal, it is the object $F(*)$. A left derived functor of $F$ is a limit of $F$, which is $F(\varnothing)$.

:::

% history

In the introduction to the thesis, Verdier recalls the construction of the derived functors of an additive functor by injective resolutions. The introduction explains why the complexes in homological algebra are determined only up to quasi-isomorphism, and why derived functors should therefore be functors between derived categories (Introduction of {cite}`Verdier1996`). Maltsiniotis states the universal property of the derived functors of a functor on a category with a class of arrows as a Kan extension along the localisation. The same paper uses absolute derived functors in a formal proof of Quillen's theorem that an adjunction between model categories induces an adjunction of the total derived functors, without the construction of the derived functors by resolutions {cite:p}`Maltsiniotis2007`. Rădulescu-Banu defines total derived functors as Kan extensions and proves existence and adjunction theorems with approximations (Sections 5.6 to 5.8 of {cite}`RadulescuBanu2009`). Shulman compares derived functors with homotopy limits and enriched homotopy theory, and treats functors of several variables {cite:p}`Shulman2006`. The Stacks Project uses another definition for a multiplicative system, in which the value of the derived functor is a colimit that is required to be essentially constant (Tag 05S9 of {cite}`StacksProject`). Yekutieli treats derived functors for categories with a class of arrows and for triangulated categories (Sections 8.3 and 8.4 of {cite}`Yekutieli2020`).

% formalisation-note

In Mathlib, Joël Riou formalises derived functors as Kan extensions along a localisation in the directory `Mathlib/CategoryTheory/Functor/Derived`. A functor of two variables is there a functor from $\mathcal C_1$ to the category of functors from $\mathcal C_2$ to $\mathcal E$. The links do not cover {prf:ref}`thm-derived-functors-and-fractions` and the examples.
