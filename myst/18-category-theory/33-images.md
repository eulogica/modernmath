(sec-images)=
# Images and factorisations

The image of a map of sets $f\colon A\to B$ is the smallest subset of $B$ that contains all the values of $f$. In a category, monomorphisms to $B$ take the place of subsets, and the image of a
morphism is the smallest monomorphism to $B$ through which it factors.

This definition says nothing about the first factor $A\to\mathrm{im}\,f$. In the category of sets it is surjective. In many categories it is a strong epimorphism, and then images
are functorial and easy to compare. In a regular category it is even a regular epimorphism, so that the image of $f$ is also the quotient of $A$ by the
kernel pair of $f$.

This page contains the following statements.

* {prf:ref}`def-image` describes images of morphisms.
* {prf:ref}`prop-image-basic` gives the uniqueness of images and describes the first factor and the images of composites.
* {prf:ref}`def-strong-epi-mono-factorisation` describes strong epi–mono factorisations.
* {prf:ref}`thm-strong-epi-mono-factorisation` shows that these factorisations are images, that they are unique, and that they are functorial.
* {prf:ref}`prop-images-strong` shows that images are strong epi–mono factorisations in a category with pullbacks and equalisers.
* {prf:ref}`thm-regular-factorisation` constructs images in regular categories.
* {prf:ref}`cor-regular-strong-extremal` identifies the regular, strong, and extremal epimorphisms of a regular category.
* {prf:ref}`ex-images` describes images in some categories.

Strong, extremal, and regular epimorphisms are treated on [](#sec-special-epimorphisms).

:::{prf:definition} Image of a morphism
:label: def-image

Let $f\colon A\to B$ be a morphism of a category $\mathcal C$. A *mono factorisation* of $f$ is a pair $(m,e)$ of morphisms $e\colon A\to I$ and $m\colon I\to B$ with $f=me$ such that
$m$ is a monomorphism. An *image* of $f$ is a mono factorisation $(m,e)$ such that, for every mono factorisation $(m',e')$ of $f$, there is a morphism $t$ with $m't=m$. The
category $\mathcal C$ *has images* if every morphism of $\mathcal C$ has an image.
:::

The morphism $t$ is unique because $m'$ is a monomorphism, and it satisfies $te=e'$ because $m'te=me=f=m'e'$. The object $I$, or the monomorphism $m$, is also called the
image of $f$ and is denoted by $\mathrm{im}\,f$.

:::{prf:proposition} Properties of images
:label: prop-image-basic

Let $f\colon A\to B$ be a morphism of a category $\mathcal C$ with an image $(m,e)$, where $m\colon I\to B$.

1. If $(m',e')$ is another image of $f$, then there is a unique morphism $t$ with $m't=m$. It is an isomorphism, and $te=e'$.
1. If $e=je_0$ with $j$ a monomorphism, then $j$ is an isomorphism.
1. If $\mathcal C$ has equalisers, then $e$ is an extremal epimorphism.
1. Let $g\colon B\to C$ be a morphism such that $g$ and $gf$ have images $(n,d)$ and $(n_1,d_1)$. There is a unique morphism $s$ from the image of $gf$ to the image of
   $g$ with $ns=n_1$, and it is a monomorphism. If $f$ is a strong epimorphism, then $s$ is an isomorphism.
:::

:::{prf:proof}
In the first part, the definition of an image gives unique morphisms $t$ and $t'$ with $m't=m$ and $mt'=m'$. Then $mt't=m$ and $m'tt'=m'$, so $t't=1$ and $tt'=1$. The equation $te=e'$ was
proved after {prf:ref}`def-image`.

Let $e=je_0$ with $j$ a monomorphism. Then $(mj,e_0)$ is a mono factorisation of $f$, so there is $t$ with $mjt=m$, and hence $jt=1$. Then $jtj=j$ gives $tj=1$. So $j$ is an isomorphism. The third part follows from
the second and {prf:ref}`prop-strong-extremal`.

For the last part, $gf=n(df)$ is a mono factorisation of $gf$, so there is a unique $s$ with $ns=n_1$. It is a monomorphism because $n_1$ is one. Let $f$ be a strong epimorphism. As $n_1d_1=gf$, there is
$w\colon B\to\mathrm{im}(gf)$ with $wf=d_1$ and $n_1w=g$. So $(n_1,w)$ is a mono factorisation of $g$, and there is $s'$ with $n_1s'=n$. Then $nss'=n$ and $n_1s's=n_1$, so $s$ is an isomorphism.
:::

:::{prf:definition} Strong epi–mono factorisation
:label: def-strong-epi-mono-factorisation

A *strong epi–mono factorisation* of a morphism $f$ is a mono factorisation $(m,e)$ of $f$ in which $e$ is a strong epimorphism. A category *has strong epi–mono factorisations* if each of its
morphisms has one.
:::

:::{prf:theorem} Uniqueness and functoriality of strong epi–mono factorisations
:label: thm-strong-epi-mono-factorisation

Let $\mathcal C$ be a category.

1. Every strong epi–mono factorisation of a morphism is an image of this morphism. In particular, if a morphism has a strong epi–mono factorisation, then its image $(m,e)$ is a strong
   epi–mono factorisation, and it is unique up to a unique isomorphism.
1. Let $f\colon A\to B$ and $f'\colon A'\to B'$ have strong epi–mono factorisations $(m,e)$ and $(m',e')$ through $I$ and $I'$, and let $a\colon A\to A'$ and $b\colon B\to B'$ satisfy $f'a=bf$. There is a unique
   morphism $h\colon I\to I'$ with $he=e'a$ and $m'h=bm$:

   $$
   \begin{array}{ccccc}
   A & \xrightarrow{\;e\;} & I & \xrightarrow{\;m\;} & B\\
   {\scriptstyle a}\downarrow & & \downarrow{\scriptstyle h} & & \downarrow{\scriptstyle b}\\
   A' & \xrightarrow{\;e'\;} & I' & \xrightarrow{\;m'\;} & B'
   \end{array}
   $$

1. If $\mathcal C$ has strong epi–mono factorisations, then a choice of one factorisation for each morphism gives a functor from the category of morphisms and commutative squares of $\mathcal C$ to $\mathcal C$,
   which sends $f$ to $\mathrm{im}\,f$ and the square $(a,b)$ to $h$.
:::

:::{prf:proof}
For the second part, $m'(e'a)=(bm)e$, where $e$ is a strong epimorphism and $m'$ is a monomorphism. So there is a unique $h$ with $he=e'a$ and $m'h=bm$.

For the first part, let $(m,e)$ be a strong epi–mono factorisation of $f\colon A\to B$ and let $(m',e')$ be a mono factorisation of $f$. As $m'e'=me$, there is $t$ with $te=e'$ and $m't=m$. So
$(m,e)$ is an image of $f$. By {prf:ref}`prop-image-basic`, any image of $f$ has the form $(m't,t^{-1}e')$ for an isomorphism $t$ and a strong epi–mono factorisation $(m',e')$, and
$t^{-1}e'$ is a strong epimorphism, as a composite of strong epimorphisms ({prf:ref}`prop-epimorphism-hierarchy` and {prf:ref}`prop-strong-epi-calculus`).

For the third part, $h=1_I$ satisfies the equations for $a=1_A$ and $b=1_B$. If $h$ and $h'$ satisfy the equations for $(a,b)$ and $(a',b')$, then $h'h$ satisfies those for
$(a'a,b'b)$. By uniqueness, the assignment is a functor.
:::

:::{prf:proposition} Images in categories with pullbacks
:label: prop-images-strong

Let $\mathcal C$ be a category with pullbacks, and let $(m,e)$ be a mono factorisation of a morphism $f$ of $\mathcal C$.

1. The pair $(m,e)$ is an image of $f$ if and only if $j$ is an isomorphism whenever $e=je_0$ with $j$ a monomorphism.
1. If $\mathcal C$ also has equalisers, then $(m,e)$ is an image of $f$ if and only if $e$ is a strong epimorphism. In particular, if $\mathcal C$ has pullbacks, equalisers, and images,
   then it has strong epi–mono factorisations.
:::

:::{prf:proof}
One direction of the first part is {prf:ref}`prop-image-basic`. Conversely, let $e\colon A\to I$ have the property in the statement, and let $(m',e')$ be a mono factorisation of $f$ through $I'$. Let $P=I\times_BI'$ be the
pullback of $m$ and $m'$, with projections $j\colon P\to I$ and $k\colon P\to I'$. The morphism $j$ is a monomorphism by {prf:ref}`prop-pullback-stability`. Since $me=m'e'$, there is $e_0\colon A\to P$ with $je_0=e$. So $j$ is an
isomorphism, and $t=kj^{-1}$ satisfies $m't=mjj^{-1}=m$. Therefore $(m,e)$ is an image of $f$.

For the second part, let $\mathcal C$ have equalisers. If $(m,e)$ is an image, then $e$ is an extremal epimorphism by {prf:ref}`prop-image-basic`, and hence a strong one by
{prf:ref}`prop-strong-extremal`. The converse is part of {prf:ref}`thm-strong-epi-mono-factorisation`.
:::

:::{prf:theorem} Images in regular categories
:label: thm-regular-factorisation

Let $\mathcal C$ be a regular category and $f\colon A\to B$ a morphism of $\mathcal C$.

1. Let $e\colon A\to I$ be the coequaliser of the kernel pair of $f$, and let $m\colon I\to B$ be the morphism with $f=me$. Then $m$ is a monomorphism, and $(m,e)$ is a strong
   epi–mono factorisation of $f$. In particular, $\mathcal C$ has images.
1. Let $g\colon B'\to B$ be a morphism such that the pullbacks $A'=B'\times_BA$ and $I'=B'\times_BI$ exist. Then the induced morphisms $A'\to I'$ and $I'\to B'$ form an image of the projection $A'\to B'$. So images are stable under
   pullback.
:::

:::{prf:proof}
Let $(p,q)$ be the kernel pair of $f$, with $p,q\colon P\to A$. Since $fp=fq$, there is a unique $m$ with $f=me$. Let $(r,s)$ be the kernel pair of $m$, with $r,s\colon R\to I$. Since $mep=meq$, there is a
unique $k\colon P\to R$ with $rk=ep$ and $sk=eq$. The next paragraph shows that $k$ is an epimorphism. As $e$ is the coequaliser of $p$ and $q$, it follows that $rk=ep=eq=sk$, and hence $r=s$. By
{prf:ref}`prop-mono-kernel-pair`, $m$ is a monomorphism.

Let $Q$ be the pullback of $e$ along $r\colon R\to I$, with projections $x\colon Q\to A$ and $k_1\colon Q\to R$, so that $ex=rk_1$. It exists, and $k_1$ is a regular epimorphism, because $\mathcal C$ is regular. By the pasting law
({prf:ref}`thm-pullback-pasting`), $Q$ with the morphisms $x$ and $sk_1$ is the pullback $A\times_BI$ of $f=me$ and $m$. Let $P'$ be the pullback of $e$ along $sk_1\colon Q\to I$, with projections $y\colon P'\to A$ and
$k_2\colon P'\to Q$. Again $k_2$ is a regular epimorphism, and by the pasting law $P'$ with $xk_2$ and $y$ is a pullback $A\times_BA$ of $f$ with itself. So there is an isomorphism $c\colon P\to P'$ with $xk_2c=p$ and
$yc=q$. Then $r(k_1k_2c)=exk_2c=ep$ and $s(k_1k_2c)=eyc=eq$, so $k=k_1k_2c$. This is a composite of epimorphisms, and hence an epimorphism.

The regular epimorphism $e$ is strong by {prf:ref}`prop-epimorphism-hierarchy`. So $(m,e)$ is a strong epi–mono factorisation, and it is an image of $f$ by
{prf:ref}`thm-strong-epi-mono-factorisation`. This proves the first part.

For the second part, the pullback $I'\to B'$ of $m$ is a monomorphism by {prf:ref}`prop-pullback-stability`. By the pasting law, $A'\to I'$ is a pullback of $e$ along $I'\to I$. So it is a regular
epimorphism, and hence a strong one. {prf:ref}`thm-strong-epi-mono-factorisation` gives the claim.
:::

:::{prf:corollary} Regular, strong, and extremal epimorphisms of a regular category
:label: cor-regular-strong-extremal

In a regular category the regular, the strong, and the extremal epimorphisms are the same morphisms. In particular, composites of regular epimorphisms are regular epimorphisms, and if $gf$ is a regular
epimorphism, then so is $g$.
:::

:::{prf:proof}
Regular epimorphisms are strong and strong ones are extremal by {prf:ref}`prop-epimorphism-hierarchy`. Let $f$ be an extremal epimorphism of a regular category, and let $f=me$ be the factorisation of
{prf:ref}`thm-regular-factorisation`. Then $m$ is an isomorphism. As $e$ is a coequaliser of some pair of morphisms, so is $me=f$. The last sentence follows from
{prf:ref}`prop-strong-epi-calculus`.
:::

:::{prf:example} Images in some categories
:label: ex-images

1. In the categories of sets, of groups, of rings, and of modules over a ring, the image of $f\colon A\to B$ is the set $f(A)$ with the structure induced from $B$. The map $A\to f(A)$ is surjective, and it is the coequaliser of
   its kernel pair, so it is a strong epimorphism.
1. In the category of topological spaces the image of a continuous map $f\colon A\to B$ is the set $f(A)$ with the quotient topology from $A$. Indeed, $A\to f(A)$ is then a regular epimorphism, and the inclusion of $f(A)$ in $B$ is
   continuous and injective. The set $f(A)$ with the topology induced from $B$ also gives a mono factorisation, and in general it is a larger one.
1. In an abelian category every morphism factors as $f=me$ with $e$ an epimorphism and $m$ a monomorphism, where $m$ is the kernel of the cokernel of $f$ ({prf:ref}`thm-abelian-properties`). Every epimorphism is
   regular, so $m$ is the image of $f$.
1. Let $\mathcal C$ have finite limits and finite colimits. In this case the image of $f\colon A\to B$ is sometimes defined as the equaliser of the two morphisms $B\to B\sqcup_AB$. This is the smallest regular monomorphism to $B$ through which $f$ factors. For
   topological spaces it is $f(A)$ with the topology induced from $B$, and so it differs in general from the image of {prf:ref}`def-image`.
:::

% history

Grothendieck defined the image of a morphism in an additive category as the kernel of its cokernel. In a footnote he remarks that it would be more natural to define it as the smallest subobject through which the morphism
factors, if there is one, and that this definition is equivalent to the first one only when the category is abelian (p. 126 of {cite}`Grothendieck1957`). Johnstone takes the smallest subobject as the definition, and defines regular
categories as the categories with finite limits and images in which images are stable under pullback (Section A1.3 of {cite}`Johnstone2002Vol1`). Kashiwara and Schapira define images by an equaliser, as in {prf:ref}`ex-images` (Definition 5.1.1 of {cite}`KashiwaraSchapira2006`).

Barr proved the first part of {prf:ref}`thm-regular-factorisation` when he introduced regular categories, and he notes that it is essentially a theorem of Kelly ((2.3) and (2.4) of {cite}`Barr1971`). The results on strong epi–mono
factorisations follow Borceux (Section 4.4 of {cite}`Borceux1994Vol1`), who also treats regular categories (Section 2.1 of {cite}`Borceux1994Vol2`).

% formalisation-note

In Mathlib, images and strong epi–mono factorisations are defined by Kim Morrison and Julia Himmel in `Mathlib/CategoryTheory/Limits/Shapes/Images.lean`. Regular categories and the factorisation in them are due to
Fernando Chu, in `Mathlib/CategoryTheory/RegularCategory/Basic.lean`. The links do not cover {prf:ref}`ex-images`.
