(sec-conservative-separating)=
# Conservative functors and separating families

A conservative functor is a functor that recognises isomorphisms: a morphism is an isomorphism whenever its image is one. Many categories are studied through functors to simpler categories, such as the functor that sends a group to its
underlying set. Such a functor forgets part of the structure. If it is faithful, it still distinguishes parallel morphisms, and if it is conservative, it still recognises isomorphisms.

The functors $\mathcal C(G,-)$ represented by objects $G$ of a category are an important case. A family of objects is separating if these functors together distinguish parallel morphisms, and it is detecting if they
together recognise isomorphisms. One point separates and detects sets, and one point separates topological spaces without detecting them. In a category with pullbacks, a small detecting family bounds the number of
subobjects of each object. A small coseparating family is a hypothesis of several existence theorems.

This page contains the following statements.

* {prf:ref}`def-conservative-functor` describes conservative functors and families of functors.
* {prf:ref}`prop-conservative-basic` relates conservative functors to faithful and full functors, and {prf:ref}`thm-conservative-reflects` shows what they reflect.
* {prf:ref}`def-separating-family` describes separating and detecting families of objects.
* {prf:ref}`prop-detecting-separating` compares the two notions, and {prf:ref}`prop-separating-coproduct` describes them by coproducts.
* {prf:ref}`thm-detecting-well-powered` shows that a category with a detecting set is well-powered.
* {prf:ref}`thm-coseparating-initial` is the special initial-object theorem.
* {prf:ref}`prop-separating-adjoint` describes the image of a separating family under a left adjoint and that of a coseparating family under a right adjoint.
* {prf:ref}`ex-separating-families` gives separating and detecting families in some categories.

:::{prf:definition} Conservative functor
:label: def-conservative-functor

A functor $F\colon\mathcal C\to\mathcal D$ *reflects isomorphisms*, or is *conservative*, if every morphism $u$ of $\mathcal C$ for which $Fu$ is an isomorphism is an isomorphism.

Let $(F_i\colon\mathcal C\to\mathcal D_i)_{i\in I}$ be a family of functors. It is *jointly conservative* if every morphism $u$ of $\mathcal C$ such that $F_iu$ is an isomorphism for all $i$ is an isomorphism. It is
*jointly faithful* if any two parallel morphisms $u$ and $v$ of $\mathcal C$ with $F_iu=F_iv$ for all $i$ are equal.
:::

:::{prf:proposition} Basic properties of conservative functors
:label: prop-conservative-basic

Let $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal E$ be functors, and let $(F_i\colon\mathcal C\to\mathcal D_i)_{i\in I}$ be a family of functors.

1. If $F$ is fully faithful, then $F$ is conservative.
1. If $F$ and $G$ are conservative, then so is $GF$. If $GF$ is conservative, then so is $F$.
1. If $(F_i)_i$ is jointly faithful and $u$ is a morphism of $\mathcal C$ such that $F_iu$ is a monomorphism for all $i$, then $u$ is a monomorphism. The same holds for epimorphisms.
1. If $(F_i)_i$ is jointly faithful and $\mathcal C$ is balanced, then $(F_i)_i$ is jointly conservative. In particular, a faithful functor on a balanced category is conservative.
:::

:::{prf:proof}
Let $F$ be fully faithful, let $u\colon X\to Y$, and let $w$ be the inverse of $Fu$. Then $w=Fv$ for a morphism $v\colon Y\to X$, and $F(vu)=1=F1$ and $F(uv)=1=F1$. As $F$ is faithful, $v$ is the inverse of $u$.

If $GFu$ is an isomorphism and $G$ and $F$ are conservative, then $Fu$ and $u$ are isomorphisms. If $GF$ is conservative and $Fu$ is an isomorphism, then $GFu$ is an isomorphism by {prf:ref}`prop-functors-preserve-isomorphisms`, and hence so
is $u$.

Let $(F_i)_i$ be jointly faithful, let $F_iu$ be a monomorphism for all $i$, and let $ua=ub$. Then $F_iu\,F_ia=F_iu\,F_ib$, so $F_ia=F_ib$ for all $i$, and hence $a=b$. The argument for epimorphisms is dual.

If moreover $F_iu$ is an isomorphism for all $i$, then it is a monomorphism and an epimorphism for all $i$ by {prf:ref}`prop-special-morphisms`. So $u$ is a monomorphism and an epimorphism, and an isomorphism if $\mathcal C$ is balanced.
:::

:::{prf:theorem} Conservative functors and limits
:label: thm-conservative-reflects

Let $(F_i\colon\mathcal C\to\mathcal D_i)_{i\in I}$ be a jointly conservative family of functors.

1. Let $D$ be a diagram in $\mathcal C$ that has a limit, and suppose that every $F_i$ preserves this limit. A cone over $D$ is a limit cone if and only if its image under $F_i$ is a limit cone for all $i$. The dual statement holds for
   colimits.
1. If $\mathcal C$ has equalisers and every $F_i$ preserves them, then $(F_i)_i$ is jointly faithful. The same holds for coequalisers.
1. If $\mathcal C$ has pullbacks and every $F_i$ preserves them, then a morphism $u$ of $\mathcal C$ is a monomorphism if and only if $F_iu$ is a monomorphism for all $i$. Dually, if $\mathcal C$ has pushouts and every $F_i$ preserves them,
   then $u$ is an epimorphism if and only if $F_iu$ is an epimorphism for all $i$.
:::

:::{prf:proof}
Let $L$ be the limit of $D$. A cone over $D$ with vertex $X$ corresponds to a morphism $u\colon X\to L$, and it is a limit cone if and only if $u$ is an isomorphism. Since $F_iL$ is the limit of $F_iD$, the image of the cone under $F_i$ is a limit
cone if and only if $F_iu$ is an isomorphism. As the family is jointly conservative, $u$ is an isomorphism if and only if $F_iu$ is an isomorphism for all $i$. The first part follows, and the statement on colimits is dual.

For the second part, let $u$ and $v$ be parallel morphisms with $F_iu=F_iv$ for all $i$, and let $k$ be their equaliser. Then $F_ik$ is the equaliser of $F_iu$ and $F_iv$, so it is an isomorphism. Hence $k$ is an isomorphism, and
$uk=vk$ gives $u=v$.

For the third part, let $(p,q)$ be the kernel pair of $u$. By {prf:ref}`prop-mono-kernel-pair`, $u$ is a monomorphism if and only if $p$ is an isomorphism. Since $(F_ip,F_iq)$ is a kernel pair of $F_iu$, also $F_iu$ is a monomorphism if and only
if $F_ip$ is an isomorphism. The claim follows because the family is jointly conservative.
:::

:::{prf:definition} Separating and detecting families
:label: def-separating-family

Let $\mathcal G$ be a class of objects of a category $\mathcal C$.

1. The class $\mathcal G$ is *separating* if, for any two different morphisms $u,v\colon X\to Y$ of $\mathcal C$, there are $G\in\mathcal G$ and $g\colon G\to X$ with $ug\neq vg$.
1. The class $\mathcal G$ is *detecting* if a morphism $u\colon X\to Y$ of $\mathcal C$ is an isomorphism whenever, for all $G\in\mathcal G$ and $h\colon G\to Y$, there is a unique $g\colon G\to X$ with $ug=h$.

The class $\mathcal G$ is *coseparating* or *codetecting* if it is separating or detecting in $\mathcal C^{\mathrm{op}}$. An object $G$ is a *separator*, *detector*, *coseparator*, or *codetector* if the class
$\{G\}$ has the corresponding property.
:::

If $\mathcal C$ is locally small, then $\mathcal G$ is separating if and only if the functors $\mathcal C(G,-)$ for $G\in\mathcal G$ are jointly faithful, and it is detecting if and only if they are jointly conservative.

The word generator is used with several meanings. A family of generators can be a separating family or a detecting family, and in the first case a detecting family is called a family of strong generators. In an abelian category all these notions
agree with the generators of {prf:ref}`def-grothendieck-axioms`, by the next proposition.

:::{prf:proposition} Comparison of separating and detecting families
:label: prop-detecting-separating

Let $\mathcal G$ be a class of objects of a category $\mathcal C$.

1. If $\mathcal C$ has equalisers and $\mathcal G$ is detecting, then $\mathcal G$ is separating.
1. If $\mathcal C$ is balanced and $\mathcal G$ is separating, then $\mathcal G$ is detecting.
1. Suppose that $\mathcal C$ has pullbacks. Then $\mathcal G$ is detecting if and only if, for every monomorphism $m\colon M\to X$ that is not an isomorphism, there are $G\in\mathcal G$ and a morphism $g\colon G\to X$ that does not factor
   through $m$.
:::

:::{prf:proof}
Let $\mathcal G$ be detecting, and let $u,v\colon X\to Y$ satisfy $ug=vg$ for all $G\in\mathcal G$ and $g\colon G\to X$. Then every such $g$ factors uniquely through the equaliser $k$ of $u$ and $v$. So $k$ is an isomorphism, and $u=v$.

Let $\mathcal C$ be balanced and $\mathcal G$ separating, and let $u\colon X\to Y$ be a morphism such that every $h\colon G\to Y$ with $G\in\mathcal G$ has the form $ug$ for a unique $g$. If $ua=ub$ with $a,b\colon T\to X$, then every $g\colon G\to T$ satisfies
$uag=ubg$, and hence $ag=bg$ by uniqueness. So $a=b$, and $u$ is a monomorphism. If $au=bu$ with $a,b\colon Y\to T$, then $ah=bh$ for every $h\colon G\to Y$, since $h=ug$. So $a=b$, and $u$ is an epimorphism. Hence $u$ is an isomorphism.

For the third part, let $m$ be a monomorphism. A morphism that factors through $m$ does so in a unique way. So if $\mathcal G$ is detecting and every $g\colon G\to X$ with $G\in\mathcal G$ factors through $m$, then $m$ is an isomorphism. Conversely,
suppose that the condition on monomorphisms holds, and let $u\colon X\to Y$ be as in the definition of a detecting class. Let $(p,q)$ be the kernel pair of $u$, with $p,q\colon P\to X$, and let $d\colon X\to P$ be the diagonal, with $pd=qd=1_X$. It
is a monomorphism. Every $g\colon G\to P$ with $G\in\mathcal G$ satisfies $upg=uqg$, and hence $pg=qg$, so that $g=dpg$ factors through $d$. So $d$ is an isomorphism. Then $pd=qd$ gives $p=q$, and $u$ is a monomorphism by {prf:ref}`prop-mono-kernel-pair`. Every morphism $G\to Y$ with
$G\in\mathcal G$ factors through $u$, so $u$ is an isomorphism.
:::

:::{prf:proposition} Separating families and coproducts
:label: prop-separating-coproduct

Let $\mathcal C$ be a locally small category with coproducts, and let $\mathcal G$ be a set of objects of $\mathcal C$. For an object $X$ let

$$
\gamma_X\colon\coprod_{G\in\mathcal G}\ \coprod_{g\in\mathcal C(G,X)}G\to X
$$

be the morphism whose component at $(G,g)$ is $g$.

1. The set $\mathcal G$ is separating if and only if $\gamma_X$ is an epimorphism for every object $X$.
1. If $\gamma_X$ is an extremal epimorphism for every object $X$, then $\mathcal G$ is detecting. The converse holds if $\mathcal C$ has equalisers.
:::

:::{prf:proof}
For $u,v\colon X\to Y$, the equation $u\gamma_X=v\gamma_X$ means that $ug=vg$ for all $G\in\mathcal G$ and $g\colon G\to X$. The first part follows.

Let $\gamma_X$ be an extremal epimorphism for every $X$, and let $u\colon X\to Y$ be a morphism such that every $h\colon G\to Y$ with $G\in\mathcal G$ has the form $h=ug_h$ for a unique $g_h$. By the first part, $\mathcal G$ is separating. If
$ua=ub$ with $a,b\colon T\to X$, then $uag=ubg$ and hence $ag=bg$ for every $g\colon G\to T$ with $G\in\mathcal G$, so $a=b$. Therefore $u$ is a monomorphism. The morphisms $g_h$ are the components of a morphism $p$ with $\gamma_Y=up$. Since $\gamma_Y$ is
extremal, $u$ is an isomorphism.

Conversely, let $\mathcal C$ have equalisers and let $\mathcal G$ be detecting. Let $\gamma_X=mp$ with $m$ a monomorphism. Every $g\colon G\to X$ with $G\in\mathcal G$ is a component of $\gamma_X$, so it factors through $m$, in a unique way. So $m$ is an isomorphism.
By {prf:ref}`prop-strong-extremal`, $\gamma_X$ is an extremal epimorphism.
:::

In a category that also has pullbacks, extremal epimorphisms are strong by {prf:ref}`prop-strong-extremal`.

:::{prf:theorem} Detecting sets and well-powered categories
:label: thm-detecting-well-powered

Let $\mathcal C$ be a locally small category with pullbacks. If $\mathcal C$ has a detecting set of objects $\mathcal G$, then $\mathcal C$ is well-powered. More precisely, a subobject of an object $X$ is determined by the set of the morphisms
$g\colon G\to X$ with $G\in\mathcal G$ that factor through it.
:::

:::{prf:proof}
Let $a=[m]$ and $b$ be subobjects of $X$, with $m\colon M\to X$, such that the same morphisms from objects of $\mathcal G$ factor through $a$ and $b$. By {prf:ref}`prop-subobject-pullback`, $a\wedge b=[mk]$ where $k$ is a monomorphism with
$[k]=m^*b$. Let $g\colon G\to M$ with $G\in\mathcal G$. Then $mg$ factors through $a$, and hence through $b$, so $g$ factors through $m^*b$. As $k$ is a monomorphism, $g$ factors uniquely through $k$. So $k$ is an isomorphism, and
$a=a\wedge b\le b$. By symmetry $b\le a$, and hence $a=b$.

So $\mathrm{Sub}(X)$ embeds in the class of the subsets of $\coprod_{G\in\mathcal G}\mathcal C(G,X)$. This is a set, because $\mathcal G$ is a set and $\mathcal C$ is locally small.
:::

:::{prf:theorem} Special initial-object theorem
:label: thm-coseparating-initial

Let $\mathcal C$ be a complete, locally small, and well-powered category with a coseparating set of objects. Then $\mathcal C$ has an initial object.
:::

:::{prf:proof}
Let $\mathcal Q$ be a coseparating set, and let $P=\prod_{Q\in\mathcal Q}Q$. By {prf:ref}`prop-subobject-lattice`, the set of all subobjects of $P$ has an intersection $[i]$, with $i\colon I\to P$. It is the smallest subobject of $P$.

Let $X$ be an object. Put $R=\prod_{Q\in\mathcal Q}\prod_{h\in\mathcal C(X,Q)}Q$, and let $j\colon X\to R$ be the morphism whose component at $(Q,h)$ is $h$. If $ju=jv$, then $hu=hv$ for all $h\colon X\to Q$ with $Q\in\mathcal Q$, and hence $u=v$. So $j$ is a
monomorphism. Let $c\colon P\to R$ be the morphism whose component at $(Q,h)$ is the projection of $P$ to $Q$. The pullback $s\colon S\to P$ of $j$ along $c$ is a monomorphism by {prf:ref}`prop-pullback-stability`. So $[i]\le[s]$, and there
are morphisms $I\to S\to X$.

Let $u,v\colon I\to X$, and let $k\colon E\to I$ be their equaliser. Then $ik$ is a monomorphism to $P$, so $[i]\le[ik]$, and there is $t\colon I\to E$ with $ikt=i$. Hence $kt=1$, and $u=ukt=vkt=v$. Therefore $I$ is an initial object.
:::

:::{prf:proposition} Separating families and adjoint functors
:label: prop-separating-adjoint

Let $F\colon\mathcal C\to\mathcal D$ be left adjoint to $G\colon\mathcal D\to\mathcal C$.

1. If $\mathcal S$ is a separating class of objects of $\mathcal C$ and $G$ is faithful, then the class $F\mathcal S$ of the objects $FS$ with $S\in\mathcal S$ is separating.
1. If $\mathcal T$ is a coseparating class of objects of $\mathcal D$ and $F$ is faithful, then the class $G\mathcal T$ of the objects $GT$ with $T\in\mathcal T$ is coseparating.
:::

:::{prf:proof}
For $g\colon FS\to X$ let $g^\flat\colon S\to GX$ be the corresponding morphism. If $u\colon X\to Y$ is a morphism of $\mathcal D$, then $(ug)^\flat=Gu\circ g^\flat$, and every morphism $S\to GX$ has the form $g^\flat$ for a unique $g$.

Let $u\neq v\colon X\to Y$. If $G$ is faithful, then $Gu\neq Gv$. If $\mathcal S$ is separating, then there are $S\in\mathcal S$ and $g\colon FS\to X$ with $Gu\circ g^\flat\neq Gv\circ g^\flat$, that is, $ug\neq vg$. This proves the first part. The second part is the first one for the opposite categories, because $G^{\mathrm{op}}$ is left adjoint to $F^{\mathrm{op}}$.
:::

There is a similar statement for detecting classes. If $\mathcal S$ is detecting and $G$ is conservative, then $F\mathcal S$ is detecting. Indeed, let $u\colon X\to Y$ be a morphism of $\mathcal D$ such that every $h\colon FS\to Y$ with $S\in\mathcal S$ has the form
$ug$ for a unique $g$. By the adjunction, every morphism $S\to GY$ has the form $Gu\circ g'$ for a unique $g'$. So $Gu$ is an isomorphism, and hence so is $u$.

:::{prf:example} Separating and detecting families
:label: ex-separating-families

1. In the category of sets, a set with one element is a separator and a detector. A set with two elements is a coseparator, and also a codetector, since this category is balanced.
1. The forgetful functor from groups to sets is faithful and conservative, and its left adjoint sends a set to the free group on this set. So the group $\mathbb Z$ is a separator and a detector of the category of groups. In the same way, a ring $R$
   is a separator and a detector of the category of left $R$-modules.
1. In the category of topological spaces, a space with one point is a separator. It is not a detector, because a continuous bijection need not be a homeomorphism. Thus the forgetful functor to sets is faithful but not conservative. A space with two points and the
   indiscrete topology is a coseparator.
1. In the category of compact Hausdorff spaces, a space with one point is a separator and a detector, because a continuous bijection between compact Hausdorff spaces is a homeomorphism. The interval $[0,1]$ is a coseparator, by Urysohn's lemma.
1. Let $\mathcal A$ be a small category. By the Yoneda lemma, a morphism from $\mathcal A(-,A)$ to a presheaf $X$ is an element of $X(A)$. So the representable presheaves form a separating and detecting set of the category of presheaves of sets on
   $\mathcal A$.
1. In a partially ordered class any two parallel morphisms are equal, so the empty set is separating. It is not detecting, unless all morphisms are identities.
:::

% history

Grothendieck introduced families of generators in 1957. His definition is the condition on proper subobjects in {prf:ref}`prop-detecting-separating`, and he notes that the subobjects of an object form a set if there is such a family
(Section 1.9, p. 134 of {cite}`Grothendieck1957`). The seminar SGA 4 defines conservative families of functors and proves the statements of {prf:ref}`thm-conservative-reflects` (Exposé I, Section 6 of {cite}`ArtinGrothendieckVerdier1972`). It defines
generators as detecting families, and compares them with families that generate by epimorphisms, which are the separating families (Exposé I, Section 7 of {cite}`ArtinGrothendieckVerdier1972`).

The description by coproducts and the distinction between generators, which are the separating families, and strong generators follow Borceux (Section 4.5 of {cite}`Borceux1994Vol1`). Kashiwara and Schapira call detecting families systems of generators, and prove the equivalence of these notions in balanced categories with finite limits and small coproducts
(Proposition 5.2.4 of {cite}`KashiwaraSchapira2006`). {prf:ref}`thm-coseparating-initial` is in the book of Mac Lane, who deduces the special adjoint functor theorem from it and credits this form of the theorem to Kelly
(Section V.8 and Notes to Chapter V of {cite}`MacLane1998`). The name separator is used
by Adámek, Herrlich, and Strecker (Definition 7.10 of {cite}`AdamekHerrlichStrecker2006`).

% formalisation-note

In Mathlib, functors that reflect isomorphisms are defined by Bhavik Mehta in `Mathlib/CategoryTheory/Functor/ReflectsIso/Basic.lean`. Joint reflection by a family of functors is due to Joël Riou and Christian Merten, in
`Mathlib/CategoryTheory/Functor/ReflectsIso/Jointly.lean`. Separating and detecting families are defined by Julia Himmel in `Mathlib/CategoryTheory/Generator/Basic.lean`, and strong generators by Joël Riou in
`Mathlib/CategoryTheory/Generator/StrongGenerator.lean`. The links do not cover {prf:ref}`ex-separating-families`.
