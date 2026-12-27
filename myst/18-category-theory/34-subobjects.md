(sec-subobjects)=
# Subobjects

A subset of a set $X$ is determined by its inclusion in $X$. The objects of a category need not have elements, so a subobject of an object $X$ is described by a monomorphism to $X$; two monomorphisms
that differ by an isomorphism of their domains describe the same subobject.

The subobjects of $X$ are ordered by inclusion, that is, by factorisation. Operations on subsets become constructions with limits and images: the intersection is a pullback, the preimage under a
morphism is a pullback along it, and the direct image is an image in the sense of factorisations. The preimage and the direct image form a pair of adjoint maps of ordered classes.

This page contains the following statements.

* {prf:ref}`def-subobject` describes subobjects, quotient objects, and well-powered categories.
* {prf:ref}`prop-subobject-order` gives the basic properties of the order on subobjects.
* {prf:ref}`prop-subobject-pullback` describes preimages and intersections of subobjects.
* {prf:ref}`thm-subobject-images` shows that direct images are left adjoint to preimages, and {prf:ref}`thm-subobject-frobenius-reciprocity` gives two compatibility formulas for them in a regular category.
* {prf:ref}`prop-subobject-lattice` constructs unions and intersections of families of subobjects.
* {prf:ref}`prop-images-from-intersections` deduces the existence of images from that of intersections.
* {prf:ref}`prop-special-subobjects` describes the subobjects given by equalisers, kernels, and images.
* {prf:ref}`ex-subobjects` describes subobjects in some categories.

Images and strong epi–mono factorisations are treated in [](#sec-images).

:::{prf:definition} Subobjects and well-powered categories
:label: def-subobject

Let $X$ be an object of a category $\mathcal C$. For monomorphisms $m\colon M\to X$ and $n\colon N\to X$ write $m\le n$ if there is a morphism $t\colon M\to N$ with $nt=m$. This
morphism is unique, and it is a monomorphism. The monomorphisms $m$ and $n$ are *equivalent* if $m\le n$ and $n\le m$.

A *subobject* of $X$ is an equivalence class $[m]$ of monomorphisms with codomain $X$. The class $\mathrm{Sub}(X)$ of the subobjects of $X$ is partially ordered by $[m]\le[n]$ if
$m\le n$. A greatest lower bound of a family of subobjects is called its *intersection* and a least upper bound its *union*; they are denoted by $\wedge$ and $\vee$. A morphism $g\colon T\to X$ *factors through* the
subobject $[m]$ if $g=mh$ for some morphism $h$.

The category $\mathcal C$ is *well-powered* if $\mathrm{Sub}(X)$ is a set for every object $X$. A *quotient object* of $X$ is a subobject of $X$ in $\mathcal C^{\mathrm{op}}$, that is, an
equivalence class of epimorphisms with domain $X$, and $\mathcal C$ is *well-copowered* if $\mathcal C^{\mathrm{op}}$ is well-powered.
:::

Whether $g$ factors through $[m]$ depends only on the subobject $[m]$, because $g=mh$ and $m=nt$ give $g=n(th)$. By the last part of the next proposition, a subobject is determined by the class of the morphisms that factor through it.

:::{prf:proposition} Order on subobjects
:label: prop-subobject-order

Let $X$ be an object of a category.

1. Monomorphisms $m\colon M\to X$ and $n\colon N\to X$ are equivalent if and only if there is an isomorphism $t\colon M\to N$ with $nt=m$.
1. The subobject $[1_X]$ is the largest subobject of $X$, and $[m]=[1_X]$ if and only if $m$ is an isomorphism.
1. Let $s\colon S\to X$ be a monomorphism. The map $[n]\mapsto[sn]$ is an isomorphism of ordered classes from $\mathrm{Sub}(S)$ to the class of the subobjects $[m]$ of $X$ with $[m]\le[s]$.
1. For subobjects $[m]$ and $[n]$ of $X$, one has $[m]\le[n]$ if and only if every morphism that factors through $[m]$ factors through $[n]$.
:::

:::{prf:proof}
If $nt=m$ and $mt'=n$, then $ntt'=n$ and $mt't=m$, so $tt'=1$ and $t't=1$. This proves the first part, since the converse is clear. For the second part, $m=1_Xm$ gives $[m]\le[1_X]$, and by the
first part $[m]=[1_X]$ if and only if $m$ is an isomorphism.

For the third part, let $n\colon N\to S$ and $n'\colon N'\to S$ be monomorphisms. Since $s$ is a monomorphism, $sn't=sn$ if and only if $n't=n$. So $[sn]\le[sn']$ if and only if $[n]\le[n']$. If
$[m]\le[s]$, then $m=st$ for a monomorphism $t$, and $[m]$ is the image of $[t]$.

For the last part, let $m=nt$. If $g=mh$, then $g=n(th)$ factors through $[n]$. Conversely, $m$ factors through $[m]$, so the condition implies that $m$ factors through $[n]$, that is, $[m]\le[n]$.
:::

:::{prf:proposition} Preimages and intersections of subobjects
:label: prop-subobject-pullback

Let $\mathcal C$ be a category with pullbacks, and let $f\colon X\to Y$ be a morphism of $\mathcal C$.

1. For a monomorphism $n\colon N\to Y$, let $n'\colon X\times_YN\to X$ be its pullback along $f$. Then $f^*[n]=[n']$ is a well-defined subobject of $X$, called the *preimage* of $[n]$. A morphism
   $g\colon T\to X$ factors through $f^*[n]$ if and only if $fg$ factors through $[n]$.
1. The map $f^*\colon\mathrm{Sub}(Y)\to\mathrm{Sub}(X)$ preserves the order. Moreover $1_X^*=1$, and $(gf)^*=f^*g^*$ for every morphism $g\colon Y\to Z$. So if $\mathcal C$ is well-powered, then
   $\mathrm{Sub}$ is a functor from $\mathcal C^{\mathrm{op}}$ to the category of partially ordered sets.
1. Any two subobjects $a=[m]$ and $b$ of $X$ have an intersection. If $m^*b=[k]$, then $a\wedge b=[mk]$. A morphism to $X$ factors through $a\wedge b$ if and only if it factors through $a$ and through $b$.
1. The map $f^*$ preserves the intersection of two subobjects and the largest subobject.
1. Suppose that $f$ is a monomorphism, and put $f_*[m]=[fm]$ for $[m]\in\mathrm{Sub}(X)$. Then $f_*a\le b$ if and only if $a\le f^*b$, for $a\in\mathrm{Sub}(X)$ and
   $b\in\mathrm{Sub}(Y)$. Moreover $f^*f_*a=a$.
:::

:::{prf:proof}
The pullback $n'$ is a monomorphism by {prf:ref}`prop-pullback-stability`. By the universal property of the pullback, $g$ factors through $n'$ if and only if $fg$ factors through $n$. This condition depends only on
$[n]$, and it determines the subobject $[n']$. This proves the first part.

The other parts compare classes of morphisms that factor through subobjects, which is enough by {prf:ref}`prop-subobject-order`. If $b\le b'$ and $g$ factors through $f^*b$, then $fg$ factors through $b$, hence through $b'$, and so $g$ factors through $f^*b'$. A morphism $h$ factors
through $(gf)^*c$ if and only if $gfh$ factors through $c$, if and only if $fh$ factors through $g^*c$, if and only if $h$ factors through $f^*g^*c$. The equation $1_X^*=1$ is clear.

Let $m^*b=[k]$. A morphism factors through $[mk]$ if and only if it has the form $mh$ with $h$ factoring through $m^*b$, that is, with $mh$ factoring through $b$. So a morphism factors through $[mk]$ if and only if it factors through both
$a$ and $b$, and therefore $[mk]$ is the greatest lower bound of $a$ and $b$. A morphism $g$ factors through $f^*(a\wedge b)$ if and only if $fg$ factors through $a$ and $b$, if and only if $g$ factors through $f^*a\wedge f^*b$. Every morphism
factors through $f^*[1_Y]$.

Let $f$ be a monomorphism and $a=[m]$. Then $f_*a\le b$ if and only if $fm$ factors through $b$, if and only if $m$ factors through $f^*b$, if and only if $a\le f^*b$. A morphism $g$ factors through $f^*f_*a$ if and only if $fg=fmh$ for some
$h$, if and only if $g=mh$ for some $h$. So $f^*f_*a=a$.
:::

:::{prf:theorem} Direct images of subobjects
:label: thm-subobject-images

Let $\mathcal C$ be a category with pullbacks and images. For a morphism $f\colon X\to Y$ and a subobject $a=[m]$ of $X$, let $\exists_fa$ be the subobject of $Y$ given by the image of $fm$.

1. For $a\in\mathrm{Sub}(X)$ and $b\in\mathrm{Sub}(Y)$, one has $\exists_fa\le b$ if and only if $a\le f^*b$. In other words, $\exists_f$ is left adjoint to $f^*$.
1. If $g\colon Y\to Z$ is a morphism, then $\exists_{gf}=\exists_g\exists_f$. Moreover $\exists_{1_X}=1$.
1. The map $\exists_f$ preserves the order and every union that exists, and $f^*$ preserves every intersection that exists.
1. If $f$ is a monomorphism, then $\exists_f=f_*$.
:::

:::{prf:proof}
By definition of the image, $\exists_fa$ is the smallest subobject of $Y$ through which $fm$ factors. In particular, it does not depend on the choice of $m$ in $a$. So $\exists_fa\le b$ if and only if $fm$ factors through $b$. By
{prf:ref}`prop-subobject-pullback` this holds if and only if $m$ factors through $f^*b$, that is, $a\le f^*b$.

For the second part, $\exists_{gf}a\le c$ if and only if $a\le(gf)^*c=f^*g^*c$, if and only if $\exists_g\exists_fa\le c$. As this holds for all $c$, the two subobjects are equal. The equation $\exists_{1_X}=1$ follows in the same way from
$1_X^*=1$, and $\exists_f=f_*$ for a monomorphism $f$ follows from the last part of {prf:ref}`prop-subobject-pullback`.

For the third part, $a\le a'\le f^*\exists_fa'$ gives $\exists_fa\le\exists_fa'$. Let $a$ be the union of a family $(a_i)_i$. Then $\exists_fa\le b$ if and only if $a\le f^*b$, if and only if $a_i\le f^*b$ for all $i$, if and only if
$\exists_fa_i\le b$ for all $i$. So $\exists_fa$ is the union of the family $(\exists_fa_i)_i$. The statement on $f^*$ is proved in the same way.
:::

:::{prf:theorem} Base change and Frobenius reciprocity
:label: thm-subobject-frobenius-reciprocity

Let $\mathcal C$ be a regular category with pullbacks, and let $f\colon X\to Y$ be a morphism of $\mathcal C$.

1. Let $g\colon Y'\to Y$ be a morphism, and let $f'\colon X'\to Y'$ and $g'\colon X'\to X$ be the projections of the pullback $X'=Y'\times_YX$. Then $g^*\exists_fa=\exists_{f'}g'^*a$ for every subobject $a$ of $X$.
1. For all subobjects $a$ of $X$ and $b$ of $Y$, one has $\exists_f(a\wedge f^*b)=\exists_fa\wedge b$.
:::

:::{prf:proof}
The category $\mathcal C$ has images by {prf:ref}`thm-regular-factorisation`. Let $a=[m]$ with $m\colon M\to X$, and let $m'\colon M'\to X'$ be the pullback of $m$ along $g'$, so that $g'^*a=[m']$. By the pasting law
({prf:ref}`thm-pullback-pasting`), $f'm'\colon M'\to Y'$ is the pullback of $fm$ along $g$. By {prf:ref}`thm-regular-factorisation`, the image of $f'm'$ is the pullback along $g$ of the image of $fm$. This is the first part.

For the second part, let $b=[n]$ with $n\colon N\to Y$, and apply the first part to $g=n$. In this case $g'$ is a monomorphism with $[g']=f^*b$, and $fg'=nf'$. {prf:ref}`prop-subobject-pullback` gives $a\wedge f^*b=g'_*g'^*a$ and
$\exists_fa\wedge b=n_*n^*\exists_fa$. {prf:ref}`thm-subobject-images` then gives

$$
\exists_f(a\wedge f^*b)=\exists_f\exists_{g'}g'^*a=\exists_{fg'}g'^*a=\exists_{nf'}g'^*a=\exists_n\exists_{f'}g'^*a=n_*n^*\exists_fa=\exists_fa\wedge b.
$$
:::

:::{prf:proposition} Unions and intersections of families of subobjects
:label: prop-subobject-lattice

Let $X$ be an object of a category $\mathcal C$, and let $(m_i\colon M_i\to X)_{i\in I}$ be a family of monomorphisms indexed by a set $I$.

1. If the diagram formed by the morphisms $m_i$ has a limit, then the morphism $m$ from the limit to $X$ is a monomorphism, and $[m]$ is the intersection of the subobjects $[m_i]$. A morphism to $X$ factors through $[m]$ if and
   only if it factors through $[m_i]$ for all $i$. Here, if $I$ is empty, the limit is $X$ and $m=1_X$.
1. If the coproduct $\coprod_iM_i$ exists and the morphism $\coprod_iM_i\to X$ with components $m_i$ has an image, then this image is the union of the subobjects $[m_i]$.
1. If $\mathcal C$ is well-powered and complete, then $\mathrm{Sub}(X)$ is a complete lattice.
:::

:::{prf:proof}
Let $L$ be the limit, with projections $p_i\colon L\to M_i$ and $m=m_ip_i$ for all $i$. If $mu=mv$, then $m_ip_iu=m_ip_iv$, so $p_iu=p_iv$ for all $i$, and hence $u=v$. So $m$ is a monomorphism. A morphism $g\colon T\to X$ factors
through all the $m_i$ if and only if there are morphisms $h_i$ with $m_ih_i=g$ for all $i$. These form a cone with vertex $T$, so this holds if and only if $g$ factors through $m$. The first part follows.

Let $q\colon\coprod_iM_i\to X$ be the morphism in the second part. It factors through a subobject $b=[n]$ if and only if each $m_i$ does: if $m_i=nh_i$ for all $i$, then $q=nh$ for the morphism $h$ with components $h_i$. So the smallest
subobject through which $q$ factors is the least upper bound of the subobjects $[m_i]$.

In the third part, $\mathrm{Sub}(X)$ is a set, and by the first part each of its subsets has a greatest lower bound. A partially ordered set with this property is a complete lattice, since the least upper bound of a subset is the greatest lower bound of
the set of its upper bounds.
:::

:::{prf:proposition} Images from intersections
:label: prop-images-from-intersections

Let $\mathcal C$ be a complete and well-powered category. Then every morphism $f\colon A\to B$ of $\mathcal C$ has an image, which is the intersection of all the subobjects of $B$ through which $f$ factors. Moreover, $\mathcal C$ has strong epi–mono
factorisations.
:::

:::{prf:proof}
The subobjects of $B$ through which $f$ factors form a set. By {prf:ref}`prop-subobject-lattice`, this set has an intersection $[m]$, and $f$ factors through $[m]$. So $[m]$ is the smallest subobject through which $f$ factors, and it is the
image of $f$. As $\mathcal C$ has pullbacks and equalisers, the last statement follows from {prf:ref}`prop-images-strong`.
:::

:::{prf:proposition} Subobjects given by equalisers, kernels, and images
:label: prop-special-subobjects

Let $\mathcal C$ be a category.

1. Let $u,v\colon X\to Y$ have an equaliser $k$. A morphism $g\colon T\to X$ factors through the subobject $[k]$ if and only if $ug=vg$. If $\mathcal C$ has pullbacks and $f\colon W\to X$ is a morphism, then $f^*[k]$ is the subobject given by an
   equaliser of $uf$ and $vf$.
1. Let $\mathcal C$ have a zero object, and write $\ker f$ for the subobject given by a kernel of $f$. Let $f\colon X\to Y$ and $g\colon Y\to Z$ be morphisms. If $f$ and $gf$ have kernels, then $\ker f\le\ker(gf)$, with equality if
   $g$ is a monomorphism. If $f$ has an image and $g$ has a kernel, then $\mathrm{im}\,f\le\ker g$ if and only if $gf=0$.
:::

:::{prf:proof}
The first statement is the universal property of the equaliser. By {prf:ref}`prop-subobject-pullback`, a morphism $h$ to $W$ factors through $f^*[k]$ if and only if $fh$ factors through $[k]$, that is, if and only if $ufh=vfh$. So any
monomorphism in the class $f^*[k]$ is an equaliser of $uf$ and $vf$.

In the second part, a morphism $h$ to $X$ factors through $\ker f$ if and only if $fh=0$. This implies $gfh=0$, and it is equivalent to $gfh=0$ if $g$ is a monomorphism, because $g0=0$. Finally,
$\mathrm{im}\,f\le\ker g$ if and only if $f$ factors through $\ker g$, that is, if and only if $gf=0$.
:::

:::{prf:example} Subobjects in some categories
:label: ex-subobjects

1. Let $X$ be a set. Sending $[m]$ to the set of the values of $m$ is an isomorphism from $\mathrm{Sub}(X)$ to the set of the subsets of $X$, ordered by inclusion. For a map $f\colon X\to Y$, the map $f^*$ is the preimage of subsets and
   $\exists_f$ is the direct image. The second part of {prf:ref}`thm-subobject-frobenius-reciprocity` becomes the formula $f(A\cap f^{-1}(B))=f(A)\cap B$.
1. In the categories of groups, of rings, and of modules over a ring, the monomorphisms are the injective homomorphisms, and $\mathrm{Sub}(X)$ is the lattice of the subgroups, of the subrings, or of the submodules of $X$.
1. In the category of topological spaces, a subobject of $X$ is a subset of $X$ with a topology that is finer than the topology induced from $X$. The subobjects given by regular monomorphisms are the subsets with the induced
   topology.
1. A partially ordered class $P$ is a category with a morphism $x\to y$ if $x\le y$, and all its morphisms are monomorphisms. So $\mathrm{Sub}(x)$ is the class $\{y\in P:y\le x\}$. For the class of ordinals with the opposite order, each of these
   classes is a proper class. So this category is not well-powered, although it has at most one morphism between any two objects.
:::

% history

Grothendieck chose one monomorphism in each class of equivalent monomorphisms, called the chosen ones subobjects, and used them to define kernels and images (Sections 1.1 and 1.3 of {cite}`Grothendieck1957`). Mac Lane takes the classes themselves as the subobjects
(Section V.7 of {cite}`MacLane1998`), and expresses the equation $gf=0$ in an abelian category by the image of $f$ and the kernel of $g$ (Section VIII.3 of {cite}`MacLane1998`). The constructions of unions and
intersections of subobjects follow Borceux (Sections 4.1, 4.2, and 4.4 of {cite}`Borceux1994Vol1`).

The adjunction between direct images and preimages, and Frobenius reciprocity in regular categories, are in the book of Johnstone (Section A1.3 of {cite}`Johnstone2002Vol1`). The notation $\exists_f$ comes from logic, where direct images interpret existential
quantifiers, and the first part of {prf:ref}`thm-subobject-frobenius-reciprocity` is a form of the Beck–Chevalley condition (Lemma A1.4.11 of {cite}`Johnstone2002Vol1`). Adámek, Herrlich, and Strecker describe the
regular monomorphisms of several categories (Examples 7.58 of {cite}`AdamekHerrlichStrecker2006`).

% formalisation-note

In Mathlib, subobjects are defined by Bhavik Mehta and Kim Morrison in `Mathlib/CategoryTheory/Subobject/Basic.lean`. The same authors construct intersections and unions in `Mathlib/CategoryTheory/Subobject/Lattice.lean`, and
the subobjects given by equalisers, kernels, and images in `Mathlib/CategoryTheory/Subobject/Limits.lean`. Well-powered categories are defined by Kim Morrison in `Mathlib/CategoryTheory/Subobject/WellPowered.lean`, and Frobenius
reciprocity is due to Fernando Chu, in `Mathlib/CategoryTheory/RegularCategory/Basic.lean`. The links do not cover the first part of {prf:ref}`thm-subobject-frobenius-reciprocity` or {prf:ref}`prop-images-from-intersections`.
