---
description: "Grothendieck toposes as categories of sheaves on sites, the associated sheaf functor, Giraud's theorem and Grothendieck abelian categories."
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
covering sieves of $X$ ordered by reverse inclusion, and $aF$ is $L(LF)$
(Exposé II, 3.0.5, Théorème 3.4 and
Définition 3.5 of {cite}`ArtinGrothendieckVerdier1972`; Theorem 3.3.12 of {cite}`Borceux1994Vol3`). A presheaf $F$ is a sheaf if and only if
the morphism $F\to aF$ is an isomorphism, and it is separated if and only if
this morphism is a monomorphism (Theorem 17.4.7 and
Corollary 17.4.8 of {cite}`KashiwaraSchapira2006`). For the site of open sets of a
space, this is the associated sheaf of {prf:ref}`thm-sheafification-space`.
:::

:::{prf:definition} Grothendieck topos
:label: def-grothendieck-topos

A *Grothendieck topos* is a category equivalent to the category of
sheaves of sets on a site whose underlying category is small
(Exposé IV, Définition 1.1 of {cite}`ArtinGrothendieckVerdier1972`; Definition 3.4.1 of {cite}`Borceux1994Vol3`). Equivalently, it is a category
equivalent to a reflective full subcategory of a category of presheaves on a
small category whose reflector preserves finite limits
(Corollary 3.5.5 of {cite}`Borceux1994Vol3`; p. 222 of {cite}`Riehl2016`). The
categories of presheaves on a small category and of sheaves on a topological
space are Grothendieck toposes (Examples 3.4.2 of {cite}`Borceux1994Vol3`).
:::

:::{prf:proposition}
:label: prop-topos-properties

A Grothendieck topos is complete and cocomplete; colimits in it are
universal, that is, stable under pullback; finite limits commute with
filtered colimits; coproducts are disjoint; every monomorphism and every
epimorphism is regular, and a morphism that is monic and epic is an
isomorphism; it is a regular category in which equivalence relations are
effective, so it is exact in the sense of Barr
({prf:ref}`def-barr-exact-category`); and it is locally presentable
(Propositions 3.4.3–3.4.5 and 3.4.10–3.4.16 of {cite}`Borceux1994Vol3`). In the
category of sheaves, limits are computed as in presheaves, and colimits by
applying the associated sheaf functor to the colimits of presheaves
(proof of Proposition 3.4.3 of {cite}`Borceux1994Vol3`).
:::

:::{prf:theorem} Giraud's theorem
:label: thm-giraud

Let $\mathcal{E}$ be a locally small category. Then $\mathcal{E}$ is a
Grothendieck topos if and only if it has finite limits; it has all small coproducts, and they are disjoint and
universal; every equivalence relation in it has a universal coequaliser and is
effective; every epimorphism in it is a coequaliser; and it has a set of
generators (Theorem 3.6.1 of {cite}`Borceux1994Vol3`; Theorem E.4.1 of {cite}`Riehl2016`).
In SGA 4 the theorem is stated, with the conditions in an equivalent form and
with further equivalent conditions, and attributed to Giraud
(Exposé IV, 1.1.2 and Théorème 1.2 of {cite}`ArtinGrothendieckVerdier1972`);
Riehl notes that it first appeared in print there (p. 222 of {cite}`Riehl2016`). Every Grothendieck topos is
moreover equivalent to the category of sheaves on a site whose underlying
category has finite limits (Corollary 3.6.2 of {cite}`Borceux1994Vol3`).
:::

:::{prf:theorem}
:label: thm-abelian-sheaves-site

Let $X$ be a site with small underlying category, $k$ a commutative ring and
$\mathcal{R}$ a sheaf of $k$-algebras on $X$. The sheaves of
$\mathcal{R}$-modules form an abelian category; the associated sheaf functor
from presheaves of $\mathcal{R}$-modules to sheaves of $\mathcal{R}$-modules
is exact; limits of sheaves of modules are computed in presheaves, and
colimits by applying the associated sheaf functor; and the category is a
Grothendieck category (Theorem 18.1.6 of {cite}`KashiwaraSchapira2006`), so it has
enough injectives ({prf:ref}`thm-grothendieck-injectives`). In particular,
for $k=\mathbb{Z}$ and the constant sheaf of rings $\mathbb{Z}_X$, whose
modules are the sheaves of abelian groups, as Kashiwara and Schapira note for
spaces ((2.2.3) of {cite}`KashiwaraSchapira1990`), the sheaves of abelian groups on
a site form a Grothendieck abelian category with enough injectives. Borceux obtains that the sheaves of modules over a ring on a site
form an abelian category from the fact that they form a localisation of the
abelian category of presheaves of modules (Examples 1.4.6 of {cite}`Borceux1994Vol2`).
:::

:::{prf:definition} Geometric morphism
:label: def-geometric-morphism

A *geometric morphism* $\phi\colon\mathcal{A}\to\mathcal{B}$ between
categories with finite limits is a pair of functors $\phi^*\colon\mathcal{B}
\to\mathcal{A}$ and $\phi_*\colon\mathcal{A}\to\mathcal{B}$ such that $\phi^*$
is left adjoint to $\phi_*$ and preserves finite limits
(Definition 2.12.1 of {cite}`Borceux1994Vol3`).
:::

:::{prf:proposition} Geometric morphisms of locales and of spaces
:label: prop-geometric-morphisms

For locales $\Omega$ and
$\mathcal{M}$, the morphisms of locales $\Omega\to\mathcal{M}$ correspond to the
isomorphism classes of geometric morphisms between their toposes of sheaves,
and the points of a locale to the isomorphism classes of geometric morphisms
from $\mathbf{Set}$ to its topos of sheaves
(Theorem 2.12.2 and Corollary 2.12.3 of {cite}`Borceux1994Vol3`). For sheaves of
abelian groups on spaces, the inverse and direct images of a continuous map
({prf:ref}`def-direct-inverse-image`) form such an adjoint pair, with an
exact left adjoint ({prf:ref}`prop-direct-inverse-image`).
:::
