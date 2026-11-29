(sec-functors)=
# Functors

A functor is a morphism of categories: it sends objects to objects and
morphisms to morphisms, preserving domains, codomains, identities and
composition. Constructions such as the fundamental group of a pointed space,
the homology of a chain complex or the free group on a set are functors, and
the fact that a functor sends isomorphisms to isomorphisms is the source of
many invariants.

:::{prf:definition} Functor
:label: def-functor

A *functor* $F\colon\mathcal{C}\to\mathcal{D}$ assigns to each object $c$
of $\mathcal{C}$ an object $Fc$ of $\mathcal{D}$ and to each morphism
$f\colon c\to c'$ a morphism $Ff\colon Fc\to Fc'$, so that $F(gf)=Fg\,Ff$ for
all composable $f,g$ and $F(1_c)=1_{Fc}$ for all objects $c$
(Definition 1.3.1 of {cite}`Riehl2016`). A *contravariant functor* from
$\mathcal{C}$ to $\mathcal{D}$ is a functor $\mathcal{C}^{\mathrm{op}}\to\mathcal{D}$;
it sends $f\colon c\to c'$ to $Ff\colon Fc'\to Fc$
(Definition 1.3.5 of {cite}`Riehl2016`). Functors compose, and the identity
functors are identities for this composition.
:::

:::{prf:example}
:label: ex-functors

1. The forgetful functors $\mathbf{Grp}\to\mathbf{Set}$ and
   $\mathbf{Top}\to\mathbf{Set}$ send a group or a space to its underlying set,
   and the free group functor $\mathbf{Set}\to\mathbf{Grp}$ sends a set to the
   free group on it (Example 1.3.2 of {cite}`Riehl2016`).
1. The fundamental group is a functor $\pi_1$ from pointed spaces to
   groups, and the $n$-th homology is a functor from chain complexes of
   $R$-modules to $R$-modules (Example 1.3.2 of {cite}`Riehl2016`).
1. A functor $BG\to\mathcal{C}$ is an object of $\mathcal{C}$ with a left
   action of the group $G$; for $\mathcal{C}=\mathbf{Set}$, a $G$-set, and for
   $\mathcal{C}$ the category of vector spaces, a representation of $G$
   (Example 1.3.9 of {cite}`Riehl2016`).
1. The dual vector space is a contravariant functor from vector spaces to
   vector spaces (p. 23 of {cite}`Riehl2016`), and the character group is a
   contravariant functor on abelian groups, the example with which Eilenberg
   and Mac Lane introduced functors (§1 of {cite}`EilenbergMacLane1942`).

:::

:::{prf:definition} Hom functors and products of categories
:label: def-hom-functors

For an object $c$ of a locally small category $\mathcal{C}$, the functor
$\mathcal{C}(c,-)\colon\mathcal{C}\to\mathbf{Set}$ sends $x$ to
$\mathcal{C}(c,x)$ and $f\colon x\to y$ to composition with $f$, and the
contravariant functor $\mathcal{C}(-,c)\colon\mathcal{C}^{\mathrm{op}}\to
\mathbf{Set}$ sends $f$ to precomposition with $f$; these are the functors
*represented* by $c$ (Definition 1.3.11 of {cite}`Riehl2016`). The
*product* $\mathcal{C}\times\mathcal{D}$ of two categories has as objects
the pairs $(c,d)$ and as morphisms the pairs of morphisms, composed
componentwise; a functor on a product is a *bifunctor*, such as the
two-sided hom functor $\mathcal{C}(-,-)\colon\mathcal{C}^{\mathrm{op}}\times
\mathcal{C}\to\mathbf{Set}$, which sends $(f,h)$ to $g\mapsto hgf$
(Definitions 1.3.12 and 1.3.13 of {cite}`Riehl2016`).
:::

:::{prf:proposition}
:label: prop-functors-preserve-isomorphisms

Every functor sends isomorphisms to isomorphisms, split monomorphisms to split
monomorphisms and split epimorphisms to split epimorphisms
(Lemma 1.3.8 and p. 19 of {cite}`Riehl2016`). In particular, if a group $G$ acts on
an object $X$ of a category, that is, if $X$ is the image of a functor
$BG\to\mathcal{C}$, then each element of $G$ acts by an automorphism of $X$
(Corollary 1.3.10 of {cite}`Riehl2016`).
:::

:::{prf:proof}
If $gf=1_x$ and $fg=1_y$, then $Fg\,Ff=F(gf)=F(1_x)=1_{Fx}$ and likewise
$Ff\,Fg=1_{Fy}$ (proof of Lemma 1.3.8 of {cite}`Riehl2016`). If only $rs=1$, the
same computation gives $Fr\,Fs=1$. Every morphism of $BG$ is an isomorphism,
with inverse given by the inverse element.
:::

A functor need not preserve monomorphisms or epimorphisms that are not split
(p. 19 of {cite}`Riehl2016`).

:::{prf:definition} Faithful, full and essentially surjective functors
:label: def-full-faithful

A functor $F\colon\mathcal{C}\to\mathcal{D}$ is *full* (respectively,
*faithful*) if each map $\mathcal{C}(x,y)\to\mathcal{D}(Fx,Fy)$ is
surjective (respectively, injective), *fully faithful* if it is both, and
*essentially surjective* if every object of $\mathcal{D}$ is isomorphic
to an object $Fc$ (Definition 1.5.7 of {cite}`Riehl2016`). A faithful functor that
is injective on objects is an *embedding*; it identifies $\mathcal{C}$
with a subcategory of $\mathcal{D}$, which is full if the embedding is full
(Remark 1.5.8 of {cite}`Riehl2016`). A fully faithful functor reflects
isomorphisms: if $Ff$ is an isomorphism, so is $f$
(Exercise 1.5.iv of {cite}`Riehl2016`); indeed, an inverse of $Ff$ is $Fh$ for some
$h$, by fullness, and faithfulness gives $hf=1$ and $fh=1$.
:::

:::{prf:example}
:label: ex-concrete-categories

A *concrete category* is a category with a faithful functor to
$\mathbf{Set}$, such as the forgetful functors of
{prf:ref}`ex-functors` (Definition 1.6.17 of {cite}`Riehl2016`). The forgetful
functor from topological spaces to sets is faithful but not full, and it does
not reflect isomorphisms: a continuous bijection need not be a homeomorphism
({prf:ref}`ex-mono-epi-not-iso`).
:::
