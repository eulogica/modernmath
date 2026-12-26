---
description: "Grothendieck toposes as categories of sheaves on sites, the associated sheaf functor, Giraud's theorem, and Grothendieck abelian categories."
---

(sec-grothendieck-toposes)=
# Sheaves on a site and Grothendieck toposes

On every site the inclusion of sheaves in presheaves has a left adjoint that
preserves finite limits, the associated sheaf functor. The categories of
sheaves on sites are the Grothendieck toposes; they share the exactness
properties of the category of sets, and Giraud's theorem characterises them
by these properties among all categories. Sheaves of abelian groups or of
modules on a site form Grothendieck abelian categories, with enough
injectives.

:::{prf:theorem} Associated sheaf functor
:label: thm-associated-sheaf

Let $(\mathcal{C},J)$ be a site. The inclusion of the category of sheaves in
the category of presheaves on $\mathcal{C}$ has a left adjoint $a$, the
*associated sheaf functor*, which preserves finite limits. Explicitly,
there is a functor $L$ on presheaves with
$LF(X)=\mathrm{colim}_{R\in J(X)}\mathrm{Hom}(R,F)$, the colimit over the
covering sieves of $X$ ordered by reverse inclusion, and $aF$ is $L(LF)$. A presheaf $F$ is a sheaf if and only if
the morphism $F\to aF$ is an isomorphism, and it is separated if and only if
this morphism is a monomorphism. For the site of open sets of a
space, this is the associated sheaf of {prf:ref}`thm-sheafification-space`.
:::

:::{prf:definition} Grothendieck topos
:label: def-grothendieck-topos

A *Grothendieck topos* is a category equivalent to the category of
sheaves of sets on a site whose underlying category is small. Equivalently, it is a category
equivalent to a reflective full subcategory of a category of presheaves on a
small category whose reflector preserves finite limits. The
categories of presheaves on a small category and of sheaves on a topological
space are Grothendieck toposes.
:::

:::{prf:proposition}
:label: prop-topos-properties

A Grothendieck topos is complete and cocomplete; colimits in it are
universal, that is, stable under pullback; finite limits commute with
filtered colimits; coproducts are disjoint; every monomorphism and every
epimorphism is regular, and a morphism that is monic and epic is an
isomorphism; it is a regular category in which equivalence relations are
effective, so it is Barr-exact
({prf:ref}`def-barr-exact-category`); and it is locally presentable. In the
category of sheaves, limits are computed as in presheaves, and colimits by
applying the associated sheaf functor to the colimits of presheaves.
:::

:::{prf:theorem} Giraud's theorem
:label: thm-giraud

Let $\mathcal{E}$ be a locally small category. Then $\mathcal{E}$ is a
Grothendieck topos if and only if it has finite limits; it has all small coproducts, and they are disjoint and
universal; every equivalence relation in it has a universal coequaliser and is
effective; every epimorphism in it is a coequaliser; and it has a set of
generators. Every Grothendieck topos is
moreover equivalent to the category of sheaves on a site whose underlying
category has finite limits.
:::

:::{prf:theorem}
:label: thm-abelian-sheaves-site

Let $X$ be a site with small underlying category, $k$ a commutative ring, and
$\mathcal{R}$ a sheaf of $k$-algebras on $X$. The sheaves of
$\mathcal{R}$-modules form an abelian category; the associated sheaf functor
from presheaves of $\mathcal{R}$-modules to sheaves of $\mathcal{R}$-modules
is exact; limits of sheaves of modules are computed in presheaves, and
colimits by applying the associated sheaf functor; and the category is a
Grothendieck category, so it has
enough injectives ({prf:ref}`thm-grothendieck-injectives`). In particular,
for $k=\mathbb{Z}$ and the constant sheaf of rings $\mathbb{Z}_X$, whose
modules are the sheaves of abelian groups, the sheaves of abelian groups on
a site form a Grothendieck abelian category with enough injectives. That the sheaves of modules over a ring on a site
form an abelian category also follows from the fact that they form a localisation of the
abelian category of presheaves of modules.
:::

:::{prf:definition} Geometric morphism
:label: def-geometric-morphism

A *geometric morphism* $\phi\colon\mathcal{A}\to\mathcal{B}$ between
categories with finite limits is a pair of functors $\phi^*\colon\mathcal{B}
\to\mathcal{A}$ and $\phi_*\colon\mathcal{A}\to\mathcal{B}$ such that $\phi^*$
is left adjoint to $\phi_*$ and preserves finite limits.
:::

:::{prf:proposition} Geometric morphisms of locales and of spaces
:label: prop-geometric-morphisms

For locales $\Omega$ and
$\mathcal{M}$, the morphisms of locales $\Omega\to\mathcal{M}$ correspond to the
isomorphism classes of geometric morphisms between their toposes of sheaves,
and the points of a locale to the isomorphism classes of geometric morphisms
from $\mathbf{Set}$ to its topos of sheaves. For sheaves of
abelian groups on spaces, the inverse and direct images of a continuous map
({prf:ref}`def-direct-inverse-image`) form such an adjoint pair, with an
exact left adjoint ({prf:ref}`prop-direct-inverse-image`).
:::

% history

The associated sheaf on a site was constructed in the seminar of Artin (Theorem 2.1.1 of
{cite}`Artin1962`) of 1962. Giraud (Théorème 1.5 of {cite}`Giraud1964`) stated that the
associated sheaf functor preserves finite limits, built it by applying the functor $L$ of
{prf:ref}`thm-associated-sheaf` twice, and deduced that the sheaves of abelian groups on a site
have enough injectives.

Toposes were developed in the seminar SGA 4, held by Grothendieck in 1963–64 with Artin, Giraud,
Verdier, and others and published in enlarged form in 1972. The theorem of Giraud was among its
results. It showed that the categories of sheaves matter more than the sites that define them,
and the name topos was given to the categories that satisfy its conditions (Introduction of
{cite}`Johnstone1977`). The exposé of Grothendieck and Verdier attributes the theorem to Giraud
and gives it with further equivalent conditions (Exposé IV, Théorème 1.2 of
{cite}`ArtinGrothendieckVerdier1972`). According to Riehl (p. 222 of {cite}`Riehl2016`) it first
appeared in print there; a proof by means of exact categories is in an appendix of a paper of
Barr {cite:p}`Barr1971` published in 1971.

The pairs of adjoint functors in {prf:ref}`def-geometric-morphism` are called morphisms of
toposes in the book of Giraud (Chapter 0, 3.4.2 of {cite}`Giraud1971`), and geometric morphisms
by Barr and Wells (Section 2.2 of {cite}`BarrWells1985`). Locally presentable categories are due
to Gabriel and Ulmer {cite:p}`GabrielUlmer1971`. Around 1970 Lawvere {cite:p}`Lawvere1971` and
Tierney found elementary axioms for toposes, which define a wider class of categories.

The text follows Borceux {cite:p}`Borceux1994Vol3`, with the seminar
{cite:p}`ArtinGrothendieckVerdier1972` for the associated sheaf functor and Riehl
{cite:p}`Riehl2016` for the statement of the theorem of Giraud. Sheaves of modules are treated
as in Kashiwara and Schapira {cite:p}`KashiwaraSchapira2006`. The remark that sheaves of abelian
groups are modules over a constant sheaf of rings is made for spaces in their earlier book
{cite:p}`KashiwaraSchapira1990`, and the argument by localisation is that of Borceux
{cite:p}`Borceux1994Vol2`.
