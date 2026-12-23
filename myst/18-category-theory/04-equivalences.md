(sec-equivalences)=
# Equivalences of categories

Isomorphism of categories is too strict a notion for most purposes: the
category of finite-dimensional vector spaces is not isomorphic to the category
of matrices, yet the two describe the same linear algebra. An equivalence
asks only for functors in both directions whose composites are naturally
isomorphic to the identities, and it is detected by a criterion on the functor
alone.

:::{prf:definition} Equivalence of categories
:label: def-equivalence-of-categories

An *equivalence* of categories consists of functors
$F\colon\mathcal{C}\to\mathcal{D}$ and $G\colon\mathcal{D}\to\mathcal{C}$ and
natural isomorphisms $\eta\colon1_{\mathcal{C}}\Rightarrow GF$ and
$\epsilon\colon FG\Rightarrow1_{\mathcal{D}}$; then $\mathcal{C}$ and
$\mathcal{D}$ are *equivalent*, $\mathcal{C}\simeq\mathcal{D}$, and $G$ is
a *quasi-inverse* of $F$. Equivalence of categories is an equivalence
relation. An
*isomorphism* of categories is a functor with an inverse functor; and a
*duality*, or *anti-equivalence*, between $\mathcal{C}$ and
$\mathcal{D}$ is an equivalence $\mathcal{C}^{\mathrm{op}}\simeq\mathcal{D}$.
:::

:::{prf:theorem}
:label: thm-equivalence-criterion

A functor that is part of an equivalence of categories is fully faithful and
essentially surjective. Conversely, assuming the axiom of choice, every fully
faithful and essentially surjective functor is part of an equivalence.
:::

:::{prf:proof}
Let $F$, $G$, $\eta$, and $\epsilon$ form an equivalence. The isomorphisms
$\epsilon_d\colon FGd\to d$ show that $F$ is essentially surjective. Since
$GFf=\eta_{c'}f\eta_c^{-1}$ for $f\colon c\to c'$, the functor $F$ is faithful,
and by symmetry so is $G$. Given $k\colon Fc\to Fc'$, put
$h=\eta_{c'}^{-1}\circ Gk\circ\eta_c$; then $GFh=Gk$, so $Fh=k$ by faithfulness
of $G$, and $F$ is full. Conversely, let $F$ be fully faithful and essentially
surjective, and choose for each object $d$ of $\mathcal{D}$ an object $Gd$ and
an isomorphism $\epsilon_d\colon FGd\to d$. For $\ell\colon d\to d'$ there is,
by full faithfulness, a unique morphism $G\ell$ with
$F(G\ell)=\epsilon_{d'}^{-1}\,\ell\,\epsilon_d$; uniqueness makes $G$ a functor
and $\epsilon$ natural. Finally $\eta_c\colon c\to GFc$ is defined as the
unique morphism with $F\eta_c=\epsilon_{Fc}^{-1}$; it is an isomorphism because
$F$ reflects isomorphisms, and it is natural by faithfulness of $F$.
:::

:::{prf:example}
:label: ex-equivalences

1. For a field $k$, the non-zero finite-dimensional vector spaces over
   $k$ form a category equivalent to the category of matrices over $k$ of
   {prf:ref}`ex-categories`, whose objects are the positive integers; the
   equivalence sends $n$ to
   $k^n$, and a quasi-inverse requires the choice of a basis of each space.
1. A groupoid is *connected* if any two objects are joined by a
   morphism. A connected groupoid is equivalent to the automorphism group of
   any of its objects, viewed as a one-object category; for the fundamental
   groupoid of a path-connected space, this shows that the fundamental groups
   at different base points are isomorphic.
1. The category of pointed sets is equivalent to the category of sets and
   partially defined functions.
1. Pontryagin duality is a duality of the category of locally compact
   abelian groups with itself ({prf:ref}`thm-pontryagin-duality-equivalence`).

:::

:::{prf:definition} Skeleton
:label: def-skeleton-category

A category is *skeletal* if isomorphic objects in it are equal. Choosing
one object in each isomorphism class of a category $\mathcal{C}$ and taking
the full subcategory on these objects gives the *skeleton* of
$\mathcal{C}$.
:::

:::{prf:proposition} Skeletons
:label: prop-skeleton-category

The skeleton of a category $\mathcal{C}$ is a skeletal category equivalent to
$\mathcal{C}$, by {prf:ref}`thm-equivalence-criterion`, and it is unique up
to isomorphism. An equivalence between skeletal categories is an isomorphism,
so two categories are equivalent if and only if their skeletons are isomorphic.
:::

:::{prf:remark}
:label: rem-equivalence-invariance

Notions defined by composition and by the existence of morphisms, such as
isomorphisms, monomorphisms, epimorphisms, and the limits and colimits of
[](#sec-limits), are invariant under equivalence: an equivalence
preserves, reflects, and creates all limits and colimits
({prf:ref}`prop-creation`). Every equivalence can be made into an adjoint equivalence
({prf:ref}`prop-adjoint-equivalence`).
Properties that depend on the objects themselves, such as having exactly one
object in an isomorphism class, are not invariant; a choice of quasi-inverse
generally requires the axiom of choice, and even when one functor of an
equivalence is natural in some parameter the quasi-inverse need not be.
:::

% history

Equivalences of categories were introduced by Grothendieck in the paper on homological algebra
of 1957 (§1.2 of {cite}`Grothendieck1957`), with the remark that the equivalences met in
practice are hardly ever isomorphisms. The definition given there asks in addition that the two
natural isomorphisms be compatible, so that it is the notion of an adjoint equivalence of
{prf:ref}`prop-adjoint-equivalence`, as Riehl notes (p. 30, footnote 37 of {cite}`Riehl2016`).

Gabriel (Chapitre I, §8 of {cite}`Gabriel1962`) started from the same definition and proved that
the compatibility can be left out when only the existence of an equivalence matters. The same
proposition contains {prf:ref}`thm-equivalence-criterion`: a functor is part of an equivalence
if and only if it is bijective on morphisms between any two objects and reaches every object up
to isomorphism (Chapitre I, Proposition 12 of {cite}`Gabriel1962`). Gabriel remarked in the
introduction that two categories are equivalent when they are isomorphic in the category whose
morphisms are the isomorphism classes of functors.

Skeletal categories and the facts of {prf:ref}`prop-skeleton-category` are in an exercise of the
book of Freyd (Chapter 3, Exercise A of {cite}`Freyd1964`), who believed the term skeleton to be
due to Isbell and stated that Isbell knew these facts (Appendix of {cite}`Freyd1964`). The text
follows Section 1.5 of the book of Riehl {cite:p}`Riehl2016`.
