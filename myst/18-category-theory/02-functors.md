(sec-functors)=
# Functors

A functor is a morphism of categories: it sends objects to objects and
morphisms to morphisms, preserving domains, codomains, identities, and
composition. Constructions such as the fundamental group of a pointed space,
the homology of a chain complex, or the free group on a set are functors, and
the fact that a functor sends isomorphisms to isomorphisms is the source of
many invariants.

:::{prf:definition} Functor
:label: def-functor

A *functor* $F\colon\mathcal{C}\to\mathcal{D}$ assigns to each object $c$
of $\mathcal{C}$ an object $Fc$ of $\mathcal{D}$ and to each morphism
$f\colon c\to c'$ a morphism $Ff\colon Fc\to Fc'$, so that $F(gf)=Fg\,Ff$ for
all composable $f,g$ and $F(1_c)=1_{Fc}$ for all objects $c$. A *contravariant functor* from
$\mathcal{C}$ to $\mathcal{D}$ is a functor $\mathcal{C}^{\mathrm{op}}\to\mathcal{D}$;
it sends $f\colon c\to c'$ to $Ff\colon Fc'\to Fc$. Functors compose, and the identity
functors are identities for this composition.
:::

:::{prf:example}
:label: ex-functors

1. The forgetful functors $\mathbf{Grp}\to\mathbf{Set}$ and
   $\mathbf{Top}\to\mathbf{Set}$ send a group or a space to its underlying set,
   and the free group functor $\mathbf{Set}\to\mathbf{Grp}$ sends a set to the
   free group on it.
1. The fundamental group is a functor $\pi_1$ from pointed spaces to
   groups, and the $n$-th homology is a functor from chain complexes of
   $R$-modules to $R$-modules.
1. A functor $BG\to\mathcal{C}$ is an object of $\mathcal{C}$ with a left
   action of the group $G$; for $\mathcal{C}=\mathbf{Set}$, a $G$-set, and for
   $\mathcal{C}$ the category of vector spaces, a representation of $G$.
1. The dual vector space is a contravariant functor from vector spaces to vector spaces, and
   the character group is a contravariant functor on abelian groups.

:::

:::{prf:definition} Hom functors and products of categories
:label: def-hom-functors

For an object $c$ of a locally small category $\mathcal{C}$, the functor
$\mathcal{C}(c,-)\colon\mathcal{C}\to\mathbf{Set}$ sends $x$ to
$\mathcal{C}(c,x)$ and $f\colon x\to y$ to composition with $f$, and the
contravariant functor $\mathcal{C}(-,c)\colon\mathcal{C}^{\mathrm{op}}\to
\mathbf{Set}$ sends $f$ to precomposition with $f$; these are the functors
*represented* by $c$. The
*product* $\mathcal{C}\times\mathcal{D}$ of two categories has as objects
the pairs $(c,d)$ and as morphisms the pairs of morphisms, composed
componentwise; a functor on a product is a *bifunctor*, such as the
two-sided hom functor $\mathcal{C}(-,-)\colon\mathcal{C}^{\mathrm{op}}\times
\mathcal{C}\to\mathbf{Set}$, which sends $(f,h)$ to $g\mapsto hgf$.
:::

:::{prf:proposition}
:label: prop-functors-preserve-isomorphisms

Every functor sends isomorphisms to isomorphisms, split monomorphisms to split
monomorphisms, and split epimorphisms to split epimorphisms. In particular, if a group $G$ acts on
an object $X$ of a category, that is, if $X$ is the image of a functor
$BG\to\mathcal{C}$, then each element of $G$ acts by an automorphism of $X$.
:::

:::{prf:proof}
If $gf=1_x$ and $fg=1_y$, then $Fg\,Ff=F(gf)=F(1_x)=1_{Fx}$ and likewise
$Ff\,Fg=1_{Fy}$. If only $rs=1$, the
same computation gives $Fr\,Fs=1$. Every morphism of $BG$ is an isomorphism,
with inverse given by the inverse element.
:::

A functor need not preserve monomorphisms or epimorphisms that are not split.

:::{prf:definition} Faithful, full, and essentially surjective functors
:label: def-full-faithful

A functor $F\colon\mathcal{C}\to\mathcal{D}$ is *full* (respectively,
*faithful*) if each map $\mathcal{C}(x,y)\to\mathcal{D}(Fx,Fy)$ is
surjective (respectively, injective), *fully faithful* if it is both, and
*essentially surjective* if every object of $\mathcal{D}$ is isomorphic
to an object $Fc$. A faithful functor that
is injective on objects is an *embedding*; it identifies $\mathcal{C}$
with a subcategory of $\mathcal{D}$, which is full if the embedding is full. A fully faithful functor reflects
isomorphisms: if $Ff$ is an isomorphism, so is $f$; indeed, an inverse of $Ff$ is $Fh$ for some
$h$, by fullness, and faithfulness gives $hf=1$ and $fh=1$.
:::

:::{prf:example}
:label: ex-concrete-categories

A *concrete category* is a category with a faithful functor to
$\mathbf{Set}$, such as the forgetful functors of
{prf:ref}`ex-functors`. The forgetful
functor from topological spaces to sets is faithful but not full, and it does
not reflect isomorphisms: a continuous bijection need not be a homeomorphism
({prf:ref}`ex-mono-epi-not-iso`).
:::

% history

Functors were defined by Eilenberg and Mac Lane in the note of 1942 on natural isomorphisms
{cite:p}`EilenbergMacLane1942`, at first only for groups and with values in groups. The example
that introduced them was the character group, which is a contravariant functor (§1 of
{cite}`EilenbergMacLane1942`). The paper of 1945 {cite:p}`EilenbergMacLane1945` defined functors
between arbitrary categories, in several variables and covariant or contravariant in each of
them, and used the dual category to turn a contravariant functor into a covariant one (§13 of
{cite}`EilenbergMacLane1945`). It also considered the category whose objects are the pairs of a
space and a subspace, and remarked that the category of spaces with a base point is the one in
which to treat the fundamental group and the homotopy groups as functors (§31 of
{cite}`EilenbergMacLane1945`).

An appendix to that paper called a functor to the category of sets a representation and named it
faithful when it separates the morphisms. It showed that every category has a faithful
representation, given by composition of morphisms, an analogue of the regular representation of
a group (Appendix, pp. 292–294 of {cite}`EilenbergMacLane1945`). Thus every category whose
morphisms with a given codomain form a set is concrete in the sense of
{prf:ref}`ex-concrete-categories`. Fully faithful functors appear under that name in the exposé
of Grothendieck on representable functors (§ A.1 of {cite}`Grothendieck1960`).

Eilenberg and Steenrod (Chapter IV of {cite}`EilenbergSteenrod1952`) stated their axioms for
homology in the language of categories and functors. The text follows Section 1.3 and parts of
Sections 1.5 and 1.6 of the book of Riehl {cite:p}`Riehl2016`.
