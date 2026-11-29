(sec-about-ct)=
# Category theory

This part of [ModernMath](#sec-modernmath) treats the
fundamentals of category theory: categories, functors and natural
transformations, the Yoneda lemma, limits and colimits, adjunctions and
monads, additive, abelian, exact and quasi-abelian categories and their
non-additive analogues, and sheaves on a space and on a site. It comes first
among the parts, and the others use its language, such as the categories of
modules of the part on noncommutative algebra and the categories of
topological groups of the part on topological algebra. Its permanent tags
begin with 6.

Its entries form five strands, which the map on the
[front page](#sec-modernmath) shows. *Categories, functors and natural
transformations* gives the definitions of [categories](#sec-categories),
[functors](#sec-functors) and [natural transformations](#sec-natural-transformations),
with examples, duality, isomorphisms, monomorphisms and epimorphisms, the
origin of the subject in the work of Eilenberg and Mac Lane on natural
isomorphisms, and [equivalences of categories](#sec-equivalences).
*Representability and limits* proves the
[Yoneda lemma](#sec-yoneda) and treats universal properties,
[limits and colimits](#sec-limits), their
[construction from products and equalisers, their preservation](#sec-constructing-limits),
and the commutation of filtered colimits with finite limits of sets.
*Adjunctions and monads* treats [adjunctions](#sec-adjunctions), their
units and counits, reflective subcategories, the
[preservation of limits by right adjoints, the general and special adjoint functor theorems](#sec-adjoint-functor-theorems)
with the Stone–Čech compactification, [monads](#sec-monads), their
Eilenberg–Moore and Kleisli categories and Beck's monadicity theorem.
*Additive and exact categories* treats
[additive and abelian categories](#sec-abelian-categories), Grothendieck's
axioms and his theorem on injective objects,
[exact categories in the sense of Quillen](#sec-exact-categories),
[quasi-abelian categories](#sec-quasi-abelian-categories), strict morphisms,
exact functors, thick subcategories and the left heart, and
[regular, Barr-exact, homological and semi-abelian categories](#sec-regular-categories)
and the exact completion of a regular category. *Sheaves* treats
[presheaves and sheaves on a topological space](#sec-sheaves-on-spaces), stalks,
[the associated sheaf, sheaves of abelian groups and étale spaces](#sec-sheafification),
[Grothendieck topologies and sites](#sec-sites),
[sheaves on a site, Grothendieck toposes and Giraud's theorem](#sec-grothendieck-toposes).

[](#sec-quasi-abelian-categories) and [](#sec-regular-categories)
were first written for the part on topological algebra and moved here; that
part applies them to
[categories of topological groups](#sec-categories-abelian-groups).

**Conventions.** Categories need not be small. Following
Remark 1.1.5 of {cite}`Riehl2016` and the universes of
Exposé I of {cite}`ArtinGrothendieckVerdier1972`, size is treated informally:
a category is *small* if its morphisms form a set and *locally
small* if its hom-sets are sets, diagrams are indexed by small categories, and
“complete” means having limits of all small diagrams. The composite of
$f\colon X\to Y$ and $g\colon Y\to Z$ is $gf$ or $g\circ f$; the category of
functors $\mathcal{C}\to\mathcal{D}$ is $\mathcal{D}^{\mathcal{C}}$; a
presheaf on $\mathcal{C}$ is a functor $\mathcal{C}^{\mathrm{op}}\to
\mathbf{Set}$. A functor is *left exact* if it preserves finite limits,
except that for functors between quasi-abelian categories
[](#sec-quasi-abelian-categories) and the entries on topological
groups follow {cite}`Lupini2024Heart` and use “left exact” and “right
exact” as in {prf:ref}`def-exact-functors`; for additive functors
between abelian categories the two meanings agree. An *exact category*
without qualification is an exact category in the sense of Quillen
({prf:ref}`def-exact-structure`); the regular categories in which
every equivalence relation is effective are called exact in the sense of
Barr, or Barr-exact ({prf:ref}`def-barr-exact-category`), and a
*semi-abelian* category is one in the sense of Borceux and Bourn
({prf:ref}`def-homological-category`). Sheaves are sheaves of sets
unless stated otherwise, and the sites of [](#sec-grothendieck-toposes)
have small underlying categories, as in Definition 17.2.1 of {cite}`KashiwaraSchapira2006`.

**Status of the seed entries.** The seed entries were drafted with the
help of an AI assistant from the full texts of the cited books, papers and
preprint, in the editor's reference library. Every statement and attribution
was checked against the full text of the work cited for it, with the locator
given there; attributions to authors whose works are not cited directly are
those of the cited works, and say so. The proofs follow the cited sources,
or are short verifications of statements that the sources leave as exercises.
Riehl's book was read in the author's electronic version of the Dover
edition, SGA 4 in the re-typeset edition of its three volumes, which keeps the
original numbering, and Grothendieck's Tôhoku paper in the original French.
[](#sec-quasi-abelian-categories) and [](#sec-regular-categories)
were written, and checked, for the part on topological algebra; they keep
their labels, and some of their statements were restated or extended, with
further sources, when they moved here. The statements of
[](#sec-regular-categories) that cite only the editor's
preprint {cite}`LupiniExactCompletion2026`, read in its version 1, rest on a
work that has not been refereed. The entries have not yet been reviewed by
the editor or by experts.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
