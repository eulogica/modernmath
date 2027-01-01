---
description: "Category theory and homological algebra, including functors, the Yoneda lemma, limits, adjunctions, abelian categories, sheaves, and chain complexes."
---

(sec-about-category-theory)=
# Category theory; homological algebra

This area of [ModernMath](#sec-modernmath) is the area 18-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/18-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with D; items that already had a tag
keep it.

* [18Axx General theory of categories and functors](https://modernmath.com/msc/18Axx/):
  categories, functors, natural transformations, equivalences, representable functors
  and the Yoneda lemma, limits and colimits, pullback squares, adjunctions, the adjoint
  functor theorems, comma categories, final functors, ends and coends, Kan extensions,
  exact squares, dense functors, special epimorphisms, images, subobjects, conservative functors,
  separating families, the Karoubi envelope, quotient categories, lifting properties
  with weak factorisation systems, filtered and sifted colimits, the Mittag-Leffler
  condition, flat functors, ind-objects, joins of categories, and category algebras.
* [18Bxx Special categories](https://modernmath.com/msc/18Bxx/): subgroupoids and the
  core of a category, free groupoids, distributive, extensive, and adhesive categories,
  subobject classifiers, elementary toposes, and the category of small categories.
* [18Cxx Categories and theories](https://modernmath.com/msc/18Cxx/): monads and their
  algebras, presentable objects, locally presentable and accessible categories, algebras of
  an endofunctor, and monoids, commutative monoids, group objects, and ring objects in a
  category.
* [18Dxx Categorical structures](https://modernmath.com/msc/18Dxx/): exponentiable
  morphisms, locally Cartesian closed categories, closed monoidal categories, exponential
  ideals, enriched categories and their functor categories, actions of monoidal categories,
  fibred categories, and the Grothendieck construction.
* [18Exx Categorical algebra](https://modernmath.com/msc/18Exx/): additive and abelian
  categories, short complexes and the snake lemma, exact and quasi-abelian categories, regular and Barr-exact categories, the
  left heart of abelian Polish groups, the exact completion of the category of Polish
  groups, localisation with the calculus of fractions, Bousfield localisation, derived
  functors as Kan extensions, derivability structures, linear categories, the centre of a
  category, matrices of morphisms, additive envelopes, Freyd categories, constructions of abelian categories,
  pseudo-elements, simple objects, exact colimits, Grothendieck categories, the
  Gabriel–Popescu theorem, quotients by Serre classes, preradicals, and torsion theories.
* [18Fxx Categories in geometry and topology](https://modernmath.com/msc/18Fxx/):
  presheaves and sheaves on a space, sheafification, Grothendieck topologies and sites,
  and Grothendieck toposes.
* [18Gxx Homological algebra in category theory, derived categories and functors](https://modernmath.com/msc/18Gxx/):
  chain complexes and their homology, complexes in an abelian category and the long exact
  cohomology sequence, the normalised chain complexes of simplicial objects, the Dold–Kan
  correspondence, the homotopy category of complexes with its mapping cones,
  complexes of morphisms, truncations, triangulated categories with their functors,
  subcategories, and quotients, homological functors, t-structures with their hearts, derived
  categories, derived functors, Ext groups, tensor products of complexes, spectral sequences,
  projective and injective objects, left derived functors, and homological dimension.
* [18Mxx Monoidal categories and operads](https://modernmath.com/msc/18Mxx/): monoidal
  categories, their adjunctions, localisations, and duals, braided, symmetric, and Cartesian monoidal
  categories, the Drinfeld centre, additive monoidal categories, graded objects, Day
  convolution, the monoidal category of morphisms, Hopf monoids, and Markov categories.
* [18Nxx Higher categories and homotopical algebra](https://modernmath.com/msc/18Nxx/):
  2-categories, bicategories with their pseudofunctors, adjunctions, and coherence theorem,
  spans and profunctors, weak $n$-categories, model categories, their homotopy categories,
  Reedy categories, simplicial sets, simplicial categories, quasicategories, localizations,
  $(\infty,1)$-categories, and $\infty$-operads.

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
