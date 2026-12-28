(sec-subobject-classifiers)=
# Subobject classifiers and elementary toposes

A subobject classifier is an object that parametrises the subobjects of all objects of a category, as the set of the two truth values does for sets. A subset $U$ of a set $X$ is determined by its characteristic function $X\to\{0,1\}$, which has the value $1$ exactly at the
elements of $U$. Every function $X\to\{0,1\}$ is the characteristic function of one subset.

In other categories the object of truth values can be larger. For a category of presheaves, its elements are sieves, and for sheaves on a site they are the sieves that are closed for the topology. A category with finite limits that has a subobject classifier and is Cartesian closed
is called an elementary topos. All Grothendieck toposes are elementary toposes.

This page contains the following statements.

* {prf:ref}`def-subterminal-object` introduces subterminal objects, and {prf:ref}`prop-subterminal-object` describes them.
* {prf:ref}`def-subobject-classifier` introduces subobject classifiers, and {prf:ref}`prop-subobject-classifier` shows that they are unique up to isomorphism.
* {prf:ref}`thm-subobject-classifier-representability` says that a subobject classifier represents the functor of subobjects, and {prf:ref}`thm-subobject-classifier-monomorphisms` describes the monomorphisms of a category with a subobject classifier.
* {prf:ref}`ex-subobject-classifiers` treats sets, and categories without a subobject classifier.
* {prf:ref}`thm-presheaf-subobject-classifier` describes the subobject classifier of a category of presheaves. {prf:ref}`def-closed-sieve` introduces closed sieves, and {prf:ref}`thm-sheaf-subobject-classifier` describes the subobject classifier of a category of
  sheaves.
* {prf:ref}`thm-presheaf-exponentials` describes exponentials of presheaves and of sheaves.
* {prf:ref}`def-elementary-topos` introduces elementary toposes, and {prf:ref}`cor-grothendieck-elementary-topos` shows that Grothendieck toposes are elementary toposes.

A terminal object is denoted by $1$, and the morphism from $X$ to it by $!_X\colon X\to1$. Subobjects are treated on [](#sec-subobjects), and sheaves on a site on [](#sec-grothendieck-toposes).

:::{prf:definition} Subterminal object
:label: def-subterminal-object

An object $U$ of a category $\mathcal C$ is *subterminal* if any two morphisms $T\to U$ with the same domain are equal.
:::

:::{prf:proposition} Characterisation of subterminal objects
:label: prop-subterminal-object

Let $U$ be an object of a category $\mathcal C$.

1. Suppose that $\mathcal C$ has a terminal object $1$. Then $U$ is subterminal if and only if $!_U\colon U\to1$ is a monomorphism. The assignment $U\mapsto[!_U]$ is a bijection from the isomorphism classes of subterminal objects to $\mathrm{Sub}(1)$, and
   $[!_U]\leq[!_V]$ if and only if there is a morphism $U\to V$.
1. Suppose that the product $U\times U$ exists. Then $U$ is subterminal if and only if the diagonal $U\to U\times U$ is an isomorphism, and if and only if the two projections $U\times U\to U$ are equal.
1. A strict initial object is subterminal.
:::

:::{prf:proof}
For the first part, $!_Uu=!_Uv$ holds for all morphisms $u,v\colon T\to U$. So $!_U$ is a monomorphism if and only if all these pairs are equal. Every monomorphism to $1$ is of the form $!_U$ for a subterminal object $U$. The inequality $[!_U]\leq[!_V]$ means that $!_U=!_Vt$ for some
$t\colon U\to V$, and this equation holds for every morphism $t$. By {prf:ref}`prop-subobject-order`, $[!_U]=[!_V]$ if and only if $U\cong V$.

For the second part, let $p$ and $q$ be the projections and $\Delta$ the diagonal, so $p\Delta=q\Delta=1_U$. If $U$ is subterminal, then $p=q$. If $p=q$, then $p\Delta p=p$ and $q\Delta p=p=q$, so $\Delta p=1$ and $\Delta$ is an isomorphism. If $\Delta$ is an isomorphism, then
$p=\Delta^{-1}=q$. So for morphisms $u,v\colon T\to U$ one has $u=p(u,v)=q(u,v)=v$. The third part holds because an object with a morphism to a strict initial object is initial, by {prf:ref}`prop-strict-initial-object`.
:::

:::{prf:definition} Subobject classifier
:label: def-subobject-classifier

Let $\mathcal C$ be a category with a terminal object $1$. A *subobject classifier* of $\mathcal C$ is an object $\Omega$ with a morphism $\tau\colon1\to\Omega$ such that for every monomorphism $m\colon U\to X$ there is exactly one morphism $\chi_m\colon X\to\Omega$ for which
the square

$$
\begin{array}{ccc}
U & \xrightarrow{\;!_U\;} & 1\\
{\scriptstyle m}\downarrow & & \downarrow{\scriptstyle\tau}\\
X & \xrightarrow{\;\chi_m\;} & \Omega
\end{array}
$$

is a pullback square. The morphism $\chi_m$ is the *characteristic morphism* of $m$, and $\tau$ is called the *truth morphism*.
:::

Every morphism with domain $1$ is a monomorphism, in particular $\tau$. Equivalent monomorphisms have the same characteristic morphism.

:::{prf:proposition} Uniqueness of subobject classifiers
:label: prop-subobject-classifier

1. Let $\tau\colon\Omega_0\to\Omega$ be a monomorphism of a category $\mathcal C$. Suppose that for every monomorphism $m\colon U\to X$ there is exactly one morphism $\chi\colon X\to\Omega$ such that, for some morphism $U\to\Omega_0$, the morphisms $m$, $\chi$, and $\tau$ and
   this morphism form a pullback square. Then $\Omega_0$ is a terminal object, and $\Omega$ with $\tau$ is a subobject classifier.
1. Let $\tau\colon1\to\Omega$ and $\tau'\colon1\to\Omega'$ be subobject classifiers of a category. There is exactly one isomorphism $\varphi\colon\Omega\to\Omega'$ with $\varphi\tau=\tau'$.
1. Let $F\colon\mathcal C\to\mathcal D$ be an equivalence of categories. If $\tau\colon1\to\Omega$ is a subobject classifier of $\mathcal C$, then $F\tau\colon F1\to F\Omega$ is a subobject classifier of $\mathcal D$.
:::

:::{prf:proof}
For the first part, let $X$ be an object. The monomorphism $1_X$ has a pullback square as in the assumption, so there is a morphism $X\to\Omega_0$. Let $u,v\colon X\to\Omega_0$ be morphisms. The square with the sides $1_X$, $u$, $\tau u$, and $\tau$ is a pullback square: if
$b\colon T\to X$ and $c\colon T\to\Omega_0$ satisfy $\tau ub=\tau c$, then $c=ub$, because $\tau$ is a monomorphism. The same holds for $v$. So $\tau u$ and $\tau v$ both belong to the monomorphism $1_X$, and $\tau u=\tau v$ by the uniqueness. Hence $u=v$. So $\Omega_0$ is
terminal, and the rest is the definition.

For the second part, let $\varphi\colon\Omega\to\Omega'$ be the characteristic morphism of $\tau$ with respect to $\tau'$, and $\varphi'\colon\Omega'\to\Omega$ that of $\tau'$ with respect to $\tau$. By {prf:ref}`thm-pullback-pasting` the morphism $\varphi'\varphi$ is the
characteristic morphism of $\tau$ with respect to $\tau$, and so is $1_\Omega$. So $\varphi'\varphi=1$, and in the same way $\varphi\varphi'=1$. An isomorphism $\psi$ with $\psi\tau=\tau'$ gives a pullback square with the sides $1_1$, $\tau$, $\psi$, and $\tau'$, by
{prf:ref}`prop-pullback-stability`. So $\psi=\varphi$.

For the third part, $F$ is fully faithful and essentially surjective by {prf:ref}`thm-equivalence-criterion`. So it preserves and reflects terminal objects, monomorphisms, and pullback squares. Every monomorphism of $\mathcal D$ is isomorphic to a morphism $Fm\colon FU\to FX$ for a
monomorphism $m$ of $\mathcal C$, and the morphisms $FX\to F\Omega$ are the morphisms $F\chi$ with $\chi\colon X\to\Omega$. So the condition for $\tau$ gives the condition for $F\tau$.
:::

:::{prf:theorem} Representability of the functor of subobjects
:label: thm-subobject-classifier-representability

Let $\mathcal C$ be a locally small category with finite limits.

1. If $\tau\colon1\to\Omega$ is a subobject classifier, then for every object $X$ the map

   $$
   \mathcal C(X,\Omega)\longrightarrow\mathrm{Sub}(X),\qquad\chi\longmapsto\chi^*[\tau],
   $$

   is a bijection, and it is natural in $X$. Its inverse sends $[m]$ to $\chi_m$.
1. The category $\mathcal C$ has a subobject classifier if and only if it is well-powered and the functor $\mathrm{Sub}\colon\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ is representable. If $\Omega$ represents this functor with the universal element $[\tau]$, then $\Omega$ with
   $\tau$ is a subobject classifier.
:::

:::{prf:proof}
Let $\tau\colon\Omega_0\to\Omega$ be a monomorphism. For a morphism $\chi\colon X\to\Omega$ and a monomorphism $m\colon U\to X$, the equation $\chi^*[\tau]=[m]$ says that $m$, $\chi$, $\tau$, and some morphism $U\to\Omega_0$ form a pullback square. If $\tau$ is a subobject
classifier, then for every $[m]$ there is exactly one such $\chi$, and this is $\chi_m$. So the map in the first part is a bijection. It is natural, since $(\chi f)^*=f^*\chi^*$ by {prf:ref}`prop-subobject-pullback`. In particular, $\mathrm{Sub}(X)$ is a set, and $\Omega$
represents $\mathrm{Sub}$.

Conversely, suppose that $\Omega$ represents $\mathrm{Sub}$ with the universal element $[\tau]$, where $\tau\colon\Omega_0\to\Omega$ is a monomorphism. For every monomorphism $m\colon U\to X$ there is exactly one $\chi\colon X\to\Omega$ with $\chi^*[\tau]=[m]$. By the first part of
{prf:ref}`prop-subobject-classifier`, $\Omega_0$ is terminal and $\Omega$ with $\tau$ is a subobject classifier.
:::

:::{prf:theorem} Monomorphisms and subobject classifiers
:label: thm-subobject-classifier-monomorphisms

Let $\mathcal C$ be a category with a subobject classifier $\tau\colon1\to\Omega$.

1. Every monomorphism $m\colon U\to X$ is an equaliser of $\chi_m$ and $\tau\,!_X$. So every monomorphism of $\mathcal C$ is regular.
1. The category $\mathcal C$ is balanced.
1. Every faithful functor from $\mathcal C$ or from $\mathcal C^{\mathrm{op}}$ to a category is conservative.
:::

:::{prf:proof}
Let $p\colon T\to X$ be a morphism. Then $\chi_mp=\tau\,!_Xp$ if and only if $\chi_mp=\tau\,!_T$. By the pullback square of {prf:ref}`def-subobject-classifier` this holds if and only if $p$ factors through $m$, and the factorisation is unique. This proves the first part. The
second part follows from {prf:ref}`prop-balanced-categories`.

For the third part, let $F$ be a faithful functor from a balanced category, and let $f$ be a morphism such that $Ff$ is an isomorphism. If $fu=fv$, then $(Ff)(Fu)=(Ff)(Fv)$, so $Fu=Fv$ and $u=v$. So $f$ is a monomorphism, and by the same argument it is an epimorphism. Hence it is an
isomorphism. The opposite of a balanced category is balanced.
:::

:::{prf:example} Sets, and categories without a subobject classifier
:label: ex-subobject-classifiers

1. In the category of sets, $\Omega=\{0,1\}$ with $\tau(*)=1$ is a subobject classifier. For an injective map $m\colon U\to X$, the characteristic morphism is the function with $\chi_m(x)=1$ if $x\in m(U)$ and $\chi_m(x)=0$ otherwise. The same holds in the category of
   finite sets.
1. The category of topological spaces has no subobject classifier, because it is not balanced. A continuous bijection need not be a homeomorphism.
1. The category of abelian groups has no subobject classifier. Suppose that $\Omega$ is one. By {prf:ref}`thm-subobject-classifier-representability` the set $\mathrm{Hom}(\mathbb Z/3,\Omega)$ has as many elements as the set of the subgroups of $\mathbb Z/3$, that is, two.
   This set is a group in which every element $x$ satisfies $3x=0$. Such a group does not have two elements.
:::

:::{prf:theorem} Subobject classifier for presheaves
:label: thm-presheaf-subobject-classifier

Let $\mathcal C$ be a small category. For an object $X$ of $\mathcal C$, let $\Omega(X)$ be the set of the sieves on $X$, and for a morphism $f\colon Y\to X$ let $\Omega(f)$ be the map $S\mapsto f^*S$. Then $\Omega$ is a presheaf. With the morphism $\tau\colon1\to\Omega$ whose value
at $X$ is the maximal sieve on $X$, it is a subobject classifier of the category of presheaves of sets on $\mathcal C$. If $A$ is a subpresheaf of a presheaf $F$, then the characteristic morphism of the inclusion is

$$
\chi_X(x)=\{f\colon Y\to X\mid F(f)(x)\in A(Y)\}\qquad\text{for $x\in F(X)$.}
$$
:::

:::{prf:proof}
One has $(fg)^*S=g^*f^*S$, so $\Omega$ is a presheaf, and pullbacks of maximal sieves are maximal. By {prf:ref}`prop-limits-functor-categories` and {prf:ref}`prop-mono-kernel-pair` a morphism of presheaves is a monomorphism if and only if its components are injective. So every
monomorphism is isomorphic to the inclusion of a subpresheaf $A\subseteq F$.

The set $\chi_X(x)$ is a sieve, because $A$ is a subpresheaf. For $g\colon Y\to X$ one has $\chi_Y(F(g)(x))=\{f\mid F(gf)(x)\in A\}=g^*\chi_X(x)$. So $\chi$ is a morphism of presheaves. The sieve $\chi_X(x)$ is maximal if and only if it contains $1_X$, that is, if and only if
$x\in A(X)$. Since pullbacks are computed objectwise, $A$ is the pullback of $\tau$ along $\chi$.

Let $\theta\colon F\to\Omega$ be another morphism for which $A$ is the pullback of $\tau$. So $\theta_Y(y)$ is maximal if and only if $y\in A(Y)$. A morphism $f\colon Y\to X$ belongs to the sieve $\theta_X(x)$ if and only if $f^*\theta_X(x)$ is maximal. Since
$f^*\theta_X(x)=\theta_Y(F(f)(x))$, this holds if and only if $F(f)(x)\in A(Y)$. So $\theta=\chi$.
:::

For a group $G$, regarded as a category with one object, presheaves are sets with an action of $G$. There are two sieves, the empty one and the maximal one. So the subobject classifier is a set with two elements and the trivial action.

:::{prf:definition} Closed sieve
:label: def-closed-sieve

Let $(\mathcal C,J)$ be a site. A sieve $S$ on an object $X$ is *closed* if every morphism $f\colon Y\to X$ for which $f^*S$ is a covering sieve of $Y$ belongs to $S$.
:::

For the site of the open subsets of a topological space, a sieve on an open set $U$ is a set of open subsets of $U$ that contains with $V$ all open subsets of $V$. It is closed if and only if it consists of all open subsets of one open set $W\subseteq U$, namely of the union of its
members.

:::{prf:theorem} Subobject classifier for sheaves
:label: thm-sheaf-subobject-classifier

Let $(\mathcal C,J)$ be a site with $\mathcal C$ small.

1. Let $F$ be a sheaf and $A$ a subpresheaf of $F$. Then $A$ is a sheaf if and only if, for every object $X$, every $x\in F(X)$, and every covering sieve $R$ of $X$ such that $F(f)(x)\in A(Y)$ for all $f\colon Y\to X$ in $R$, one has $x\in A(X)$.
1. The closed sieves form a subpresheaf $\Omega_J$ of the presheaf $\Omega$ of all sieves, and $\Omega_J$ is a sheaf.
1. The sheaf $\Omega_J$, with the morphism $\tau\colon1\to\Omega_J$ given by the maximal sieves, is a subobject classifier of $\mathrm{Sh}(\mathcal C,J)$.
:::

:::{prf:proof}
A morphism from a covering sieve $R$ of $X$, regarded as a presheaf, to a presheaf $F$ is a family of elements $x_f\in F(Y)$, one for each $f\colon Y\to X$ in $R$, such that $F(g)(x_f)=x_{fg}$ for all $g\colon Z\to Y$. It is called a matching family. The presheaf $F$ is a sheaf if
and only if for every matching family there is exactly one $x\in F(X)$ with $F(f)(x)=x_f$ for all $f\in R$.

For the first part, a matching family of $A$ is a matching family of $F$, so it is given by exactly one $x\in F(X)$. So $A$ is a sheaf if and only if these elements $x$ belong to $A(X)$. The families that occur are those of the elements $x$ with $F(f)(x)\in A(Y)$ for all
$f\in R$.

For the second part, let $S$ be a closed sieve on $X$ and let $f\colon Y\to X$ be a morphism. If $g^*(f^*S)=(fg)^*S$ is a covering sieve, then $fg\in S$, and $g\in f^*S$. So $f^*S$ is closed, and $\Omega_J$ is a subpresheaf.

Let $R$ be a covering sieve of $X$, and let $S$ and $S'$ be closed sieves on $X$ with $f^*S=f^*S'$ for all $f\in R$. Let $g\in S$. For every $h\in g^*R$ the morphism $gh$ belongs to $R$ and to $S$. So $(gh)^*S'=(gh)^*S$ is maximal, and $gh\in S'$. Hence $g^*R\subseteq g^*S'$, so
$g^*S'$ is a covering sieve, and $g\in S'$. By symmetry $S=S'$.

Let $(S_f)_{f\in R}$ be a matching family of closed sieves, so that $g^*S_f=S_{fg}$. Let $M$ be the sieve of the morphisms $fg$ with $f\in R$ and $g\in S_f$. For $f\in R$ one has $f^*M=S_f$. Indeed, $S_f\subseteq f^*M$ is clear. If $u\in f^*M$, then $fu=f'g$ with $f'\in R$ and
$g\in S_{f'}$, and $u^*S_f=S_{fu}=S_{f'g}=g^*S_{f'}$ is maximal. So $u\in S_f$. Let $S$ be the sieve of the morphisms $h$ with codomain $X$ for which $h^*M$ is a covering sieve. It is a sieve, because covering sieves are stable under base change, and it contains $M$. It is closed: let
$k$ be a morphism such that $k^*S$ is a covering sieve. For all $g\in k^*S$ the sieve $g^*(k^*M)=(kg)^*M$ is a covering sieve. So $k^*M$ is a covering sieve by the local character of the topology, and $k\in S$. Finally, for $f\in R$ a morphism $g$ belongs to $f^*S$ if and only if
$(fg)^*M=g^*S_f$ is a covering sieve, and since $S_f$ is closed this holds if and only if $g\in S_f$. So $f^*S=S_f$, and $\Omega_J$ is a sheaf.

For the third part, limits of sheaves are computed as in presheaves ({prf:ref}`prop-topos-properties`). In particular, the terminal presheaf is a sheaf, and a morphism of sheaves is a monomorphism of sheaves if and only if it is one of presheaves, by
{prf:ref}`prop-mono-kernel-pair`. Let $A$ be a subsheaf of a sheaf $F$, and let $\chi\colon F\to\Omega$ be its characteristic morphism in the category of presheaves. Let $x\in F(X)$, and let $f\colon Y\to X$ be a morphism such that $f^*\chi_X(x)$ is a covering sieve. This is
the sieve of the morphisms $g$ with $F(g)(F(f)(x))\in A$. By the first part $F(f)(x)\in A(Y)$, so $f\in\chi_X(x)$. Hence $\chi_X(x)$ is closed, and $\chi$ is a morphism to $\Omega_J$. Since $\Omega_J$ is a subpresheaf of $\Omega$, the sheaf $A$ is the pullback of
$\tau\colon1\to\Omega_J$ along $\chi$, and $\chi$ is the only morphism with this property, by {prf:ref}`thm-presheaf-subobject-classifier`.
:::

:::{prf:theorem} Exponentials of presheaves and sheaves
:label: thm-presheaf-exponentials

Let $\mathcal C$ be a small category, and let $F$ and $G$ be presheaves of sets on $\mathcal C$. Write $yX$ for the presheaf $\mathcal C(-,X)$.

1. The category of presheaves on $\mathcal C$ is Cartesian closed. The exponential $F^G$ is the presheaf $X\mapsto\mathrm{Hom}(yX\times G,F)$.
1. Let $J$ be a Grothendieck topology on $\mathcal C$. If $F$ is a sheaf, then so is $F^G$. The category $\mathrm{Sh}(\mathcal C,J)$ is Cartesian closed, and its exponentials are those of the category of presheaves.
:::

:::{prf:proof}
For a set $T$ the functor $T'\mapsto T'\times T$ on sets preserves colimits, because it has a right adjoint. Colimits and products of presheaves are computed objectwise by {prf:ref}`prop-limits-functor-categories`. So the functor $H\mapsto H\times G$ on presheaves preserves
colimits. By {prf:ref}`thm-density` every presheaf $H$ is a colimit of the presheaves $yX$, indexed by the category of elements $\int H$ with objects $(X,a)$. Using the Yoneda lemma, {prf:ref}`thm-yoneda`, one obtains bijections

$$
\begin{aligned}
\mathrm{Hom}(H\times G,F)&\cong\lim_{(X,a)}\mathrm{Hom}(yX\times G,F)=\lim_{(X,a)}F^G(X)\\
&\cong\lim_{(X,a)}\mathrm{Hom}(yX,F^G)\cong\mathrm{Hom}(H,F^G)
\end{aligned}
$$

that are natural in $H$. So $F\mapsto F^G$ is right adjoint to $H\mapsto H\times G$.

For the second part, let $F$ be a sheaf, let $R$ be a covering sieve of $X$, and let $i\colon R\to yX$ be the inclusion. It must be shown that composition with $i$ is a bijection from $\mathrm{Hom}(yX,F^G)$ to $\mathrm{Hom}(R,F^G)$, that is, that composition with $i\times1_G$ is a
bijection from $\mathrm{Hom}(yX\times G,F)$ to $\mathrm{Hom}(R\times G,F)$. Let $a$ be the associated sheaf functor. Composition with $i$ is a bijection $\mathrm{Hom}(yX,E)\to\mathrm{Hom}(R,E)$ for every sheaf $E$. Since $a$ is left adjoint to the inclusion of sheaves, composition
with $a(i)$ is a bijection $\mathrm{Hom}(a(yX),E)\to\mathrm{Hom}(aR,E)$ for every sheaf $E$, so $a(i)$ is an isomorphism. The functor $a$ preserves finite products by {prf:ref}`thm-associated-sheaf`. So $a(i\times1_G)$ is an isomorphism, and composition with
$i\times1_G$ is a bijection for morphisms to the sheaf $F$.

Products of sheaves are products of presheaves by {prf:ref}`prop-topos-properties`. So for sheaves $F$, $G$, and $H$ the bijection $\mathrm{Hom}(H\times G,F)\cong\mathrm{Hom}(H,F^G)$ of the first part is a bijection between sets of morphisms of sheaves.
:::

:::{prf:definition} Elementary topos
:label: def-elementary-topos

An *elementary topos* is a category that has finite limits, is Cartesian closed, and has a subobject classifier.
:::

The existence of finite colimits is sometimes part of the definition.

:::{prf:corollary} Grothendieck toposes are elementary toposes
:label: cor-grothendieck-elementary-topos

Every category of presheaves of sets on a small category and every Grothendieck topos is an elementary topos. The category of finite sets is an elementary topos that is not a Grothendieck topos.
:::

:::{prf:proof}
A category of presheaves has all limits, and it is an elementary topos by {prf:ref}`thm-presheaf-subobject-classifier` and {prf:ref}`thm-presheaf-exponentials`. A Grothendieck topos is equivalent to the category of sheaves on a small site. It has limits by
{prf:ref}`prop-topos-properties`, a subobject classifier by {prf:ref}`thm-sheaf-subobject-classifier` and {prf:ref}`prop-subobject-classifier`, and it is Cartesian closed by {prf:ref}`thm-presheaf-exponentials` and
{prf:ref}`prop-cartesian-closed-categories`.

The category of finite sets has finite limits, and the set of the maps between two finite sets is finite, so it is Cartesian closed. It has a subobject classifier by {prf:ref}`ex-subobject-classifiers`. It is not a Grothendieck topos, because a Grothendieck topos has all
coproducts by {prf:ref}`prop-topos-properties`, and the sets with one element have no coproduct over an infinite index set in the category of finite sets: a finite set has only finitely many maps to $\{0,1\}$.
:::

% history

Lawvere defined elementary toposes in a lecture of 1970 on quantifiers and sheaves that reports on joint work with Tierney. The definition asks for finite limits, finite colimits, Cartesian closedness, and a subobject classifier (Section 1, p. 329 of {cite}`Lawvere1971`). The definition isolates the properties of Grothendieck toposes that can be
stated without sets. The book of Mac Lane and Moerdijk begins with subobject classifiers, and shows that they exist for presheaves and for sheaves on a site (Sections I.3, I.4, and III.7 of {cite}`MacLaneMoerdijk1992`). In that book, too, finite colimits are part of the first definition of
an elementary topos (Section I.6, p. 48 of {cite}`MacLaneMoerdijk1992`).

Johnstone uses the name generic subobject for the truth morphism, and does not assume that its domain is terminal (Section A1.6 of {cite}`Johnstone2002Vol1`). Subterminal objects are used by Lack in (Section 1 of {cite}`Lack2012`).

% formalisation-note

In Mathlib, subterminal objects are treated by Bhavik Mehta in `Mathlib/CategoryTheory/Subterminal.lean`, and subobject classifiers by Charlie Conneen, Pablo Donato, and Klaus Gy in `Mathlib/CategoryTheory/Subobject/Classifier/Defs.lean`. The classifiers of
presheaves and sheaves are constructed by Edward van de Meent in `Mathlib/CategoryTheory/Topos/Sheaf.lean`. The definition of an elementary topos is not covered by the links.
