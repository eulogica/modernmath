---
description: "Category theory and homological algebra, including functors, the Yoneda lemma, limits, adjunctions, abelian categories, sheaves, and chain complexes."
---

(sec-about-category-theory)=
# Category theory; homological algebra

This area of [ModernMath](#sec-modernmath) is the area 18-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat the fundamentals of
category theory: categories, functors, and natural transformations, the Yoneda
lemma, limits and colimits, adjunctions and monads, additive, abelian, exact,
and quasi-abelian categories, and their non-additive analogues, with their
application to categories of Polish groups, sheaves on a space and on a
site, and chain complexes with their homology. The other areas use its language, such as the categories of modules of
the area [Associative rings and algebras](#sec-about-associative-rings) and the
categories of topological groups of the area
[Topological groups, Lie groups](#sec-about-topological-groups). Permanent
tags assigned in this area begin with D; items that already had a tag keep it.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary codes; the
[tree of ModernMath](https://modernmath.com/msc/18-XX/) shows the area with its
sub-areas and subjects. *18Axx General theory of categories and functors* gives the
definitions of
[categories](#sec-categories), [functors](#sec-functors), and
[natural transformations](#sec-natural-transformations), with examples, duality, isomorphisms,
monomorphisms, and epimorphisms, the passage of natural isomorphisms to limits, and
[equivalences of categories](#sec-equivalences); it proves the [Yoneda lemma](#sec-yoneda) and
treats universal properties, [limits, and colimits](#sec-limits), their
[construction from products and equalisers, their preservation](#sec-constructing-limits), the
commutation of filtered colimits with finite limits of sets, [adjunctions](#sec-adjunctions),
their units and counits, reflective subcategories, and the
[preservation of limits by right adjoints, the general and special adjoint functor theorems](#sec-adjoint-functor-theorems)
with the Stone–Čech compactification. It continues with [pullback squares](#sec-pullback-squares),
[comma and slice categories](#sec-comma-categories), [connected categories and final functors](#sec-final-functors),
[ends, coends, and profunctors](#sec-ends-and-coends), [Kan extensions](#sec-kan-extensions), and
[dense functors and categories of presheaves](#sec-dense-functors). *18Cxx Categories and theories* treats
[monads](#sec-monads), their Eilenberg–Moore and Kleisli categories, and Beck's monadicity
theorem. *18Exx Categorical algebra* treats
[additive and abelian categories](#sec-abelian-categories), Grothendieck categories and their
injective objects, [exact categories](#sec-exact-categories),
[quasi-abelian categories](#sec-quasi-abelian-categories), strict morphisms, exact functors,
thick subcategories, and the left heart, and
[regular, Barr-exact, homological, and semi-abelian categories](#sec-regular-categories) and the
exact completion of a regular category; it then describes the
[left heart of the category of abelian Polish groups](#sec-left-heart-polish) as the category of
abelian groups with a Polish cover and Borel-definable homomorphisms, and the
[exact completion of the category of all Polish groups](#sec-exact-completion-polish) in the
same way. The strand also treats the [localisation of categories](#sec-localisation-of-categories)
 and the [calculus of fractions](#sec-calculus-of-fractions). *18Fxx Categories in geometry and topology* treats
[presheaves and sheaves on a topological space](#sec-sheaves-on-spaces), stalks,
[the associated sheaf, sheaves of abelian groups, and étale spaces](#sec-sheafification),
[Grothendieck topologies and sites](#sec-sites), and
[sheaves on a site, Grothendieck toposes, and Giraud's theorem](#sec-grothendieck-toposes).
*18Gxx Homological algebra in category theory, derived categories and functors* treats
[chain complexes](#sec-chain-complexes), chain homotopies, projective resolutions, and the functors $\mathrm{Tor}$ and
$\mathrm{Ext}$, and [triangulated categories](#sec-triangulated-categories).
*18Mxx Monoidal categories and operads* treats [monoidal categories,
monoidal functors, and coherence](#sec-monoidal-categories). The [homology of groups](#sec-homology-of-groups) and the
[singular homology of spaces](#sec-singular-homology) are treated in the areas of group theory and of algebraic topology.

[](#sec-quasi-abelian-categories) and [](#sec-regular-categories) are applied to categories of
topological groups in [](#sec-left-heart-polish) and [](#sec-exact-completion-polish), and in
[](#sec-categories-abelian-groups), in the area
[Topological groups, Lie groups](#sec-about-topological-groups), which shows that the Hausdorff,
the locally compact, and the Polish abelian groups form quasi-abelian categories that are not
abelian. These pages use the Polish subgroups of the area
[Mathematical logic and foundations](#sec-about-mathematical-logic) ([](#sec-polish-subgroups)).

**Conventions.** Categories need not be small. Size is treated informally: a category is
*small* if its morphisms form a set and *locally small* if its hom-sets are
sets, diagrams are indexed by small categories, and “complete” means having
limits of all small diagrams. The composite of $f\colon X\to Y$ and
$g\colon Y\to Z$ is $gf$ or $g\circ f$; the category of functors
$\mathcal{C}\to\mathcal{D}$ is $\mathcal{D}^{\mathcal{C}}$; a presheaf on
$\mathcal{C}$ is a functor $\mathcal{C}^{\mathrm{op}}\to\mathbf{Set}$. A
functor is *left exact* if it preserves finite limits, except that for
functors between quasi-abelian categories [](#sec-quasi-abelian-categories)
and the pages on topological groups use
“left exact” and “right exact” as in {prf:ref}`def-exact-functors`; for
additive functors between abelian categories the two meanings agree. An
*exact category* without qualification is an additive category with an exact structure ({prf:ref}`def-exact-structure`); the regular categories in which every
equivalence relation is effective are called
Barr-exact ({prf:ref}`def-barr-exact-category`), and a *semi-abelian* category
is as in {prf:ref}`def-homological-category`. Sheaves are sheaves of sets unless
stated otherwise, and the sites of [](#sec-grothendieck-toposes) have small
underlying categories. In [](#sec-left-heart-polish) and
[](#sec-exact-completion-polish), the morphisms of categories of topological
groups are the continuous homomorphisms, and a Polish subgroup is as in
{prf:ref}`def-cc-polish-subgroup`.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Categories, functors, and natural transformations were introduced by Eilenberg and Mac Lane, for
groups in a note of 1942 {cite:p}`EilenbergMacLane1942` and in general in a paper of 1945
{cite:p}`EilenbergMacLane1945`. Eilenberg and Steenrod {cite:p}`EilenbergSteenrod1952` stated
the axioms of homology in this language. Kan {cite:p}`Kan1958` introduced adjoint functors and
defined the limits of functors on small categories. The categories of algebras of a monad were
found by Eilenberg and Moore {cite:p}`EilenbergMoore1965`.

Projective resolutions and derived functors appeared in the book of Cartan and Eilenberg of 1956
(Section 3.3 of {cite}`Weibel1999`). Buchsbaum {cite:p}`Buchsbaum1955` and Grothendieck {cite:p}`Grothendieck1957` gave the axioms of
abelian categories, so that homological algebra applied to sheaves as well as to modules. Weaker
axioms followed. Raikov {cite:p}`Raikov1969` described the categories that Schneiders
{cite:p}`Schneiders1999` later called quasi-abelian, Barr {cite:p}`Barr1971` studied regular and
exact categories without additivity, and Quillen {cite:p}`Quillen1973` defined exact categories
for algebraic $K$-theory.

Sheaves on a space go back to Leray {cite:p}`Leray1946`. Grothendieck extended them to
categories with a topology, for the needs of algebraic geometry, and the theory of sites and
toposes was written down in the seminar SGA 4 of 1963–64 {cite:p}`ArtinGrothendieckVerdier1972`.
The left heart of the abelian Polish groups was described by Lupini {cite:p}`Lupini2024Heart`,
and the exact completion of all Polish groups in a preprint of Lupini
{cite:p}`LupiniExactCompletion2026` that has not been refereed.

The pages on general category theory follow mainly the book of Riehl {cite:p}`Riehl2016` and, from
pullback squares to categories of presheaves, also those of Mac Lane {cite:p}`MacLane1998` and of
Kashiwara and Schapira {cite:p}`KashiwaraSchapira2006`. Those on categorical algebra and sheaves
often follow the books of Borceux ({cite}`Borceux1994Vol2`;
{cite}`Borceux1994Vol3`). The informal treatment of size is that of Riehl (Remark 1.1.5 of
{cite}`Riehl2016`); the seminar SGA 4 uses universes (Exposé I of
{cite}`ArtinGrothendieckVerdier1972`). Semi-abelian categories are those of the book of Borceux
and Bourn {cite:p}`BorceuxBourn2004`. The meaning of left and right exact for functors between
quasi-abelian categories is taken from Lupini {cite:p}`Lupini2024Heart`, where Polish subgroups
are called Polishable. The condition that the underlying category of a site is small is that of
Kashiwara and Schapira (Definition 17.2.1 of {cite}`KashiwaraSchapira2006`).
