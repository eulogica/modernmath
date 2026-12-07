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
relation (Definition 1.5.4 and Lemma 1.5.5 of {cite}`Riehl2016`). An
*isomorphism* of categories is a functor with an inverse functor; and a
*duality*, or *anti-equivalence*, between $\mathcal{C}$ and
$\mathcal{D}$ is an equivalence $\mathcal{C}^{\mathrm{op}}\simeq\mathcal{D}$.
:::

:::{prf:theorem}
:label: thm-equivalence-criterion

A functor that is part of an equivalence of categories is fully faithful and
essentially surjective. Conversely, assuming the axiom of choice, every fully
faithful and essentially surjective functor is part of an equivalence
(Theorem 1.5.9 of {cite}`Riehl2016`).
:::

:::{prf:proof}
Let $F$, $G$, $\eta$ and $\epsilon$ form an equivalence. The isomorphisms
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
$F$ reflects isomorphisms, and it is natural by faithfulness of $F$
(proof of Theorem 1.5.9 of {cite}`Riehl2016`).
:::

:::{prf:example}
:label: ex-equivalences

1. For a field $k$, the non-zero finite-dimensional vector spaces over
   $k$ form a category equivalent to the category of matrices over $k$ of
   {prf:ref}`ex-categories`, whose objects are the positive integers; the
   equivalence sends $n$ to
   $k^n$, and a quasi-inverse requires the choice of a basis of each space
   (Example 1.5.6 and Corollary 1.5.11 of {cite}`Riehl2016`).
1. A groupoid is *connected* if any two objects are joined by a
   morphism. A connected groupoid is equivalent to the automorphism group of
   any of its objects, viewed as a one-object category; for the fundamental
   groupoid of a path-connected space, this shows that the fundamental groups
   at different base points are isomorphic
   (Proposition 1.5.12 and Corollary 1.5.13 of {cite}`Riehl2016`).
1. The category of pointed sets is equivalent to the category of sets and
   partially defined functions (Example 1.5.6 of {cite}`Riehl2016`).
1. Pontryagin duality is a duality of the category of locally compact
   abelian groups with itself ({prf:ref}`thm-pontryagin-duality-equivalence`).

:::

:::{prf:definition} Skeleton
:label: def-skeleton-category

A category is *skeletal* if isomorphic objects in it are equal. Choosing
one object in each isomorphism class of a category $\mathcal{C}$ and taking
the full subcategory on these objects gives the *skeleton* of
$\mathcal{C}$ (Definition 1.5.15 and Remark 1.5.16 of {cite}`Riehl2016`).
:::

:::{prf:proposition} Skeletons
:label: prop-skeleton-category

The skeleton of a category $\mathcal{C}$ is a skeletal category equivalent to
$\mathcal{C}$, by {prf:ref}`thm-equivalence-criterion`, and it is unique up
to isomorphism. An equivalence between skeletal categories is an isomorphism,
so two categories are equivalent if and only if their skeletons are isomorphic
(Definition 1.5.15 and Remark 1.5.16 of {cite}`Riehl2016`).
:::

:::{prf:remark}
:label: rem-equivalence-invariance

Notions defined by composition and by the existence of morphisms, such as
isomorphisms, monomorphisms, epimorphisms and the limits and colimits of
[](#sec-limits), are invariant under equivalence: an equivalence
preserves, reflects and creates all limits and colimits
({prf:ref}`prop-creation`). Riehl notes that Grothendieck introduced
equivalences of categories in the form of adjoint equivalences
({prf:ref}`prop-adjoint-equivalence`) (p. 30, footnote 37 of {cite}`Riehl2016`).
Properties that depend on the objects themselves, such as having exactly one
object in an isomorphism class, are not invariant; a choice of quasi-inverse
generally requires the axiom of choice, and even when one functor of an
equivalence is natural in some parameter the quasi-inverse need not be
(Remark 1.5.14 of {cite}`Riehl2016`).
:::
