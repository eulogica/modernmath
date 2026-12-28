(sec-special-epimorphisms)=
# Strong, extremal, and effective epimorphisms

A surjective map of sets $f\colon A\to B$ exhibits $B$ as the quotient of $A$ by the relation $f(a)=f(a')$. In other categories an
epimorphism can be far from a quotient map. For example, the inclusion of the ring of integers in the field of rational numbers is an epimorphism of
rings, and it is also a monomorphism.

Several stronger conditions single out the epimorphisms that behave like quotient maps. A regular epimorphism is a coequaliser. An effective epimorphism
has the universal property of the quotient by all the relations that it satisfies. A strong epimorphism has a lifting property against monomorphisms, and an extremal
epimorphism does not factor through a smaller subobject. Each of these conditions implies the next, and in many categories some of them coincide.

This page contains the following statements.

* {prf:ref}`def-strong-epimorphism` describes strong and extremal epimorphisms and the dual classes of monomorphisms.
* {prf:ref}`def-effective-epimorphism` describes effective epimorphisms and effective epimorphic families.
* {prf:ref}`prop-epimorphism-hierarchy` compares the classes of epimorphisms.
* {prf:ref}`thm-regular-effective` characterises regular epimorphisms by kernel pairs.
* {prf:ref}`prop-strong-epi-calculus` describes composites of strong and extremal epimorphisms.
* {prf:ref}`prop-strong-extremal` compares strong and extremal epimorphisms in a category with equalisers or pullbacks.
* {prf:ref}`prop-special-epi-stability` describes pushouts of strong and regular epimorphisms.
* {prf:ref}`prop-adjoints-special-epi` describes the images of these epimorphisms under left adjoints.
* {prf:ref}`def-balanced-category` describes balanced categories, and {prf:ref}`prop-balanced-categories` characterises them.
* {prf:ref}`ex-special-epimorphisms` describes these classes in categories of sets, rings, topological spaces, and small categories.

Regular epimorphisms are defined in {prf:ref}`def-regular-category`. Every notion for epimorphisms has a dual for monomorphisms. Each result below also has a dual,
and some of these duals are stated explicitly.

:::{prf:definition} Strong and extremal epimorphisms
:label: def-strong-epimorphism

Let $f\colon A\to B$ be an epimorphism of a category $\mathcal C$.

1. The epimorphism $f$ is *strong* if, for every monomorphism $z\colon X\to Y$ and all morphisms $u\colon A\to X$ and
   $v\colon B\to Y$ with $zu=vf$, there is a morphism $w\colon B\to X$ with $wf=u$ and $zw=v$:

   $$
   \begin{array}{ccc}
   A & \xrightarrow{\;u\;} & X\\
   {\scriptstyle f}\downarrow & \nearrow{\scriptstyle w} & \downarrow{\scriptstyle z}\\
   B & \xrightarrow{\;v\;} & Y
   \end{array}
   $$

   The morphism $w$ is unique, because $f$ is an epimorphism.
1. The epimorphism $f$ is *extremal* if, whenever $f=mp$ with $m$ a monomorphism, $m$ is an isomorphism.

A monomorphism of $\mathcal C$ is *strong*, *extremal*, or *regular* if it is a strong, extremal, or regular epimorphism of
$\mathcal C^{\mathrm{op}}$. Thus a regular monomorphism is a morphism that is the equaliser of some pair of parallel morphisms.
:::

:::{prf:definition} Effective epimorphisms and effective epimorphic families
:label: def-effective-epimorphism

Let $(f_i\colon A_i\to B)_{i\in I}$ be a family of morphisms of a category $\mathcal C$ with the same codomain. A family of morphisms
$(e_i\colon A_i\to Z)_{i\in I}$ is *compatible with* $(f_i)_i$ if

$$
e_ig=e_jh\quad\text{for all }i,j\in I\text{ and all }g\colon T\to A_i\text{ and }h\colon T\to A_j\text{ with }f_ig=f_jh .
$$

The family $(f_i)_i$ is *effective epimorphic* if, for every object $Z$ and every family $(e_i\colon A_i\to Z)_i$ compatible with
$(f_i)_i$, there is a unique morphism $e\colon B\to Z$ with $ef_i=e_i$ for all $i$. A morphism $f\colon A\to B$ is an
*effective epimorphism* if the family with the single member $f$ is effective epimorphic.
:::

An effective epimorphism is an epimorphism, as the proof of the next proposition shows.
Effective epimorphisms and effective epimorphic families are also called *strict*, and the word effective is then used only if the fibre
products $A_i\times_BA_j$ exist.

:::{prf:proposition} Comparison of classes of epimorphisms
:label: prop-epimorphism-hierarchy

In every category the following statements hold.

1. Every split epimorphism is a regular epimorphism.
1. Every regular epimorphism is an effective epimorphism.
1. Every effective epimorphism is a strong epimorphism.
1. Every strong epimorphism is an extremal epimorphism.
1. A morphism that is both a monomorphism and an extremal epimorphism is an isomorphism.
:::

:::{prf:proof}
Let $r\colon A\to B$ and $s\colon B\to A$ satisfy $rs=1_B$. Then $r\circ sr=r\circ1_A$. If $h\colon A\to Z$ satisfies $h\circ sr=h$, then $h$ factors through $r$
as $h=(hs)r$, in a unique way because $r$ is an epimorphism. So $r$ is the coequaliser of $sr$ and $1_A$.

Let $f\colon A\to B$ be the coequaliser of $a,b\colon R\to A$, and let $e\colon A\to Z$ be compatible with $f$. Since $fa=fb$, also $ea=eb$. So $e$ factors
uniquely through $f$, and $f$ is an effective epimorphism.

Let $f\colon A\to B$ be an effective epimorphism. If $hf=kf$, then $hf$ is compatible with $f$, and the uniqueness in the definition gives $h=k$. So $f$ is an epimorphism. Let $zu=vf$ with $z$ a monomorphism. If $fg=fh$, then $zug=vfg=vfh=zuh$, and hence
$ug=uh$. So $u$ is compatible with $f$, and there is $w$ with $wf=u$. Then $zwf=zu=vf$, and hence $zw=v$ because $f$ is an epimorphism. So
$f$ is strong.

Let $f\colon A\to B$ be a strong epimorphism and $f=mp$ with $m$ a monomorphism. The square with $mp=1_Bf$ gives $w$ with $mw=1_B$. Then $mwm=m$, so $wm=1$ because
$m$ is a monomorphism, and $m$ is an isomorphism.

If $f\colon A\to B$ is a monomorphism and an extremal epimorphism, then the factorisation $f=f1_A$ shows that $f$ is an isomorphism.
:::

:::{prf:theorem} Regular epimorphisms and kernel pairs
:label: thm-regular-effective

Let $f\colon A\to B$ be a morphism with a kernel pair $p,q\colon A\times_BA\to A$. The following conditions are equivalent.

1. The morphism $f$ is a regular epimorphism.
1. The morphism $f$ is an effective epimorphism.
1. The morphism $f$ is the coequaliser of its kernel pair $(p,q)$.
:::

:::{prf:proof}
The first condition implies the second by {prf:ref}`prop-epimorphism-hierarchy`, and the third implies the first by definition. Let $f$ be an
effective epimorphism, and let $e\colon A\to Z$ satisfy $ep=eq$. If $g,h\colon T\to A$ satisfy $fg=fh$, then there is $t\colon T\to A\times_BA$ with $g=pt$ and $h=qt$. So
$eg=ept=eqt=eh$. Therefore $e$ is compatible with $f$, and it factors uniquely through $f$. Since $fp=fq$, this shows that $f$ is the coequaliser of $p$ and $q$.
:::

:::{prf:proposition} Composites of strong and extremal epimorphisms
:label: prop-strong-epi-calculus

Let $f\colon A\to B$ and $g\colon B\to C$ be morphisms of a category.

1. If $f$ and $g$ are strong epimorphisms, then $gf$ is a strong epimorphism.
1. If $gf$ is a strong epimorphism, then $g$ is a strong epimorphism.
1. If $gf$ is an extremal epimorphism, then $g$ is an extremal epimorphism.
:::

:::{prf:proof}
Composites of epimorphisms are epimorphisms, and $g$ is an epimorphism if $gf$ is one ({prf:ref}`prop-special-morphisms`).

Let $f$ and $g$ be strong and let $zu=vgf$ with $z$ a monomorphism. As $f$ is strong, there is $w$ with $wf=u$ and $zw=vg$. As $g$ is strong, there is
$t$ with $tg=w$ and $zt=v$. Then $tgf=u$, so $gf$ is strong.

Let $gf$ be strong and let $zu=vg$ with $z$ a monomorphism. Then $z(uf)=v(gf)$, so there is $t$ with $tgf=uf$ and $zt=v$. Now $ztg=vg=zu$, and hence $tg=u$.
So $g$ is strong.

Let $gf$ be extremal and $g=mp$ with $m$ a monomorphism. Then $gf=m(pf)$, so $m$ is an isomorphism.
:::

:::{prf:proposition} Strong and extremal epimorphisms in the presence of limits
:label: prop-strong-extremal

Let $\mathcal C$ be a category.

1. Suppose that $\mathcal C$ has equalisers. If $f\colon A\to B$ is a morphism such that $m$ is an isomorphism whenever $f=mp$ with $m$ a monomorphism, then $f$ is
   an epimorphism, and hence an extremal epimorphism.
1. Suppose that $\mathcal C$ has pullbacks. Then an epimorphism of $\mathcal C$ is strong if and only if it is extremal.
:::

:::{prf:proof}
Let $f$ be as in the first part and let $uf=vf$. The equaliser $k\colon K\to B$ of $u$ and $v$ is a monomorphism, and $f$ factors through it. So $k$ is an
isomorphism, and $uk=vk$ gives $u=v$.

For the second part, strong epimorphisms are extremal by {prf:ref}`prop-epimorphism-hierarchy`. Let $f\colon A\to B$ be an extremal epimorphism and let
$zu=vf$ with $z\colon X\to Y$ a monomorphism. Let $P=B\times_YX$ be the pullback of $v$ and $z$, with projections $q\colon P\to B$ and $p\colon P\to X$. By
{prf:ref}`prop-pullback-stability`, $q$ is a monomorphism. There is $r\colon A\to P$ with $qr=f$ and $pr=u$. Since $f$ is extremal, $q$ is an isomorphism.
Put $w=pq^{-1}$. Then $wf=pq^{-1}qr=u$ and $zw=zpq^{-1}=vqq^{-1}=v$.
:::

:::{prf:proposition} Pushouts of strong and regular epimorphisms
:label: prop-special-epi-stability

Consider a pushout square with morphisms $g\colon A\to B$, $f\colon A\to C$, $k\colon B\to D$, and $h\colon C\to D$, where $kg=hf$. If $g$ is a strong
epimorphism, then so is $h$, and if $g$ is a regular epimorphism, then so is $h$. Dually, in a pullback square the pullback of a strong or regular monomorphism
is again a strong or regular monomorphism.
:::

:::{prf:proof}
In both cases $h$ is an epimorphism by {prf:ref}`prop-pullback-stability`. Let $g$ be strong, and let $zx=yh$ with $z$ a monomorphism. Then
$z(xf)=yhf=(yk)g$, so there is $u$ with $ug=xf$ and $zu=yk$. By the pushout property there is $w$ with $wk=u$ and $wh=x$. Then $zwh=zx=yh$, and hence $zw=y$. So $h$ is
strong.

Let $g$ be the coequaliser of $a,b\colon R\to A$. Then $hfa=kga=kgb=hfb$. If $x\colon C\to Z$ satisfies $xfa=xfb$, then there is $u\colon B\to Z$ with
$ug=xf$, and by the pushout property there is $w$ with $wh=x$ and $wk=u$. Since $h$ is an epimorphism, $w$ is the only morphism with $wh=x$. So $h$ is the coequaliser of $fa$ and
$fb$.
:::

:::{prf:proposition} Adjoint functors and special epimorphisms
:label: prop-adjoints-special-epi

A left adjoint functor preserves epimorphisms, strong epimorphisms, and regular epimorphisms. A right adjoint functor preserves monomorphisms, strong
monomorphisms, and regular monomorphisms.
:::

:::{prf:proof}
The statements on right adjoints are dual to those on left adjoints. Let $F\colon\mathcal C\to\mathcal D$ be
left adjoint to $G$. For a morphism $x\colon Fc\to d$ let $x^\flat\colon c\to Gd$ be the corresponding morphism. By naturality,
$(x\circ Fa)^\flat=x^\flat a$ and $(bx)^\flat=Gb\circ x^\flat$.

Let $f\colon A\to B$ be an epimorphism of $\mathcal C$, and let $x\circ Ff=y\circ Ff$. Then $x^\flat f=y^\flat f$, so $x^\flat=y^\flat$ and $x=y$. Thus $Ff$ is an epimorphism. Dually, $G$ preserves
monomorphisms.

Let $f$ be strong and let $zu=v\circ Ff$ with $z$ a monomorphism of $\mathcal D$. Then $Gz\circ u^\flat=v^\flat f$, and $Gz$ is a monomorphism. So there is $w\colon B\to GX$, where $X$ is the
domain of $z$, with $wf=u^\flat$ and $Gz\circ w=v^\flat$. Let $t\colon FB\to X$ be the morphism with $t^\flat=w$. Then $(t\circ Ff)^\flat=u^\flat$ and $(zt)^\flat=v^\flat$, so $t\circ Ff=u$ and $zt=v$.
Hence $Ff$ is strong.

A left adjoint preserves colimits ({prf:ref}`thm-adjoints-preserve-limits`), so it sends a coequaliser of a pair of morphisms to a coequaliser of their images.
:::

:::{prf:definition} Balanced category
:label: def-balanced-category

A category is *balanced* if every morphism that is both a monomorphism and an epimorphism is an isomorphism.
:::

:::{prf:proposition} Characterisation of balanced categories
:label: prop-balanced-categories

Let $\mathcal C$ be a category.

1. The category $\mathcal C$ is balanced if and only if every epimorphism of $\mathcal C$ is extremal, and if and only if every monomorphism of $\mathcal C$ is extremal.
1. If $\mathcal C$ has pullbacks, then $\mathcal C$ is balanced if and only if every epimorphism of $\mathcal C$ is strong.
1. If every epimorphism of $\mathcal C$ is regular, or if every monomorphism of $\mathcal C$ is regular, then $\mathcal C$ is balanced.
:::

:::{prf:proof}
Let $\mathcal C$ be balanced, and let $f=mp$ be an epimorphism with $m$ a monomorphism. By {prf:ref}`prop-special-morphisms`, $m$ is an epimorphism, and hence an
isomorphism. So $f$ is extremal. Conversely, if every epimorphism is extremal, then a morphism that is a monomorphism and an epimorphism is an isomorphism by
{prf:ref}`prop-epimorphism-hierarchy`. The definition of a balanced category is self-dual, so the same holds for monomorphisms.

The second part follows from the first and {prf:ref}`prop-strong-extremal`. For the third part, regular epimorphisms are extremal by
{prf:ref}`prop-epimorphism-hierarchy`, and regular monomorphisms are extremal by duality.
:::

:::{prf:example} Special epimorphisms in some categories
:label: ex-special-epimorphisms

1. In the category of sets every epimorphism $f\colon A\to B$ is surjective and is the quotient map for the relation $f(a)=f(a')$. So it is a regular
   epimorphism. Every monomorphism $f\colon A\to B$ is regular as well: it is the equaliser of the characteristic function of $f(A)$ and the constant function with value $1$ from
   $B$ to $\{0,1\}$. In particular, the category of sets is balanced.
1. An abelian category is balanced ({prf:ref}`thm-abelian-properties`). Every epimorphism in it is the cokernel of its kernel, and hence regular, and every monomorphism is regular.
1. In the category of commutative rings, let $f\colon A\to B$ be a homomorphism. If $f$ is surjective, then it is the coequaliser of its kernel pair, which is the ring of the pairs
   $(a,a')$ with $f(a)=f(a')$. In general $f$ factors through the inclusion of the subring $f(A)$. So $f$ is an extremal epimorphism if and only if it is surjective, and then it is a regular epimorphism. The inclusion
   $\mathbb Z\to\mathbb Q$ is a monomorphism and an epimorphism, and it is not extremal. So this category is not balanced.
1. In the category of topological spaces the epimorphisms are the surjective continuous maps. A surjective continuous map $f\colon A\to B$ factors through the set $B$ with the quotient topology, and the second map of
   this factorisation is a continuous bijection, hence a monomorphism. So $f$ is an extremal epimorphism if and only if $B$ has the quotient topology, and in this case $f$ is the coequaliser of its
   kernel pair. A continuous bijection that is not a homeomorphism is a monomorphism and an epimorphism but not an isomorphism.
1. In the category of small categories there are strong epimorphisms that are not regular. Let $\mathcal E$ have one object and the two morphisms $1$ and $e$, with $ee=e$. Let
   $\mathcal A$ be the disjoint union of two categories $x_0\to y_0$ and $x_1\to y_1$, each with one morphism that is not an identity, and let $Q\colon\mathcal A\to\mathcal E$ send $x_0\to y_0$ to $1$ and
   $x_1\to y_1$ to $e$. A monomorphism of small categories is injective on objects and on morphisms. If $Q$ factors through a monomorphism $M$ with codomain $\mathcal E$, then $M$
   is bijective on objects and morphisms, because $Q$ is surjective on them, and hence $M$ is an isomorphism. As this category has all limits, $Q$ is a strong epimorphism by {prf:ref}`prop-strong-extremal`. The coequaliser of the kernel pair of $Q$ identifies
   all the objects of $\mathcal A$, sends $x_0\to y_0$ to an identity, and imposes no relation on the image $n$ of $x_1\to y_1$. So it is the category with one object and the morphisms $1,n,n^2,\dots$, and not
   $\mathcal E$. By {prf:ref}`thm-regular-effective`, $Q$ is not regular.
:::

% history

Grothendieck defined strict epimorphisms, the effective epimorphisms of {prf:ref}`def-effective-epimorphism`, in his exposé on descent of 1959. He noted that a strict epimorphism with a kernel pair is the coequaliser of this pair, that every
coequaliser is a strict epimorphism, and that a strict epimorphism that is a monomorphism is an isomorphism (Définition 2.2 of {cite}`Grothendieck1960Descent`). The seminar SGA 4 gives the definition for families and calls a
strict family effective if the fibre products exist (Exposé I, 10.3 of {cite}`ArtinGrothendieckVerdier1972`). Kashiwara and Schapira call the same morphisms strict and prove a version of
{prf:ref}`thm-regular-effective` in categories with finite limits and colimits (Proposition 5.1.5 and Definition 5.1.6 of {cite}`KashiwaraSchapira2006`).

The definition of strong and extremal epimorphisms and the results on them follow Borceux (Section 4.3 of {cite}`Borceux1994Vol1`). The relation between regular epimorphisms and kernel pairs is in the first
volume of the same book (Proposition 2.5.7 of {cite}`Borceux1994Vol1`), and the second volume recalls it (Section 2.1, p. 89 of {cite}`Borceux1994Vol2`). Adámek, Herrlich, and Strecker treat regular and extremal
monomorphisms, which correspond to embeddings in many categories, and characterise balanced categories by extremal monomorphisms (Section 7 of {cite}`AdamekHerrlichStrecker2006`).

% formalisation-note

In Mathlib, strong epimorphisms are defined by Julia Himmel in `Mathlib/CategoryTheory/Limits/Shapes/StrongEpi.lean`, extremal epimorphisms by Joël Riou in
`Mathlib/CategoryTheory/ExtremalEpi.lean`, and regular epimorphisms by Kim Morrison and Bhavik Mehta in `Mathlib/CategoryTheory/Limits/Shapes/RegularMono.lean`. Effective epimorphisms are defined by Adam Topaz in
`Mathlib/CategoryTheory/EffectiveEpi/Basic.lean`, and balanced categories by Julia Himmel in `Mathlib/CategoryTheory/Balanced.lean`. The preservation of epimorphisms by left adjoints is in
`Mathlib/CategoryTheory/Functor/EpiMono.lean`. The links do not cover {prf:ref}`ex-special-epimorphisms`.
