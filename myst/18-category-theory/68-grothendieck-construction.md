(sec-grothendieck-construction)=
# The Grothendieck construction

The Grothendieck construction joins the categories of a family that varies functorially into one category. For example, if a group $G$ acts on a group $N$, then the construction gives the semidirect product of $N$ and $G$, regarded as a category with one object.

For a family of categories $F(S)$ with pullback functors $F(S)\to F(R)$, the result is a fibred category with the fibres $F(S)$. Every fibred category arises in this way. So fibred categories and families of categories with pullback functors contain the same information, and the construction translates between them. The pullback functors are compatible with composition only up to isomorphism, so the family is a pseudofunctor in general and not a functor.

This page contains the following statements.

* {prf:ref}`def-grothendieck-construction` introduces the construction, and {prf:ref}`thm-grothendieck-construction-fibred` shows that it gives a fibred category.
* {prf:ref}`thm-fibred-categories-pseudofunctors` shows that every fibred category arises in this way.
* {prf:ref}`prop-grothendieck-construction-transformations` describes the functors that belong to transformations.
* {prf:ref}`prop-grothendieck-construction-base-change` treats the change of the base.
* {prf:ref}`prop-covariant-grothendieck-construction` describes the covariant form of the construction, and {prf:ref}`thm-grothendieck-construction-lax-colimit` its universal property.
* {prf:ref}`ex-grothendieck-construction` contains semidirect products and categories of modules.

In what follows, $\mathcal S$ is a category, and $F$ is a pseudofunctor from $\mathcal S^{\mathrm{op}}$ to categories, in the sense of {prf:ref}`def-pseudofunctor`, where $\mathcal S^{\mathrm{op}}$ is regarded as a bicategory with only identity $2$-morphisms. So $F$ consists of the following data: a category $F(S)$ for every object $S$ of $\mathcal S$, a functor $f^*\colon F(S)\to F(R)$ for every morphism $f\colon R\to S$, natural isomorphisms
$\varepsilon_S\colon1\Rightarrow1_S^*$, and natural isomorphisms $\mu_{f,g}\colon f^*g^*\Rightarrow(gf)^*$ for $f\colon R\to S$ and $g\colon S\to T$. They satisfy

$$
\begin{aligned}
\mu_{1_R,f}\,(\varepsilon_Rf^*)&=1=\mu_{f,1_S}\,(f^*\varepsilon_S),\\
\mu_{gf,h}\,(\mu_{f,g}h^*)&=\mu_{f,hg}\,(f^*\mu_{g,h})
\end{aligned}
$$

for a further morphism $h$ with source $T$. A functor from $\mathcal S^{\mathrm{op}}$ to categories is the special case in which all $\varepsilon_S$ and $\mu_{f,g}$ are identities.

## The fibred category of a pseudofunctor

:::{prf:definition} Grothendieck construction
:label: def-grothendieck-construction

The *Grothendieck construction* $\int F$ is the following category over $\mathcal S$. Its objects are the pairs $(S,a)$ of an object $S$ of $\mathcal S$ and an object $a$ of $F(S)$. A morphism $(R,b)\to(S,a)$ is a pair $(f,u)$ of morphisms $f\colon R\to S$ of $\mathcal S$ and $u\colon b\to f^*a$ of $F(R)$. The identity of $(S,a)$ is $(1_S,\varepsilon_{S,a})$. The composite of $(f,u)\colon(Q,c)\to(R,b)$ and $(g,v)\colon(R,b)\to(S,a)$ is

$$
(g,v)(f,u)=\bigl(gf,\;\mu_{f,g,a}\,f^*(v)\,u\bigr).
$$

The functor $\int F\to\mathcal S$ sends $(S,a)$ to $S$ and $(f,u)$ to $f$.
:::

:::{prf:theorem} The fibred category of a pseudofunctor
:label: thm-grothendieck-construction-fibred

1. The category axioms hold in $\int F$, and $\int F$ is fibred over $\mathcal S$. For $f\colon R\to S$ and an object $a$ of $F(S)$, the morphism $(f,1_{f^*a})$ from $(R,f^*a)$ to $(S,a)$ is strongly Cartesian. A morphism $(f,u)$ is Cartesian if and only if $u$ is an isomorphism.
1. The rules $a\mapsto(S,a)$ and $u\mapsto(1_S,\varepsilon_{S,a'}u)$, for $u\colon a\to a'$, form an isomorphism from $F(S)$ to the fibre of $\int F$ over $S$.

:::

:::{prf:proof}
(1) For $(f,u)\colon(R,b)\to(S,a)$ the composites with the identities have the second components

$$
\mu_{1_R,f,a}\,1_R^*(u)\,\varepsilon_{R,b}=\mu_{1_R,f,a}\,\varepsilon_{R,f^*a}\,u=u,\qquad\mu_{f,1_S,a}\,f^*(\varepsilon_{S,a})\,u=u.
$$

For three morphisms $(f,u)$, $(g,v)$, and $(h,w)$ that can be composed in this order, where $d$ is the second component of the target of $(h,w)$, the second components of the two composites are

$$
\begin{aligned}
\mu_{gf,h,d}\,(gf)^*(w)\,\mu_{f,g}\,f^*(v)\,u&=\mu_{gf,h,d}\,\mu_{f,g,h^*d}\,f^*g^*(w)\,f^*(v)\,u,\\
\mu_{f,hg,d}\,f^*\bigl(\mu_{g,h,d}\,g^*(w)\,v\bigr)\,u&=\mu_{f,hg,d}\,f^*(\mu_{g,h,d})\,f^*g^*(w)\,f^*(v)\,u.
\end{aligned}
$$

They are equal by the last equation for $\mu$. So $\int F$ is a category.

Let $g\colon Q\to R$ and let $(fg,w)\colon(Q,c)\to(S,a)$ be a morphism. The composite of $(g,u)\colon(Q,c)\to(R,f^*a)$ and $(f,1)$ is $(fg,\mu_{g,f,a}u)$. It is equal to $(fg,w)$ if and only if $u=\mu_{g,f,a}^{-1}w$. So $(f,1)$ is strongly Cartesian, and $\int F$ is fibred by {prf:ref}`thm-fibred-category-characterisation`. For $u\colon b\to f^*a$ we have

$$
(f,u)=(f,1_{f^*a})\,(1_R,\varepsilon_{R,f^*a}u).
$$

The second factor is an isomorphism if and only if $u$ is one, by (2). So the last statement follows from {prf:ref}`prop-strongly-cartesian-morphisms`(1).

(2) The composite of $(1_S,\varepsilon u)$ and $(1_S,\varepsilon v)$, for $u\colon a\to a'$ and $v\colon a'\to a''$, has the second component

$$
\mu_{1_S,1_S}\,1_S^*(\varepsilon_{S,a''}v)\,\varepsilon_{S,a'}u=\mu_{1_S,1_S}\,1_S^*(\varepsilon_{S,a''})\,\varepsilon_{S,a''}\,vu=\varepsilon_{S,a''}\,vu.
$$

So the rules define a functor to the fibre. It is bijective on objects, and on morphisms because $\varepsilon_{S,a'}$ is an isomorphism.
:::

:::{prf:theorem} Fibred categories and pseudofunctors
:label: thm-fibred-categories-pseudofunctors

Let $\mathcal X$ be fibred over $\mathcal S$ with a choice of pullbacks $\kappa_{f,a}\colon f^*a\to a$.

1. The fibres $\mathcal X_S$, the pullback functors $f^*$, the isomorphisms $\mu_{f,g}$ of {prf:ref}`prop-fibred-pullback-functors`, and the inverses $\varepsilon_S\colon1\Rightarrow1_S^*$ of the isomorphisms $\kappa_{1_S}$ form a pseudofunctor $F_{\mathcal X}$ from $\mathcal S^{\mathrm{op}}$ to categories.
1. The rules $(S,a)\mapsto a$ and $(f,u)\mapsto\kappa_{f,a}u$, for $u\colon b\to f^*a$, form an isomorphism of categories $\int F_{\mathcal X}\to\mathcal X$ over $\mathcal S$.

:::

:::{prf:proof}
(1) The three equations are equations between morphisms of a fibre with a target of the form $f^*a$ or $(hgf)^*a$. By the definition of Cartesian morphisms it is enough to prove them after composition with $\kappa_{f,a}$ or $\kappa_{hgf,a}$. By the equations $\kappa_{gf}\mu_{f,g}=\kappa_g\kappa_f$ and by naturality, we obtain for the first equation $\kappa_f\,\kappa_{1_R}\,\varepsilon_R=\kappa_f$ and for the second one
$\kappa_{1_S}\,\kappa_f\,f^*(\varepsilon_S)=\kappa_{1_S}\,\varepsilon_S\,\kappa_f=\kappa_f$. Both sides of the third equation give $\kappa_h\,\kappa_g\,\kappa_f$.

(2) The identity $(1_S,\varepsilon_{S,a})$ is sent to $\kappa_{1_S,a}\varepsilon_{S,a}=1_a$. For composites,

$$
\kappa_{gf,a}\,\mu_{f,g,a}\,f^*(v)\,u=\kappa_{g,a}\,\kappa_{f,g^*a}\,f^*(v)\,u=(\kappa_{g,a}v)(\kappa_{f,b}u).
$$

The functor is bijective on objects. By {prf:ref}`prop-fibred-pullback-functors`(4) every morphism of $\mathcal X$ over $f$ with target $a$ is $\kappa_{f,a}u$ for a unique $u$, so it is bijective on morphisms.
:::

## Functoriality

Let $G$ be another pseudofunctor from $\mathcal S^{\mathrm{op}}$ to categories. A strong transformation $\alpha\colon F\Rightarrow G$ in the sense of {prf:ref}`def-lax-transformation` consists of functors $\alpha_S\colon F(S)\to G(S)$ and of natural isomorphisms $\alpha_f\colon f^*\alpha_S\Rightarrow\alpha_Rf^*$ for $f\colon R\to S$. We write $t_f=\alpha_f^{-1}\colon\alpha_Rf^*\Rightarrow f^*\alpha_S$. The conditions on $\alpha$ are equivalent to

$$
t_{1_S}\,(\alpha_S\varepsilon_S)=\varepsilon_S\alpha_S,\qquad t_{gf}\,(\alpha_Q\,\mu_{f,g})=(\mu_{f,g}\,\alpha_S)\,(f^*t_g)\,(t_fg^*)
$$

for $f\colon Q\to R$ and $g\colon R\to S$.

:::{prf:proposition} Transformations and the Grothendieck construction
:label: prop-grothendieck-construction-transformations

Let $F$, $G$, and $H$ be pseudofunctors from $\mathcal S^{\mathrm{op}}$ to categories.

1. A strong transformation $\alpha\colon F\Rightarrow G$ gives a morphism of fibred categories $\int\alpha\colon\int F\to\int G$ by

   $$
   (S,a)\mapsto(S,\alpha_Sa),\qquad(f,u)\mapsto(f,\;t_{f,a}\,\alpha_R(u)).
   $$
1. We have $\int1_F=1$, and $\int\beta\alpha=\int\beta\int\alpha$ for strong transformations $\alpha\colon F\Rightarrow G$ and $\beta\colon G\Rightarrow H$.
1. Every morphism of fibred categories $\int F\to\int G$ is $\int\alpha$ for a unique strong transformation $\alpha$.
1. The functor $\int\alpha$ is an equivalence of categories if and only if all functors $\alpha_S$ are equivalences.

:::

:::{prf:proof}
(1) The identity $(1_S,\varepsilon_{S,a})$ is sent to the identity by the first condition on $t$. For $(f,u)$ and $(g,v)$ as in {prf:ref}`def-grothendieck-construction` the second condition and the naturality of $t_f$ give

$$
\begin{aligned}
t_{gf,a}\,\alpha_Q\bigl(\mu_{f,g,a}\,f^*(v)\,u\bigr)&=\mu_{f,g,\alpha_Sa}\,f^*(t_{g,a})\,t_{f,g^*a}\,\alpha_Q(f^*v)\,\alpha_Q(u)\\
&=\mu_{f,g,\alpha_Sa}\,f^*\bigl(t_{g,a}\,\alpha_R(v)\bigr)\,t_{f,b}\,\alpha_Q(u).
\end{aligned}
$$

This is the second component of the composite of the images. If $u$ is an isomorphism, then so is $t_{f,a}\alpha_R(u)$. So $\int\alpha$ preserves Cartesian morphisms by {prf:ref}`thm-grothendieck-construction-fibred`(1).

(2) The transformation $\beta\alpha$ has the components $\beta_S\alpha_S$ and the isomorphisms $(t'_f\alpha_S)(\beta_Rt_f)$ for $f\colon R\to S$, where $t'$ belongs to $\beta$. This is the formula for the composite of the functors.

(3) Let $K\colon\int F\to\int G$ be a morphism of fibred categories. By {prf:ref}`thm-grothendieck-construction-fibred`(2) its restrictions to the fibres are functors $\alpha_S\colon F(S)\to G(S)$ with $K(1_S,\varepsilon u)=(1_S,\varepsilon\,\alpha_S(u))$. For $f\colon R\to S$ define $t_{f,a}\colon\alpha_R(f^*a)\to f^*(\alpha_Sa)$ by $K(f,1_{f^*a})=(f,t_{f,a})$. It is an isomorphism, since $K$ preserves Cartesian morphisms. We have the equations

$$
\begin{aligned}
(f,u)&=(f,1)(1_R,\varepsilon u),&(f,f^*(v))&=(1_S,\varepsilon v)(f,1),\\
(1_S,\varepsilon_{S,a})&=1_{(S,a)},&(gf,\mu_{f,g,a})&=(g,1)(f,1).
\end{aligned}
$$

We apply $K$ to them. The first one gives $K(f,u)=(f,t_{f,a}\alpha_R(u))$. With this formula the others say that $t_f$ is natural and that the two conditions on $t$ hold. So $\alpha$ with $\alpha_f=t_f^{-1}$ is the only strong transformation with $\int\alpha=K$.

(4) This is {prf:ref}`thm-fibrewise-equivalences`, since the functor that $\int\alpha$ induces on the fibres corresponds to $\alpha_S$.
:::

:::{prf:proposition} Change of the base
:label: prop-grothendieck-construction-base-change

Let $U\colon\mathcal T\to\mathcal S$ be a functor, and let $FU$ be the pseudofunctor from $\mathcal T^{\mathrm{op}}$ to categories with the categories $F(UT)$, the functors $(Uh)^*$, and the isomorphisms $\varepsilon_{UT}$ and $\mu_{Uh',Uh}$.

1. The rules $(T,a)\mapsto(UT,a)$ and $(h,u)\mapsto(Uh,u)$ define a functor $\int FU\to\int F$. Together with the projection to $\mathcal T$ it gives an isomorphism of categories $\int FU\cong\mathcal T\times_{\mathcal S}\int F$ over $\mathcal T$.
1. If $U$ is an equivalence of categories, then the functor $\int FU\to\int F$ is an equivalence of categories.

:::

:::{prf:proof}
(1) The formulas for the composition and the identities in $\int FU$ are those in $\int F$ for the images under $U$. A pair of a morphism $h\colon T'\to T$ and a morphism $(Uh,u)$ of $\int F$ is the same thing as a morphism $(h,u)$ of $\int FU$.

(2) Let $U$ be an equivalence. It is fully faithful, so $(h,u)\mapsto(Uh,u)$ is a bijection from the morphisms $(T',b)\to(T,a)$ to the morphisms $(UT',b)\to(UT,a)$. For an object $(S,a)$ of $\int F$ there is an isomorphism $s\colon UT\to S$. The morphism $(s,1)\colon(UT,s^*a)\to(S,a)$ is strongly Cartesian over an isomorphism, so it is an isomorphism by {prf:ref}`prop-strongly-cartesian-morphisms`(4). The claim follows from {prf:ref}`thm-equivalence-criterion`.
:::

## The covariant form

A pseudofunctor from $\mathcal S$ to categories gives a category that is co-fibred over $\mathcal S$.

:::{prf:proposition} Covariant Grothendieck construction
:label: prop-covariant-grothendieck-construction

Let $F$ be a pseudofunctor from $\mathcal S$ to categories. It consists of categories $F(S)$, of functors $f_*\colon F(R)\to F(S)$ for $f\colon R\to S$, and of natural isomorphisms $\varepsilon_S\colon1\Rightarrow(1_S)_*$ and $\mu_{g,f}\colon g_*f_*\Rightarrow(gf)_*$ that satisfy the equations of a pseudofunctor.

1. There is a category $\int_{\mathcal S}F$ whose objects are the pairs $(S,a)$ with $a$ in $F(S)$, and whose morphisms $(R,b)\to(S,a)$ are the pairs $(f,u)$ with $f\colon R\to S$ and $u\colon f_*b\to a$. The composite of $(f,u)\colon(Q,c)\to(R,b)$ and $(g,v)\colon(R,b)\to(S,a)$ is $(gf,\,v\,g_*(u)\,\mu_{g,f,c}^{-1})$, and the identity of $(S,a)$ is $(1_S,\varepsilon_{S,a}^{-1})$.
1. The category $\int_{\mathcal S}F$ is co-fibred over $\mathcal S$. The morphisms $(f,1)\colon(R,b)\to(S,f_*b)$ are strongly co-Cartesian, and the fibre over $S$ is isomorphic to $F(S)$.
1. A strong transformation $\alpha\colon F\Rightarrow G$ gives the functor $\int_{\mathcal S}F\to\int_{\mathcal S}G$ over $\mathcal S$ with $(S,a)\mapsto(S,\alpha_Sa)$ and $(f,u)\mapsto(f,\alpha_S(u)\,\alpha_{f,b})$, and this is compatible with composites and identities.
1. Let $P\colon\mathcal S\to\mathbf{Set}$ be a functor, and regard the sets $P(S)$ as categories with only identity morphisms. Then $\int_{\mathcal S}P$ is the category of elements of $P$ in {prf:ref}`def-universal-element`.

:::

:::{prf:proof}
For (1) and (2) consider the categories $F(S)^{\mathrm{op}}$ with the functors $(f_*)^{\mathrm{op}}$ and with the inverses of $\varepsilon_S$ and $\mu_{g,f}$, which are natural transformations $1\Rightarrow(1_S)_*^{\mathrm{op}}$ and $g_*^{\mathrm{op}}f_*^{\mathrm{op}}\Rightarrow(gf)_*^{\mathrm{op}}$. They form a pseudofunctor $F'$ from $\mathcal S=(\mathcal S^{\mathrm{op}})^{\mathrm{op}}$ to categories. The category $\int F'$ over $\mathcal S^{\mathrm{op}}$ has the morphisms $(S,a)\to(R,b)$ given by $f\colon R\to S$ and by a morphism
$a\to f_*b$ of $F(S)^{\mathrm{op}}$. So its opposite is $\int_{\mathcal S}F$, and the statements follow from {prf:ref}`thm-grothendieck-construction-fibred`. In the same way (3) follows from {prf:ref}`prop-grothendieck-construction-transformations`, since the isomorphisms $t_f$ for the opposite functors are the $\alpha_f$.

(4) A morphism $(R,b)\to(S,a)$ is a morphism $f\colon R\to S$ with $P(f)(b)=a$.
:::

:::{prf:theorem} Universal property of the Grothendieck construction
:label: thm-grothendieck-construction-lax-colimit

Let $F$ be a pseudofunctor from $\mathcal S$ to categories as in {prf:ref}`prop-covariant-grothendieck-construction`, with the functors $\iota_S\colon F(S)\to\int_{\mathcal S}F$ to the fibres, and let $\iota_f\colon\iota_R\Rightarrow\iota_Sf_*$ be the natural transformation with the components $(f,1)\colon(R,b)\to(S,f_*b)$. Let $\mathcal E$ be a category. The functors $E\colon\int_{\mathcal S}F\to\mathcal E$ correspond bijectively to the families of functors $E_S\colon F(S)\to\mathcal E$ and of natural transformations $E_f\colon E_R\Rightarrow E_Sf_*$, for all $f\colon R\to S$, with

$$
E_{1_S}=E_S\varepsilon_S,\qquad E_{gf}=(E_T\,\mu_{g,f})\,(E_g\,f_*)\,E_f\qquad(g\colon S\to T).
$$

The family of $E$ is given by $E_S=E\iota_S$ and $E_f=E\iota_f$.
:::

:::{prf:proof}
In $\int_{\mathcal S}F$ we have $(f,u)=\iota_S(u)\,(f,1_{f_*b})$ for $u\colon f_*b\to a$, where $\iota_S(u)=(1_S,u\,\varepsilon_S^{-1})$. We also have $(f',f'_*(v))=(f',1)\,\iota_R(v)$ for $f'\colon R\to S$ and $v$ in $F(R)$, and $(g,1)(f,1)=(gf,\mu_{g,f}^{-1})$, so that $(gf,1)=\iota_T(\mu_{g,f})\,(g,1)(f,1)$. Finally $(1_S,1)=\iota_S(\varepsilon_S)$. So $\iota_f$ is natural, the functors $\iota_S$ and the transformations $\iota_f$ satisfy the two equations, and hence so does the family of every functor $E$. The functor is determined by its family,
since $E(f,u)=E_S(u)\,E_{f,b}$.

Conversely, let a family be given and define $E(S,a)=E_Sa$ and $E(f,u)=E_S(u)\,E_{f,b}$. The first equation shows that $E$ preserves identities. For a morphism $(f,u)$ from $(Q,c)$ to $(R,b)$ and a morphism $(g,v)$ from $(R,b)$ to $(S,a)$ the second equation and the naturality of $E_g$ give

$$
\begin{aligned}
E\bigl(gf,\,v\,g_*(u)\,\mu_{g,f,c}^{-1}\bigr)&=E_S(v)\,E_S(g_*(u))\,E_S(\mu_{g,f,c}^{-1})\,E_{gf,c}\\
&=E_S(v)\,E_S(g_*(u))\,E_{g,f_*c}\,E_{f,c}\\
&=E_S(v)\,E_{g,b}\,E_R(u)\,E_{f,c}=E(g,v)\,E(f,u).
\end{aligned}
$$

So $E$ is a functor, and its family is the given one.
:::

:::{prf:example} Semidirect products and modules
:label: ex-grothendieck-construction

1. Let a group $G$ act on a group $N$ by automorphisms, written $n\mapsto g\cdot n$. We regard $G$ and $N$ as categories with one object. The action is a functor from $G$ to categories whose value is $N$. A morphism of the covariant Grothendieck construction is a pair $(g,n)$, and the composition is $(g',n')(g,n)=(g'g,\,n'\,(g'\cdot n))$. This is the multiplication of the semidirect product of $N$ and $G$.
1. For a commutative ring $R$ let $F(R)$ be the category of $R$-modules, and let $f^*$ be the restriction of scalars along $f\colon R\to S$. This is a functor from the opposite of the category of commutative rings to categories, and $\int F$ is the category of pairs $(R,M)$ in {prf:ref}`ex-fibred-categories`(3). The extension of scalars $f_*M=S\otimes_RM$ is a pseudofunctor on commutative rings and not a functor, since $T\otimes_S(S\otimes_RM)$ and $T\otimes_RM$ are only isomorphic. Its covariant Grothendieck construction is isomorphic to the same category, because the $S$-linear maps
   $S\otimes_RM\to N$ correspond to the $R$-linear maps $M\to f^*N$.

:::

% history

The construction is in the seminar SGA 1. The seminar associates a pseudofunctor with a fibred category with chosen pullbacks, where pullbacks along identities are identities, and constructs the category of a pseudofunctor as the inverse. The compatibility morphisms of a pseudofunctor need not be isomorphisms in the seminar, and they are isomorphisms if and only if the category is fibred (Exposé VI, Proposition 7.2 of {cite}`SGA1`). The seminar also describes the functors between two such categories (Exposé VI, Sections 7, 8, and 12 of {cite}`SGA1`). The definition of a fibred category in Grothendieck's talk of 1959 already consists of the data of such a pseudofunctor, with values that are strictly compatible with identities (Définition 1.1 of {cite}`Grothendieck1960Descent`). Vistoli's notes explain both directions of the correspondence (Sections 3.1.2 and 3.1.3 of {cite}`Vistoli2005`), and the Stacks Project treats the case of functors separately (Tag 02XV of {cite}`StacksProject`). Johnson and
Yau prove that the construction is a $2$-equivalence from pseudofunctors, strong transformations, and modifications to fibred categories, morphisms of fibred categories, and vertical natural transformations (Theorem 10.6.16 of {cite}`JohnsonYau2020`).

% formalisation-note

In Mathlib, the construction for functors from a category to categories is by Kim Morrison and Sina Hazratpour in `Mathlib/CategoryTheory/Grothendieck.lean`, with the functoriality, the change of the base, and the functors out of the construction. The file `Mathlib/CategoryTheory/Bicategory/Grothendieck.lean` by Calle Sönne and Joseph Hua treats pseudofunctors in both variances. The contravariant form is called co-Grothendieck construction there. That it is a fibred category is proved by Sönne, Fernando Chu, and Christian Merten in
`Mathlib/CategoryTheory/FiberedCategory/Grothendieck.lean`. The links do not cover {prf:ref}`thm-fibred-categories-pseudofunctors` and {prf:ref}`ex-grothendieck-construction`.
