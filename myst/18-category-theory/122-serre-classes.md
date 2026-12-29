(sec-serre-classes)=
# Serre classes and quotient categories

A Serre class in an abelian category is a class of objects that is closed under subobjects, quotient objects, and extensions. An example is the class of the torsion groups in the category of abelian groups. The objects of a Serre class can be made zero in a universal way. The result is the quotient category, which is abelian again, and it is obtained by inverting the morphisms whose kernel and cokernel belong to the class.

This page contains the following statements.

* {prf:ref}`def-serre-class` and {prf:ref}`prop-properties-of-serre-classes` introduce Serre classes.
* {prf:ref}`def-morphisms-modulo-a-serre-class`, {prf:ref}`prop-morphisms-modulo-a-serre-class`, and {prf:ref}`thm-calculus-of-fractions-modulo-a-serre-class` are about the morphisms that become isomorphisms in the quotient.
* {prf:ref}`def-quotient-by-a-serre-class` and {prf:ref}`thm-quotient-by-a-serre-class` construct the quotient category and show that it is abelian. {prf:ref}`prop-morphisms-and-exact-sequences-in-the-quotient` describes its morphisms and its short exact sequences.
* {prf:ref}`thm-universal-property-of-the-quotient-category` is the universal property for exact functors, and {prf:ref}`thm-quotients-and-fully-faithful-adjoints` recognises quotient categories by adjoint functors.
* {prf:ref}`def-closed-object`, {prf:ref}`lem-characterisations-of-closed-objects`, and {prf:ref}`thm-localising-classes` treat the case in which the quotient functor has a right adjoint.
* {prf:ref}`ex-serre-classes` contains examples.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`). We use the notation for subobjects of [](#sec-exact-colimits). The sets of morphisms of a quotient category can be proper classes if $\mathcal A$ is not well-powered. As on [](#sec-calculus-of-fractions), we allow this.

## Serre classes

:::{prf:definition} Serre class
:label: def-serre-class

A *Serre class* in $\mathcal A$ is a nonempty class $\mathcal S$ of objects with the following property. For every short exact sequence $0\to X'\to X\to X''\to0$ in $\mathcal A$, the object $X$ belongs to $\mathcal S$ if and only if $X'$ and $X''$ belong to $\mathcal S$.
:::

So a Serre class contains $0$, all objects isomorphic to one of its members, and all subobjects and quotient objects of its members. A Serre class and the full subcategory with these objects are denoted by the same symbol. This subcategory is also called a *Serre subcategory*.

:::{prf:proposition} Properties of Serre classes
:label: prop-properties-of-serre-classes

Let $\mathcal S$ be a Serre class in $\mathcal A$.

1. If $X\to Y\to Z$ is exact at $Y$, and $X$ and $Z$ belong to $\mathcal S$, then $Y$ belongs to $\mathcal S$.
1. The full subcategory $\mathcal S$ is abelian, and its inclusion functor is exact.
1. If $F\colon\mathcal B\to\mathcal A$ is an exact functor from an abelian category, then the objects $X$ of $\mathcal B$ with $F(X)\in\mathcal S$ form a Serre class. In particular, the objects $X$ with $F(X)\cong0$ form a Serre class, the *kernel* $\ker F$ of $F$.
1. Let $\mathcal E$ be a class of objects of $\mathcal A$. The objects $X$ that have a chain of subobjects $0=X_0\le X_1\le\dots\le X_n=X$ such that each $X_i/X_{i-1}$ is a quotient of a subobject of a member of $\mathcal E$ form the smallest Serre class that contains $\mathcal E$.

:::

:::{prf:proof}
(1) The object $Y$ is an extension of a subobject of $Z$ by a quotient object of $X$.

(2) The class is closed under finite direct sums, kernels, and cokernels. So the assertion follows from {prf:ref}`thm-full-abelian-subcategories`.

(3) An exact functor maps short exact sequences to short exact sequences.

(4) Every such object belongs to every Serre class that contains $\mathcal E$. Let $\mathcal T$ be the class of these objects, and let $0\to X'\to X\to X''\to0$ be exact. If $X$ has a chain $(X_i)$ as above, then $X'$ has the chain of the subobjects $X'\cap X_i$, and $X''$ has the chain of the images of the $X_i$. The quotients in these chains are subobjects and quotient objects of $X_i/X_{i-1}$. A subobject or quotient object of a quotient of a subobject of $E$ is again of this form. If $X'$ and $X''$ have such chains, then the chain of $X'$ followed by the inverse image in $X$ of the chain of $X''$ is a chain for $X$. So $\mathcal T$ is a Serre class.
:::

## Morphisms modulo a Serre class

:::{prf:definition} Morphisms modulo a Serre class
:label: def-morphisms-modulo-a-serre-class

Let $\mathcal S$ be a Serre class in $\mathcal A$. A morphism $f$ of $\mathcal A$ is a *monomorphism modulo $\mathcal S$* if $\ker f\in\mathcal S$, and an *epimorphism modulo $\mathcal S$* if $\mathrm{coker}\,f\in\mathcal S$. It is an *isomorphism modulo $\mathcal S$* if both conditions hold. The class of the isomorphisms modulo $\mathcal S$ is denoted by $W_{\mathcal S}$.
:::

:::{prf:proposition} Properties of morphisms modulo a Serre class
:label: prop-morphisms-modulo-a-serre-class

Let $\mathcal S$ be a Serre class in $\mathcal A$.

1. The monomorphisms, the epimorphisms, and the isomorphisms modulo $\mathcal S$ are closed under composition and contain all isomorphisms. If two of the morphisms $f$, $g$, and $gf$ belong to $W_{\mathcal S}$, then so does the third.
1. A pushout or a pullback of a morphism of $W_{\mathcal S}$ belongs to $W_{\mathcal S}$.
1. For a morphism $f\colon X\to Y$ the following conditions are equivalent: the image of $f$ belongs to $\mathcal S$; there is a morphism $s\colon X'\to X$ in $W_{\mathcal S}$ with $fs=0$; there is a morphism $t\colon Y\to Y'$ in $W_{\mathcal S}$ with $tf=0$.

:::

:::{prf:proof}
(1) For $f\colon X\to Y$ and $g\colon Y\to Z$ there is by {prf:ref}`thm-kernels-and-cokernels-of-a-composite` an exact sequence

$$
0\to\ker f\to\ker gf\to\ker g\to\mathrm{coker}\,f\to\mathrm{coker}\,gf\to\mathrm{coker}\,g\to0 .
$$

If two of the three morphisms belong to $W_{\mathcal S}$, then in this sequence each of the two objects that belong to the third morphism lies between two objects of $\mathcal S$ or between $0$ and an object of $\mathcal S$. So it belongs to $\mathcal S$ by {prf:ref}`prop-properties-of-serre-classes`(1). The same sequence shows that the monomorphisms and the epimorphisms modulo $\mathcal S$ are closed under composition.

(2) Let $s'\colon B\to P$ be the pushout of $s\colon A\to C$ along a morphism $A\to B$. By {prf:ref}`thm-squares-and-exact-sequences` the morphism $\ker s\to\ker s'$ is an epimorphism, and $\mathrm{coker}\,s\to\mathrm{coker}\,s'$ is an isomorphism. The statement for pullbacks is dual.

(3) If the image $I$ of $f$ belongs to $\mathcal S$, let $s$ be the inclusion of the kernel of $f$ and $t\colon Y\to Y/I$ the projection. The cokernel of $s$ and the kernel of $t$ are isomorphic to $I$. So $s$ and $t$ belong to $W_{\mathcal S}$. Conversely, if $fs=0$, then the image of $f$ is a quotient of $\mathrm{coker}\,s$. If $tf=0$, then the image of $f$ is a subobject of $\ker t$.
:::

:::{prf:theorem} Calculus of fractions modulo a Serre class
:label: thm-calculus-of-fractions-modulo-a-serre-class

Let $\mathcal S$ be a Serre class in $\mathcal A$. The class $W_{\mathcal S}$ admits a left and a right calculus of fractions.
:::

:::{prf:proof}
The conditions are self-dual, because $\mathcal S$ is a Serre class in $\mathcal A^{\mathrm{op}}$ with the same isomorphisms modulo $\mathcal S$. So we consider only the left calculus. By {prf:ref}`prop-morphisms-modulo-a-serre-class`(1) the class contains the identities and is closed under composition. For $s\colon Y\to A$ in $W_{\mathcal S}$ and $g\colon Y\to B$ the pushout of $s$ along $g$ is a morphism $B\to P$ in $W_{\mathcal S}$, which gives the square axiom. If $us=vs$ with $s\in W_{\mathcal S}$, then $(u-v)s=0$. By {prf:ref}`prop-morphisms-modulo-a-serre-class`(3) there is a morphism $t\in W_{\mathcal S}$ with $t(u-v)=0$.
:::

## The quotient category

:::{prf:definition} Quotient by a Serre class
:label: def-quotient-by-a-serre-class

Let $\mathcal S$ be a Serre class in $\mathcal A$. The *quotient category* $\mathcal A/\mathcal S$ is the category of fractions of $\mathcal A$ with respect to $W_{\mathcal S}$, constructed in {prf:ref}`prop-localisation-by-fractions`. It has the same objects as $\mathcal A$. The functor $Q\colon\mathcal A\to\mathcal A/\mathcal S$ is the localisation functor.
:::

So every morphism $QX\to QY$ is of the form $Q(s)^{-1}Q(f)$ with morphisms $f\colon X\to Z$ and $s\colon Y\to Z$ of $\mathcal A$ and $s\in W_{\mathcal S}$, and it is also of the form $Q(g)Q(t)^{-1}$ with $t\colon Z'\to X$ in $W_{\mathcal S}$ and $g\colon Z'\to Y$.

:::{prf:theorem} Quotients of abelian categories
:label: thm-quotient-by-a-serre-class

Let $\mathcal S$ be a Serre class in $\mathcal A$.

1. The category $\mathcal A/\mathcal S$ is abelian, and the functor $Q\colon\mathcal A\to\mathcal A/\mathcal S$ is exact.
1. A morphism $f$ of $\mathcal A$ satisfies $Q(f)=0$ if and only if the image of $f$ belongs to $\mathcal S$. In particular, $\ker Q=\mathcal S$.
1. The morphism $Q(f)$ is a monomorphism, an epimorphism, or an isomorphism if and only if $f$ is a monomorphism, an epimorphism, or an isomorphism modulo $\mathcal S$, respectively.

:::

:::{prf:proof}
*Addition.* Let $\alpha,\beta\colon QX\to QY$ be morphisms. By the square axiom they have a common denominator, that is, $\alpha=Q(s)^{-1}Q(f)$ and $\beta=Q(s)^{-1}Q(g)$ with $s\in W_{\mathcal S}$. We define $\alpha+\beta=Q(s)^{-1}Q(f+g)$. If $s$ is replaced by $hs\in W_{\mathcal S}$, and $f$ and $g$ by $hf$ and $hg$, then the sum does not change. By {prf:ref}`cor-categorical-localisation-equality` two presentations with the same denominator $s$ satisfy $h(f-f')=0$ and $h(g-g')=0$ for a morphism $h\in W_{\mathcal S}$. So the sum is well defined, and it makes the morphisms $QX\to QY$ an abelian group.

Composition is additive in each variable. To see this, let $\alpha=Q(s)^{-1}Q(f)\colon QX\to QY$, and let $\gamma=Q(t)^{-1}Q(g)$ and $\gamma'=Q(t)^{-1}Q(g')$ be morphisms $QY\to QZ$. By the square axiom, applied twice, there are morphisms $a,a',b$ with $b\in W_{\mathcal S}$, $as=bg$, and $a's=bg'$. So $\gamma\alpha=Q(bt)^{-1}Q(af)$ and $\gamma'\alpha=Q(bt)^{-1}Q(a'f)$. Because $(a+a')s=b(g+g')$, we also have $(\gamma+\gamma')\alpha=Q(bt)^{-1}Q((a+a')f)$, and this is $\gamma\alpha+\gamma'\alpha$. The additivity in $\alpha$ is clear from $\gamma\alpha=Q(bt)^{-1}Q(af)$. The functor $Q$ is additive, and so it preserves finite direct sums. As every object of $\mathcal A/\mathcal S$ is of the form $QX$, the category $\mathcal A/\mathcal S$ is additive.

*Zero morphisms.* By {prf:ref}`cor-categorical-localisation-equality` we have $Q(f)=0$ if and only if $tf=0$ for some $t\in W_{\mathcal S}$. By {prf:ref}`prop-morphisms-modulo-a-serre-class`(3) this means that the image of $f$ belongs to $\mathcal S$. For $f=1_X$ we obtain that $QX\cong0$ if and only if $X\in\mathcal S$. This proves (2).

*Kernels.* Let $f\colon X\to Y$ be a morphism of $\mathcal A$ with the kernel $k\colon K\to X$. We show that $Q(k)$ is a kernel of $Q(f)$. Let $\alpha\colon QZ\to QX$ with $Q(f)\alpha=0$. We write $\alpha=Q(g)Q(t)^{-1}$ with $t\in W_{\mathcal S}$. Then $Q(fg)=0$, and there is $t'\in W_{\mathcal S}$ with $fgt'=0$. So $gt'=kh$ for a morphism $h$, and $\alpha=Q(k)Q(h)Q(tt')^{-1}$. If $Q(k)\beta=0$ for a morphism $\beta=Q(h)Q(t)^{-1}$, then $kht'=0$ for some $t'\in W_{\mathcal S}$. So $ht'=0$ and $\beta=0$. Hence $Q(k)$ is a kernel of $Q(f)$. Dually, $Q$ maps a cokernel of $f$ to a cokernel of $Q(f)$.

Every morphism of $\mathcal A/\mathcal S$ is of the form $Q(s)^{-1}Q(f)$. So it has a kernel and a cokernel, and its canonical morphism from the coimage to the image is isomorphic to that of $Q(f)$. The latter is the image under $Q$ of the isomorphism $\mathrm{coim}\,f\to\mathrm{im}\,f$. So $\mathcal A/\mathcal S$ is abelian, and $Q$ is exact because it preserves kernels and cokernels. This proves (1).

(3) As $Q$ is exact, $Q(f)$ is a monomorphism if and only if $Q(\ker f)\cong0$, which means by (2) that $\ker f\in\mathcal S$. The statement on epimorphisms is dual, and in an abelian category a morphism is an isomorphism if and only if it is a monomorphism and an epimorphism.
:::

:::{prf:proposition} Morphisms and exact sequences in the quotient
:label: prop-morphisms-and-exact-sequences-in-the-quotient

Let $\mathcal S$ be a Serre class in $\mathcal A$, and let $X$ and $Y$ be objects of $\mathcal A$.

1. There is a canonical isomorphism

   $$
   \mathrm{colim}\,\mathcal A(X',Y/Y')\cong(\mathcal A/\mathcal S)(QX,QY),
   $$

   where the filtered colimit is over the pairs of a subobject $X'$ of $X$ with $X/X'\in\mathcal S$ and a subobject $Y'$ of $Y$ with $Y'\in\mathcal S$. The class of $g\colon X'\to Y/Y'$ corresponds to $Q(p)^{-1}Q(g)Q(i)^{-1}$ for the inclusion $i\colon X'\to X$ and the projection $p\colon Y\to Y/Y'$.
1. Every short exact sequence in $\mathcal A/\mathcal S$ is isomorphic to the image under $Q$ of a short exact sequence in $\mathcal A$.

:::

:::{prf:proof}
(1) The pairs are ordered by $(X',Y')\le(X'',Y'')$ if $X''\le X'$ and $Y'\le Y''$. Because $\mathcal S$ is closed under finite direct sums, subobjects, and quotient objects, any two pairs $(X',Y')$ and $(X'',Y'')$ lie below $(X'\cap X'',Y'+Y'')$. The morphisms $i$ and $p$ belong to $W_{\mathcal S}$, and the map is well defined and additive. Let $g\colon X'\to Y/Y'$ be a morphism with $Q(g)=0$. The image of $g$ is of the form $Y''/Y'$ and belongs to $\mathcal S$. So $Y''\in\mathcal S$, and the composite of $g$ with $Y/Y'\to Y/Y''$ is zero. Hence the map is injective. A morphism $QX\to QY$ is of the form $Q(s)^{-1}Q(f)$ with $f\colon X\to Z$ and $s\colon Y\to Z$ in $W_{\mathcal S}$. Let $Y'=\ker s$, and let $X'=f^{-1}(s(Y))$. The object $X/X'$ is isomorphic to a subobject of $Z/s(Y)=\mathrm{coker}\,s$, and so it belongs to $\mathcal S$. The morphism $f$ induces a morphism $g\colon X'\to s(Y)\cong Y/Y'$, and $Q(s)^{-1}Q(f)=Q(p)^{-1}Q(g)Q(i)^{-1}$. So the map is surjective.

(2) A monomorphism of $\mathcal A/\mathcal S$ is of the form $Q(s)^{-1}Q(f)$ with $f\colon X\to Z$ and $s\colon Y\to Z$ in $W_{\mathcal S}$. So it is isomorphic to $Q(f)$, and $Q(f)$ is a monomorphism. By {prf:ref}`thm-quotient-by-a-serre-class`(3) $\ker f\in\mathcal S$. Let $U$ be the image of $f$. The morphism $QX\to QU$ is an isomorphism. So the given sequence is isomorphic to the image of $0\to U\to Z\to Z/U\to0$.
:::

:::{prf:theorem} Universal property of the quotient category
:label: thm-universal-property-of-the-quotient-category

Let $\mathcal S$ be a Serre class in $\mathcal A$, and let $\mathcal B$ be an abelian category.

1. Let $F\colon\mathcal A\to\mathcal B$ be an exact functor with $\mathcal S\subseteq\ker F$. There is a unique functor $\overline F\colon\mathcal A/\mathcal S\to\mathcal B$ with $F=\overline FQ$, and $\overline F$ is exact.
1. An additive functor $H\colon\mathcal A/\mathcal S\to\mathcal B$ is left exact, right exact, or exact if and only if $HQ$ has this property.
1. In (1) the functor $\overline F$ is faithful if and only if $\mathcal S=\ker F$.

:::

:::{prf:proof}
(1) An exact functor $F$ with $\mathcal S\subseteq\ker F$ maps the morphisms of $W_{\mathcal S}$ to isomorphisms. So $\overline F$ exists and is unique by {prf:ref}`prop-localisation-by-fractions`. By the definition of the sum of morphisms with a common denominator, $\overline F$ is additive. It is exact by (2).

(2) As $Q$ is exact, $HQ$ is left exact if $H$ is. Conversely, let $HQ$ be left exact. Every morphism of $\mathcal A/\mathcal S$ is isomorphic to $Q(f)$ for a morphism $f$ of $\mathcal A$, and its kernel is $Q(k)$ for a kernel $k$ of $f$. So $H$ preserves kernels, and it is left exact. The statement for right exact functors is dual.

(3) If $\overline F$ is faithful and $F(X)\cong0$, then $1_{QX}=0$, so $QX\cong0$ and $X\in\mathcal S$. Conversely, let $\mathcal S=\ker F$, and let $Q(f)$ be a morphism with $\overline F(Q(f))=F(f)=0$. As $F$ is exact, $F(\mathrm{im}\,f)\cong0$. So $\mathrm{im}\,f\in\mathcal S$ and $Q(f)=0$. Every morphism of $\mathcal A/\mathcal S$ is isomorphic to one of this form.
:::

## Quotient functors with a right adjoint

:::{prf:theorem} Exact functors with a fully faithful right adjoint
:label: thm-quotients-and-fully-faithful-adjoints

Let $F\colon\mathcal A\to\mathcal B$ be an exact functor between abelian categories that has a full and faithful right adjoint $G$. The induced functor $\overline F\colon\mathcal A/\ker F\to\mathcal B$ is an equivalence of categories.
:::

:::{prf:proof}
Let $\eta$ and $\varepsilon$ be the unit and the counit. Because $G$ is full and faithful, $\varepsilon$ is an isomorphism. So $B\cong FG(B)$ for every object $B$, and $\overline F$ is essentially surjective. It is faithful by {prf:ref}`thm-universal-property-of-the-quotient-category`(3). Let $\beta\colon F(X)\to F(Y)$ be a morphism, and let $b=G(\beta)\eta_X\colon X\to GF(Y)$. By the triangle identity $F(\eta_Y)$ is the inverse of $\varepsilon_{F(Y)}$. So $\eta_Y$ belongs to $W_{\ker F}$, and $Q(\eta_Y)$ is an isomorphism. The naturality of $\varepsilon$ gives $\varepsilon_{F(Y)}F(b)=\beta\,\varepsilon_{F(X)}F(\eta_X)=\beta$. So $\beta=F(\eta_Y)^{-1}F(b)=\overline F\bigl(Q(\eta_Y)^{-1}Q(b)\bigr)$, and $\overline F$ is full.
:::

For example, let $\mathcal A$ be a Grothendieck category with a generator $G$, and let $R$ be the ring of endomorphisms of $G$. By {prf:ref}`thm-gabriel-popescu` the functor $-\otimes_RG\colon\mathrm{Mod}(R)\to\mathcal A$ satisfies the hypotheses. So $\mathcal A$ is equivalent to a quotient of $\mathrm{Mod}(R)$ by a Serre class.

:::{prf:definition} Closed objects and localising classes
:label: def-closed-object

Let $\mathcal S$ be a Serre class in $\mathcal A$. An object $M$ of $\mathcal A$ is *$\mathcal S$-closed* if the map $\mathcal A(Y,M)\to\mathcal A(X,M)$, $g\mapsto gu$, is bijective for every morphism $u\colon X\to Y$ of $W_{\mathcal S}$. The class $\mathcal S$ is *localising* if the functor $Q\colon\mathcal A\to\mathcal A/\mathcal S$ has a right adjoint, which is called the *section functor*.
:::

:::{prf:lemma} Characterisations of closed objects
:label: lem-characterisations-of-closed-objects

Let $\mathcal S$ be a Serre class in $\mathcal A$. For an object $M$ of $\mathcal A$ the following conditions are equivalent.

1. The object $M$ is $\mathcal S$-closed.
1. Every subobject of $M$ that belongs to $\mathcal S$ is zero, and every short exact sequence $0\to M\to N\to K\to0$ with $K\in\mathcal S$ splits.
1. The map $\mathcal A(X,M)\to(\mathcal A/\mathcal S)(QX,QM)$ is bijective for every object $X$ of $\mathcal A$.

:::

:::{prf:proof}
(1) implies (2). For $K\in\mathcal S$ the morphism $0\to K$ belongs to $W_{\mathcal S}$. So $\mathcal A(K,M)=0$, and a subobject of $M$ in $\mathcal S$ is zero. In a short exact sequence as in (2) the morphism $M\to N$ belongs to $W_{\mathcal S}$. So $1_M$ extends to a morphism $N\to M$, and the sequence splits.

(2) implies (3). Let $g\colon X\to M$ with $Q(g)=0$. The image of $g$ belongs to $\mathcal S$, and so it is zero. Hence the map is injective. By {prf:ref}`prop-morphisms-and-exact-sequences-in-the-quotient`(1) and because $M$ has no nonzero subobject in $\mathcal S$, every morphism $QX\to QM$ is of the form $Q(g)Q(i)^{-1}$ for a morphism $g\colon X'\to M$ on a subobject $i\colon X'\to X$ with $X/X'\in\mathcal S$. Let $N$ be the pushout of $i$ along $g$. The sequence $0\to M\to N\to X/X'\to0$ is exact and splits. So $g$ extends to a morphism $h\colon X\to M$, and $Q(h)=Q(g)Q(i)^{-1}$.

(3) implies (1), because $Q(u)$ is an isomorphism for $u\in W_{\mathcal S}$.
:::

:::{prf:theorem} Localising classes
:label: thm-localising-classes

Let $\mathcal S$ be a Serre class in $\mathcal A$.

1. If $\mathcal S$ is localising, then the section functor $J\colon\mathcal A/\mathcal S\to\mathcal A$ is full, faithful, and left exact, and its values are, up to isomorphism, the $\mathcal S$-closed objects. For every object $X$ the unit $X\to JQX$ belongs to $W_{\mathcal S}$.
1. The class $\mathcal S$ is localising if and only if for every object $X$ of $\mathcal A$ there is a morphism $X\to M$ in $W_{\mathcal S}$ to an $\mathcal S$-closed object $M$.
1. Let $\mathcal A$ be a Grothendieck category. The class $\mathcal S$ is localising if and only if it is closed under small coproducts. In this case $\mathcal A/\mathcal S$ is a Grothendieck category.

:::

:::{prf:proof}
(1) Let $N$ be an object of $\mathcal A/\mathcal S$. For $u\in W_{\mathcal S}$ the map $\mathcal A(u,JN)$ is isomorphic to $(\mathcal A/\mathcal S)(Q(u),N)$, and so it is bijective. Hence $JN$ is $\mathcal S$-closed. The adjunction bijection is the composite

$$
\mathcal A(X,JN)\to(\mathcal A/\mathcal S)(QX,QJN)\to(\mathcal A/\mathcal S)(QX,N),
$$

in which the second map is the composition with the counit $\varepsilon_N$. The first map is bijective by {prf:ref}`lem-characterisations-of-closed-objects`. So the second one is bijective for all $X$, and $\varepsilon_N$ is an isomorphism. This means that $J$ is full and faithful. By the triangle identity $Q(\eta_X)$ is an isomorphism for the unit $\eta_X\colon X\to JQX$, and so $\eta_X\in W_{\mathcal S}$ by {prf:ref}`thm-quotient-by-a-serre-class`(3). If $X$ is closed, then the identity of $X$ extends along $\eta_X$ to a morphism $r$ with $r\eta_X=1$. Since $\eta_Xr\eta_X=\eta_X$ and $JQX$ is closed, also $\eta_Xr=1$. So $X\cong JQX$. A right adjoint is left exact.

(2) If $\mathcal S$ is localising, then the unit has this property by (1). Conversely, let $X\to M$ be such a morphism. For every object $Z$ of $\mathcal A$ there are bijections

$$
(\mathcal A/\mathcal S)(QZ,QX)\cong(\mathcal A/\mathcal S)(QZ,QM)\cong\mathcal A(Z,M),
$$

natural in $Z$. As every object of $\mathcal A/\mathcal S$ is of the form $QX$, the functor $Q$ has a right adjoint by {prf:ref}`prop-adjoint-universal-arrows`.

(3) If $\mathcal S$ is localising, then $Q$ preserves coproducts, and $\mathcal S=\ker Q$ is closed under coproducts. Conversely, let $\mathcal S$ be closed under coproducts. For an object $X$ let $t(X)$ be the sum of all subobjects of $X$ that belong to $\mathcal S$. It is a quotient of a coproduct of objects of $\mathcal S$. So it is the largest subobject of $X$ in $\mathcal S$. Because $\mathcal S$ is closed under extensions, $X/t(X)$ has no nonzero subobject in $\mathcal S$. Let $E$ be an injective envelope of $\overline X=X/t(X)$, which exists by {prf:ref}`thm-injective-envelopes`. A nonzero subobject of $E$ in $\mathcal S$ would have a nonzero intersection with $\overline X$, and so there is none. Let $M$ be the subobject of $E$ that contains $\overline X$ and satisfies $M/\overline X=t(E/\overline X)$. The composite $X\to\overline X\to M$ has the kernel $t(X)$ and the cokernel $M/\overline X$, and it belongs to $W_{\mathcal S}$.

We show that $M$ satisfies the second condition of {prf:ref}`lem-characterisations-of-closed-objects`. It has no nonzero subobject in $\mathcal S$. Let $0\to M\to N\to K\to0$ be exact with $K\in\mathcal S$. The inclusion $M\to E$ extends to a morphism $h\colon N\to E$, since $E$ is injective. The composite of $h$ with $E\to E/M$ vanishes on $M$, and so its image is a quotient of $K$ and belongs to $\mathcal S$. But $E/M$ is isomorphic to the quotient of $E/\overline X$ by $t(E/\overline X)$ and has no nonzero subobject in $\mathcal S$. So $h$ factors through $M$, and the sequence splits. By (2) $\mathcal S$ is localising.

By (1) $\mathcal A/\mathcal S$ is equivalent to the full subcategory of the closed objects, which is reflective with the reflector $JQ$. The reflector preserves kernels, because $Q$ is exact and $J$ is left exact. So $\mathcal A/\mathcal S$ is a Grothendieck category by {prf:ref}`thm-constructions-of-grothendieck-categories` and {prf:ref}`thm-basic-properties-of-grothendieck-categories`(5).
:::

:::{prf:example} Torsion groups and sheaves
:label: ex-serre-classes

1. The torsion groups form a localising class $\mathcal S$ in $\mathbf{Ab}$. It is the kernel of the exact functor $\mathbb Q\otimes-$ from $\mathbf{Ab}$ to the category of vector spaces over $\mathbb Q$, which has a full and faithful right adjoint. So $\mathbf{Ab}/\mathcal S$ is equivalent to the category of vector spaces over $\mathbb Q$. The $\mathcal S$-closed groups are the torsion-free divisible groups.
1. The finite groups form a Serre class in the category of finitely generated abelian groups, and the quotient is equivalent to the category of finite-dimensional vector spaces over $\mathbb Q$. This class is not localising. A closed object $M$ would be torsion-free, hence free of finite rank. The sequence $0\to\mathbb Z\to\mathbb Z\to\mathbb Z/2\to0$ does not split, and so only $M=0$ is closed. But there is no isomorphism from $\mathbb Z$ to $0$ modulo finite groups.
1. The countable abelian groups form a Serre class in $\mathbf{Ab}$ that is not closed under coproducts. So it is not localising.
1. Let $U$ be an open subset of a topological space $X$. The restriction of sheaves of abelian groups from $X$ to $U$ is an exact functor, and it has a full and faithful right adjoint, the direct image along $U\to X$. So the category of sheaves on $U$ is equivalent to the quotient of the category of sheaves on $X$ by the Serre class of the sheaves whose restriction to $U$ is zero.

:::

% history

Serre defined classes of abelian groups for the study of homotopy groups modulo such a class. The Stacks Project takes its definition of a Serre subcategory from there and notes that the notion was extended to abelian categories by many authors in slightly different ways (Tag 02MN of {cite}`StacksProject`).

Grothendieck's paper of 1957 is the reference in Gabriel's thesis for thick subcategories and quotient categories (Chapitre III, Section 1, p. 365 of {cite}`Gabriel1962`). Gabriel defines the morphisms of the quotient category by the filtered colimit of {prf:ref}`prop-morphisms-and-exact-sequences-in-the-quotient`, and studies section functors, closed objects, and localising subcategories. The motivation given there is the restriction of sheaves to an open subset (Chapitre III, p. 364 of {cite}`Gabriel1962`). The construction by a calculus of fractions, which this page uses, is that of the Stacks Project (Tag 02MS of {cite}`StacksProject`) and of Mathlib.

% formalisation-note

In Mathlib, Serre classes are in the directory `Mathlib/CategoryTheory/Abelian/SerreClass`, by Joël Riou. A Serre class is a property of objects there, and the results on the quotient are stated for every localisation functor at the isomorphisms modulo the class. The links do not cover the generation of Serre classes, the description of morphisms by a filtered colimit, and the statements on closed objects and localising classes.
