(sec-kan-extensions)=
# Kan extensions

A Kan extension is a universal solution to the problem of extending a functor along another functor.
For example, let $\mathbb Q$ and $\mathbb R$ be the ordered sets of rational and real numbers, regarded as categories. The increasing function
$x\mapsto2^x$ on $\mathbb Q$ has a left Kan extension along the inclusion $\mathbb Q\to\mathbb R$, namely the function that sends a real number $r$ to the
supremum of the numbers $2^x$ with $x\in\mathbb Q$ and $x\leq r$. This is $2^r$. In general, a colimit takes the place of the supremum.

Limits, colimits, and adjoint functors are special cases of Kan extensions.

This page contains the following statements.

* {prf:ref}`def-kan-extension` describes left and right Kan extensions.
* {prf:ref}`prop-kan-adjunction` expresses Kan extensions as adjoints of restriction.
* {prf:ref}`def-pointwise-kan-extension` describes pointwise Kan extensions.
* {prf:ref}`thm-pointwise-kan` constructs Kan extensions from colimits and limits.
* {prf:ref}`cor-kan-existence` describes Kan extensions with values in complete and cocomplete categories.
* {prf:ref}`prop-kan-coend` expresses a left Kan extension as a coend.
* {prf:ref}`prop-kan-fully-faithful` describes Kan extensions along fully faithful functors.
* {prf:ref}`prop-adjoints-preserve-kan` shows that left adjoints preserve left Kan extensions.
* {prf:ref}`thm-pointwise-representables` characterises pointwise Kan extensions by representable functors.
* {prf:ref}`thm-colimits-as-kan` expresses colimits as Kan extensions.
* {prf:ref}`thm-adjoints-as-kan` characterises functors with a left adjoint by Kan extensions.
* {prf:ref}`ex-kan-extensions` describes induced representations and some Kan extensions that do not extend the functor or do not exist.

:::{prf:definition} Kan extension
:label: def-kan-extension

For functors $S,S'\colon\mathcal D\to\mathcal E$ and $K\colon\mathcal C\to\mathcal D$ and a natural transformation $\sigma\colon S\Rightarrow S'$, the natural
transformation $SK\Rightarrow S'K$ with components $\sigma_{Kc}$ is written $\sigma K$. For a functor $H$ on $\mathcal E$, the one with components $H\sigma_d$ is written $H\sigma$.

Let $K\colon\mathcal C\to\mathcal D$ and $T\colon\mathcal C\to\mathcal E$ be functors. A *left Kan extension* of $T$ along $K$ is a functor
$L\colon\mathcal D\to\mathcal E$ with a natural transformation $\eta\colon T\Rightarrow LK$, its *unit*, such that for every functor
$S\colon\mathcal D\to\mathcal E$ and every natural transformation $\alpha\colon T\Rightarrow SK$ there is a unique natural transformation
$\sigma\colon L\Rightarrow S$ with

$$
\sigma K\circ\eta=\alpha .
$$

A *right Kan extension* of $T$ along $K$ is a functor $R\colon\mathcal D\to\mathcal E$ with a natural transformation
$\varepsilon\colon RK\Rightarrow T$, its *counit*, such that for every $S\colon\mathcal D\to\mathcal E$ and every
$\alpha\colon SK\Rightarrow T$ there is a unique $\sigma\colon S\Rightarrow R$ with $\varepsilon\circ\sigma K=\alpha$. The functors are written
$L=\mathrm{Lan}_KT$ and $R=\mathrm{Ran}_KT$.

A functor $H\colon\mathcal E\to\mathcal X$ *preserves* the left Kan extension $(L,\eta)$ if $(HL,H\eta)$ is a left Kan extension of $HT$ along $K$. It
*preserves* the right Kan extension $(R,\varepsilon)$ if $(HR,H\varepsilon)$ is a right Kan extension of $HT$ along $K$.
:::

A right Kan extension of $T$ along $K$ is a left Kan extension of $T^{\mathrm{op}}$ along $K^{\mathrm{op}}$, with the arrows of the natural transformations reversed. So
every statement on left Kan extensions has a dual.

:::{prf:proposition} Kan extensions as adjoints
:label: prop-kan-adjunction

Let $K\colon\mathcal C\to\mathcal D$ be a functor between small categories, let $\mathcal E$ be a locally small category, and let
$K^*\colon\mathcal E^{\mathcal D}\to\mathcal E^{\mathcal C}$ be the functor that sends $S$ to $SK$ and $\sigma$ to $\sigma K$.

1. A left Kan extension $(L,\eta)$ of $T$ along $K$ gives bijections $\mathrm{Nat}(L,S)\cong\mathrm{Nat}(T,SK)$, natural in $S$, which send
   $\sigma$ to $\sigma K\circ\eta$. It is unique up to a unique isomorphism compatible with the units.
1. The functor $K^*$ has a left adjoint if and only if every functor $\mathcal C\to\mathcal E$ has a left Kan extension along $K$. The left adjoint sends $T$ to
   $\mathrm{Lan}_KT$.
1. Dually, $K^*$ has a right adjoint if and only if every functor $\mathcal C\to\mathcal E$ has a right Kan extension along $K$, and the
   right adjoint sends $T$ to $\mathrm{Ran}_KT$.
:::

:::{prf:proof}
The bijection in the first part restates the definition. The definition also says that $(L,\eta)$ is an initial object of the category $T\downarrow K^*$, whose
objects are the pairs $(S,\alpha)$ with $\alpha\colon T\Rightarrow SK$. Initial objects are unique up to a unique isomorphism. By
{prf:ref}`prop-adjoint-universal-arrows`, $K^*$ has a left adjoint if and only if $T\downarrow K^*$ has an initial object for every $T$, and then the left adjoint
is given by these initial objects. The third part is dual.
:::

:::{prf:definition} Pointwise Kan extension
:label: def-pointwise-kan-extension

Let $K\colon\mathcal C\to\mathcal D$ and $T\colon\mathcal C\to\mathcal E$ be functors. For an object $d$ of $\mathcal D$, let $P_d\colon K\downarrow d\to\mathcal C$ be the
projection $(c,u)\mapsto c$, where $u\colon Kc\to d$. A functor $L\colon\mathcal D\to\mathcal E$ with a natural transformation
$\eta\colon T\Rightarrow LK$ is a *pointwise left Kan extension* of $T$ along $K$ if for every object $d$ the morphisms

$$
Lu\circ\eta_c\colon Tc\to Ld,\qquad(c,u)\in K\downarrow d,
$$

form a colimit cone under $TP_d$. Dually, $R\colon\mathcal D\to\mathcal E$ with $\varepsilon\colon RK\Rightarrow T$ is a
*pointwise right Kan extension* if for every $d$ the morphisms $\varepsilon_c\circ Ru\colon Rd\to Tc$, for $u\colon d\to Kc$, form a limit cone over the
diagram $(c,u)\mapsto Tc$ on $d\downarrow K$. If the categories $K\downarrow d$ and $d\downarrow K$ are not small, cones, limits, and colimits over them are defined as for small
diagrams.
:::

The morphisms $Lu\circ\eta_c$ always form a cone. If $f\colon(c,u)\to(c',u')$ is a morphism of $K\downarrow d$, then $u'\circ Kf=u$, and
$Lu'\circ\eta_{c'}\circ Tf=Lu'\circ LKf\circ\eta_c=Lu\circ\eta_c$.

:::{prf:theorem} Colimit formula for Kan extensions
:label: thm-pointwise-kan

Let $K\colon\mathcal C\to\mathcal D$ and $T\colon\mathcal C\to\mathcal E$ be functors.

1. A pointwise left Kan extension of $T$ along $K$ is a left Kan extension of $T$ along $K$.
1. If the diagram $TP_d\colon K\downarrow d\to\mathcal E$ has a colimit for every object $d$ of $\mathcal D$, then $T$ has a
   pointwise left Kan extension along $K$, with values

   $$
   (\mathrm{Lan}_KT)(d)=\mathrm{colim}\bigl(K\downarrow d\xrightarrow{\;P_d\;}\mathcal C\xrightarrow{\;T\;}\mathcal E\bigr).
   $$

The dual statements hold for right Kan extensions, with $(\mathrm{Ran}_KT)(d)$ the limit of the diagram $(c,u)\mapsto Tc$ on $d\downarrow K$.
:::

:::{prf:proof}
Let $(L,\eta)$ be a pointwise left Kan extension, and let $\alpha\colon T\Rightarrow SK$ be a natural transformation. For every $d$ the morphisms $Su\circ\alpha_c$, for $(c,u)$ in
$K\downarrow d$, form a cone under $TP_d$. So there is a unique $\sigma_d\colon Ld\to Sd$ with

$$
\sigma_d\circ Lu\circ\eta_c=Su\circ\alpha_c\qquad\text{for all }(c,u)\in K\downarrow d .
$$

For $v\colon d\to d'$ and $(c,u)$ in $K\downarrow d$,

$$
\sigma_{d'}\circ Lv\circ Lu\circ\eta_c=S(vu)\circ\alpha_c=Sv\circ\sigma_d\circ Lu\circ\eta_c ,
$$

and hence $\sigma_{d'}\circ Lv=Sv\circ\sigma_d$. Thus $\sigma$ is natural. Taking $u=1_{Kc}$ gives $\sigma_{Kc}\circ\eta_c=\alpha_c$. Conversely, a natural transformation $\sigma$ with this property satisfies
$\sigma_d\circ Lu\circ\eta_c=Su\circ\sigma_{Kc}\circ\eta_c=Su\circ\alpha_c$, so it is unique. This proves the first part.

For the second part, choose colimit cones $\lambda^d_{(c,u)}\colon Tc\to Ld$ under the diagrams $TP_d$. For $v\colon d\to d'$ the morphisms $\lambda^{d'}_{(c,vu)}$ form a cone under
$TP_d$, so there is a unique $Lv\colon Ld\to Ld'$ with $Lv\circ\lambda^d_{(c,u)}=\lambda^{d'}_{(c,vu)}$ for all $(c,u)$. By uniqueness, $L$ is a functor. Put
$\eta_c=\lambda^{Kc}_{(c,1)}$. A morphism $f\colon c\to c'$ is a morphism $(c,Kf)\to(c',1)$ of $K\downarrow Kc'$, so

$$
LKf\circ\eta_c=\lambda^{Kc'}_{(c,Kf)}=\lambda^{Kc'}_{(c',1)}\circ Tf=\eta_{c'}\circ Tf .
$$

Thus $\eta$ is natural. As $Lu\circ\eta_c=\lambda^d_{(c,u)}$ for $u\colon Kc\to d$, the pair $(L,\eta)$ is a pointwise left Kan extension.
:::

:::{prf:corollary} Existence of Kan extensions
:label: cor-kan-existence

Let $K\colon\mathcal C\to\mathcal D$ be a functor between small categories and $\mathcal E$ a locally small category.

1. If $\mathcal E$ is cocomplete, then every functor $\mathcal C\to\mathcal E$ has a pointwise left Kan extension along $K$, and the functor
   $K^*\colon\mathcal E^{\mathcal D}\to\mathcal E^{\mathcal C}$ that sends $S$ to $SK$ has a left adjoint, which sends $T$ to $\mathrm{Lan}_KT$.
1. If $\mathcal E$ is complete, then every functor $\mathcal C\to\mathcal E$ has a pointwise right Kan extension along $K$, and $K^*$ has a
   right adjoint, which sends $T$ to $\mathrm{Ran}_KT$.

The statements on the existence of Kan extensions hold also when $\mathcal D$ is only locally small.
:::

:::{prf:proof}
If $\mathcal C$ is small and $\mathcal D$ is locally small, the categories $K\downarrow d$ and $d\downarrow K$ are small. So the colimits and limits in {prf:ref}`thm-pointwise-kan` exist. The
adjoints are given by {prf:ref}`prop-kan-adjunction`.
:::

:::{prf:proposition} Coend formula for Kan extensions
:label: prop-kan-coend

Let $K\colon\mathcal C\to\mathcal D$ and $T\colon\mathcal C\to\mathcal E$ be functors, where $\mathcal C$ is small and $\mathcal D$ is locally small. For a set $A$
and an object $x$ of $\mathcal E$ let $A\cdot x$ be the coproduct of copies of $x$ indexed by $A$, and suppose that the coproducts $\mathcal D(Kc,d)\cdot Tc'$ exist for all $c$, $c'$, and $d$. A colimit of $TP_d$ is the same thing as a coend of the
functor $(c,c')\mapsto\mathcal D(Kc,d)\cdot Tc'$. So, if these coends exist for all $d$, then $T$ has a pointwise left Kan extension along $K$, with

$$
(\mathrm{Lan}_KT)(d)\cong\int^c\mathcal D(Kc,d)\cdot Tc .
$$
:::

:::{prf:proof}
A family of morphisms $\mathcal D(Kc,d)\cdot Tc\to x$ is a family of morphisms $v_{c,u}\colon Tc\to x$ indexed by the objects $(c,u)$ of
$K\downarrow d$. It is a cowedge if for every $f\colon c\to c'$ the two induced morphisms $\mathcal D(Kc',d)\cdot Tc\to x$ are equal. On the copy of $Tc$ with index $u\colon Kc'\to d$ this
says that

$$
v_{c,u\circ Kf}=v_{c',u}\circ Tf .
$$

Since $f$ is then a morphism $(c,u\circ Kf)\to(c',u)$ of $K\downarrow d$, and every morphism of $K\downarrow d$ is of this form, this is the condition that the morphisms $v_{c,u}$ form a cone under $TP_d$. So universal
cowedges correspond to colimit cones, and {prf:ref}`thm-pointwise-kan` applies.
:::

:::{prf:proposition} Kan extensions along fully faithful functors
:label: prop-kan-fully-faithful

Let $K\colon\mathcal C\to\mathcal D$ be a fully faithful functor. If $(L,\eta)$ is a pointwise left Kan extension of $T\colon\mathcal C\to\mathcal E$ along $K$, then
$\eta\colon T\Rightarrow LK$ is an isomorphism. Dually, the counit of a pointwise right Kan extension along $K$ is an isomorphism.
:::

:::{prf:proof}
Let $c$ be an object of $\mathcal C$. For every object $(c',u)$ of $K\downarrow Kc$ there is exactly one $f\colon c'\to c$ with $Kf=u$. So $(c,1_{Kc})$ is a terminal object of
$K\downarrow Kc$. A cone $\mu$ under a diagram $G$ on a category with a terminal object $t$ is determined by its component at $t$, which can be any morphism, because
$\mu_j=\mu_t\circ G(j\to t)$. Hence the morphisms $G(j\to t)$ form a colimit cone with nadir $Gt$, and the component at $t$ of every colimit cone is an isomorphism. For the
colimit cone of {prf:ref}`def-pointwise-kan-extension` at $d=Kc$, this component is $\eta_c$.
:::

:::{prf:proposition} Adjoints preserve Kan extensions
:label: prop-adjoints-preserve-kan

Let $(L,\eta)$ be a left Kan extension of $T\colon\mathcal C\to\mathcal E$ along $K\colon\mathcal C\to\mathcal D$, and let $H\colon\mathcal E\to\mathcal X$ be a
functor that has a right adjoint. Then $H$ preserves $(L,\eta)$, that is, $(HL,H\eta)$ is a left Kan extension of $HT$ along $K$. Dually, functors that have a left adjoint preserve right Kan extensions.
:::

:::{prf:proof}
Let $G$ be a right adjoint of $H$. Transposing each component gives, for functors $X\colon\mathcal A\to\mathcal E$ and
$Y\colon\mathcal A\to\mathcal X$, a bijection $\mathrm{Nat}(HX,Y)\cong\mathrm{Nat}(X,GY)$, because transposition is natural. It is natural in $X$ and $Y$ and
compatible with composition with a functor $\mathcal A'\to\mathcal A$.

Let $S\colon\mathcal D\to\mathcal X$ be a functor. The transpose of $\sigma\colon HL\Rightarrow S$ is a natural transformation $\sigma'\colon L\Rightarrow GS$, and the transpose of
$\sigma K\circ H\eta\colon HT\Rightarrow SK$ is $\sigma'K\circ\eta$. The maps $\sigma\mapsto\sigma'$ and $\sigma'\mapsto\sigma'K\circ\eta$ are bijective, and so is the transposition
$\mathrm{Nat}(HT,SK)\cong\mathrm{Nat}(T,GSK)$. Therefore $\sigma\mapsto\sigma K\circ H\eta$ is bijective.
:::

:::{prf:theorem} Pointwise Kan extensions and representable functors
:label: thm-pointwise-representables

Let $K\colon\mathcal C\to\mathcal D$ and $T\colon\mathcal C\to\mathcal E$ be functors, where $\mathcal C$ is small and $\mathcal D$ and $\mathcal E$ are locally small, and
let $L\colon\mathcal D\to\mathcal E$ be a functor with a natural transformation $\eta\colon T\Rightarrow LK$. The following conditions are equivalent.

1. The pair $(L,\eta)$ is a pointwise left Kan extension of $T$ along $K$.
1. For every object $x$ of $\mathcal E$ the functor $\mathcal E(L-,x)\colon\mathcal D^{\mathrm{op}}\to\mathbf{Set}$, with the natural transformation
   $\mathcal E(\eta,x)\colon\mathcal E(LK-,x)\Rightarrow\mathcal E(T-,x)$, is a right Kan extension of
   $\mathcal E(T-,x)$ along $K^{\mathrm{op}}$.
:::

:::{prf:proof}
Let $(L,\eta)$ be pointwise. The functor $\mathcal E(-,x)\colon\mathcal E^{\mathrm{op}}\to\mathbf{Set}$ sends colimit cones of $\mathcal E$ to limit cones, by
{prf:ref}`prop-representables-preserve-limits`. So $\mathcal E(L-,x)$ is a pointwise right Kan extension of $\mathcal E(T-,x)$ along $K^{\mathrm{op}}$. It is a right Kan extension by the dual of
{prf:ref}`thm-pointwise-kan`.

Assume the second condition, and let $d$ be an object of $\mathcal D$. The universal property for the functor
$\mathcal D(-,d)\colon\mathcal D^{\mathrm{op}}\to\mathbf{Set}$ is a bijection

$$
\mathrm{Nat}(\mathcal D(-,d),\mathcal E(L-,x))\cong\mathrm{Nat}(\mathcal D(K-,d),\mathcal E(T-,x)).
$$

By the Yoneda lemma, {prf:ref}`thm-yoneda`, the elements of the left side correspond to the morphisms $g\colon Ld\to x$, where $g$ gives the natural transformation $u\mapsto g\circ Lu$. Its image on the right side sends
$u\colon Kc\to d$ to $g\circ Lu\circ\eta_c$. A natural transformation $\beta\colon\mathcal D(K-,d)\Rightarrow\mathcal E(T-,x)$ is a family of morphisms
$\beta_c(u)\colon Tc\to x$ indexed by the objects $(c,u)$ of $K\downarrow d$ with $\beta_{c'}(u)\circ Tf=\beta_c(u\circ Kf)$ for $f\colon c\to c'$ and $u\colon Kc'\to d$. This is the same thing as a cone
under $TP_d$ with nadir $x$. So every cone under $TP_d$ with nadir $x$ factors through the cone with components $Lu\circ\eta_c$ by a unique morphism
$g\colon Ld\to x$. As $x$ is arbitrary, that cone is a colimit cone.
:::

:::{prf:theorem} Colimits as Kan extensions
:label: thm-colimits-as-kan

Let $T\colon\mathcal C\to\mathcal E$ be a diagram on a small category $\mathcal C$.

1. Let $\mathbf 1$ be the category with one object and one morphism. A left Kan extension of $T$ along the functor $\mathcal C\to\mathbf 1$ is the same thing as a colimit of $T$, where the unit is the
   colimit cone.
1. Let $(L,\eta)$ be a left Kan extension of $T$ along a functor $K\colon\mathcal C\to\mathcal D$, where $\mathcal D$ is small. Then $T$ has a colimit if and only if $L$ has one, and in that case
   $\mathrm{colim}\,T\cong\mathrm{colim}\,L$.

The dual statements hold for limits and right Kan extensions.
:::

:::{prf:proof}
A functor $\mathbf 1\to\mathcal E$ is an object $x$ of $\mathcal E$. A natural transformation from $T$ to its composite with $\mathcal C\to\mathbf 1$ is a cone
under $T$ with nadir $x$. So the universal property of a left Kan extension along $\mathcal C\to\mathbf 1$ is that of a colimit.

For the second part, let $\Delta x\colon\mathcal D\to\mathcal E$ be the constant functor at $x$. Then $\Delta x\circ K$ is constant at $x$ too, and
$\sigma\mapsto\sigma K\circ\eta$ is a bijection from the cones under $L$ with nadir $x$ to the cones under $T$ with nadir $x$. It is compatible with composition with a morphism
$x\to x'$. So the colimit cones correspond.
:::

:::{prf:theorem} Adjoint functors as Kan extensions
:label: thm-adjoints-as-kan

Let $G\colon\mathcal E\to\mathcal D$ be a functor.

1. If $F$ is a left adjoint of $G$ with counit $\varepsilon\colon FG\Rightarrow1_{\mathcal E}$, then for every functor $H\colon\mathcal E\to\mathcal X$ the functor $HF$
   with $H\varepsilon\colon HFG\Rightarrow H$ is a right Kan extension of $H$ along $G$. In particular, $(F,\varepsilon)$ is a right Kan extension of
   $1_{\mathcal E}$ along $G$, and every functor on $\mathcal E$ preserves it.
1. If $(F,\varepsilon)$ is a right Kan extension of $1_{\mathcal E}$ along $G$, and if $(GF,G\varepsilon)$ is a right Kan extension of $G$ along $G$, then
   $F$ is a left adjoint of $G$ with counit $\varepsilon$.

Dually, a functor $F$ has a right adjoint if and only if the identity has a left Kan extension along $F$ that $F$ preserves.
:::

:::{prf:proof}
Let $\eta\colon1_{\mathcal D}\Rightarrow GF$ be the unit of the adjunction. Let $S\colon\mathcal D\to\mathcal X$ be a functor and $\alpha\colon SG\Rightarrow H$ a natural
transformation. Put $\sigma=\alpha F\circ S\eta\colon S\Rightarrow HF$. By the naturality of $\alpha$ and a triangle identity,

$$
H\varepsilon\circ\sigma G=H\varepsilon\circ\alpha FG\circ S\eta G=\alpha\circ SG\varepsilon\circ S\eta G=\alpha .
$$

If $\sigma\colon S\Rightarrow HF$ is any natural transformation with $H\varepsilon\circ\sigma G=\alpha$, then by the naturality of $\sigma$ and the other triangle identity

$$
\alpha F\circ S\eta=H\varepsilon F\circ\sigma GF\circ S\eta=H\varepsilon F\circ HF\eta\circ\sigma=\sigma .
$$

So $\sigma$ is unique, and the first part is proved.

For the second part, the universal property of $(GF,G\varepsilon)$ gives a unique $\eta\colon1_{\mathcal D}\Rightarrow GF$ with $G\varepsilon\circ\eta G=1_G$. This is
one triangle identity. For the other one, put $\tau=\varepsilon F\circ F\eta\colon F\Rightarrow F$. By the naturality of $\varepsilon$,

$$
\varepsilon\circ\tau G=\varepsilon\circ\varepsilon FG\circ F\eta G=\varepsilon\circ FG\varepsilon\circ F\eta G=\varepsilon\circ F(G\varepsilon\circ\eta G)=\varepsilon .
$$

The universal property of $(F,\varepsilon)$ gives $\tau=1_F$. By {prf:ref}`thm-adjunction-unit-counit`, $F$ is left adjoint to $G$ with unit $\eta$ and counit $\varepsilon$.
The last statement is the dual.
:::

:::{prf:example} Induced representations and other Kan extensions
:label: ex-kan-extensions

1. Let $H$ be a subgroup of a group $G$, let $k$ be a commutative ring, and regard the groups as categories with one object. A functor $V$ from $H$ to $k$-modules is
   a module over the group ring $k[H]$. Its left Kan extension along the inclusion $H\to G$ is the induced module $k[G]\otimes_{k[H]}V$, and its right Kan extension is the coinduced module
   $\mathrm{Hom}_{k[H]}(k[G],V)$ ({prf:ref}`def-induced-module`). By {prf:ref}`prop-kan-adjunction` this says that they are the values of the left and of the right adjoint of restriction.
   Indeed, for a $k[G]$-module $W$, sending $\varphi\colon k[G]\otimes_{k[H]}V\to W$ to the map $v\mapsto\varphi(1\otimes v)$ is a bijection from the $k[G]$-linear maps to the $k[H]$-linear maps $V\to W$, and sending
   $\psi\colon W\to\mathrm{Hom}_{k[H]}(k[G],V)$ to the map $w\mapsto\psi(w)(1)$ is a bijection from the $k[G]$-linear maps to the $k[H]$-linear maps $W\to V$.
1. A left Kan extension need not extend the functor. Let $\mathcal C$ be the category with two objects and only identities. The left Kan extension of $T\colon\mathcal C\to\mathbf{Set}$ along
   $\mathcal C\to\mathbf 1$ is, by {prf:ref}`thm-colimits-as-kan`, the disjoint union of the two values of $T$, and the unit consists of the two inclusions.
1. A Kan extension need not exist. Let $\mathcal C$, $\mathcal D$, and $\mathcal E$ have only identities as morphisms, and let $\mathcal E$ have at least two objects. If $K\colon\mathcal C\to\mathcal D$ is not surjective on objects, no functor
   $T\colon\mathcal C\to\mathcal E$ has a Kan extension along $K$. For natural transformations are then equalities, and a functor
   $L$ with $LK=T$ can be changed at an object outside the image of $K$.
:::

% history

Kan constructed these extensions by colimits and limits, for functors with values in sets. Mac Lane's text refers for this case to Kan's paper on adjoint functors
{cite:p}`Kan1958`, (Section X.3, p. 239 of {cite}`MacLane1998`), and his notes to the chapter to a paper of 1960 (Notes to Chapter X, p. 250 of {cite}`MacLane1998`). The same notes say that the
importance of the construction was understood only gradually. In his thesis of 1963, Lawvere used the extensions for the semantics of algebraic theories, and he later counted them among its main ideas
(Author's comments, Section 1, p. 8 of {cite}`Lawvere2004`), (Notes to Chapter X, p. 250 of {cite}`MacLane1998`). Mac Lane attributes the coend formula of {prf:ref}`prop-kan-coend` to an unpublished
paper of Ulmer. For categories enriched in a closed category he names unpublished work of Bénabou, the paper of Day and Kelly {cite:p}`DayKelly1969`, and the book of
Dubuc {cite:p}`Dubuc1970`, in which this formula has a central role (Notes to Chapter X, p. 250 of {cite}`MacLane1998`). He attributes the criterion of {prf:ref}`thm-adjoints-as-kan` to Bénabou {cite:p}`Benabou1965`,
(Notes to Chapter X, p. 250 of {cite}`MacLane1998`).

In Mac Lane's book a right Kan extension is pointwise if representable functors preserve it. The second condition of {prf:ref}`thm-pointwise-representables` is the dual form of this for left Kan extensions. Mac Lane thanks Kelly for suggesting the use of pointwise Kan extensions
(Section X.5 and Notes to Chapter X of {cite}`MacLane1998`). In his own book Kelly reserves the name Kan extension for them (Section 4.3, p. 65 of {cite}`Kelly2005`).

The page follows Mac Lane's Chapter X {cite:p}`MacLane1998` and Riehl's Chapter 6 {cite:p}`Riehl2016`. Borceux (Section 3.7 of {cite}`Borceux1994Vol1`) and Kashiwara and Schapira
(Section 2.3 of {cite}`KashiwaraSchapira2006`) treat the case in which the colimits of the formula exist. The derived functors of homological algebra are another example of Kan extensions, as Mac Lane notes
(Notes to Chapter X, p. 250 of {cite}`MacLane1998`).

% formalisation-note

In Mathlib, Kan extensions are defined by Joël Riou in `Mathlib/CategoryTheory/Functor/KanExtension/Basic.lean`. The files
`Pointwise.lean`, `Adjunction.lean`, and `AdjunctionPreserves.lean` in the same directory, also by Joël Riou, contain the colimit formula, the adjunctions with restriction, and the
preservation by adjoints. {prf:ref}`thm-adjoints-as-kan` is formalised for bicategories by Yuma Mizuno in `Mathlib/CategoryTheory/Bicategory/Kan/Adjunction.lean`.
The links do not cover {prf:ref}`prop-kan-coend`, {prf:ref}`thm-pointwise-representables`, and {prf:ref}`ex-kan-extensions`.
