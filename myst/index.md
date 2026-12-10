---
description: A living encyclopaedia of modern mathematics, with linked definitions, theorems, proofs and a subject index based on the Mathematics Subject Classification.
thumbnail: ../images/modernmath/art/social-card.jpg
---

(sec-modernmath)=
# ModernMath

```{image} ../images/modernmath/art/hero-light.jpg
:alt: The emblem of ModernMath: a navy serif M entwined with a green leafy stem, in a network of blue and green nodes.
:class: mm-hero mm-hero-light
```

```{image} ../images/modernmath/art/hero-dark.jpg
:alt: The emblem of ModernMath: a navy serif M around a green leafy tree, on a dark blue ground.
:class: mm-hero mm-hero-dark
```

*A living, hypertextual encyclopaedia of modern mathematics. Editor:
[LogicArtificialis](https://logicartificialis.org).*

```{image} ../images/logicartificialis/monogram.jpg
:alt: The LogicArtificialis monogram: navy LA initials with a gold turnstile, above the wordmark LogicArtificialis.
:width: 150px
:class: la-monogram la-monogram-light
```

```{image} ../images/logicartificialis/monogram-dark.png
:alt: The LogicArtificialis monogram: light LA initials with a gold turnstile, above the wordmark LogicArtificialis.
:width: 150px
:class: la-monogram la-monogram-dark
```

% search-of-modernmath

ModernMath is a reference work on modern mathematics, made of linked entries.
They are arranged in the tree of the Mathematics Subject Classification: each
area covers one field, and each entry one topic within it: its
definitions and results, with the works they come from and, where the entry
gives them, their proofs. Every statement records the statements it depends
on, so that a result can be traced back through the entries to the
definitions it rests on. ModernMath is meant to grow: entries are added and
revised over time, and entries in further areas are in preparation.

The [Zenodo paper catalogue](https://modern-math.logicorgi.chatgpt.site/catalog) lists ModernMath papers and links to the latest available versions, source files, and supplementary material.

% explore-modernmath

## How to read ModernMath

ModernMath has two versions with the same entries. On this site, hovering over
a reference to a definition or theorem shows a preview of it. In the
[LaTeX version](https://modernmath.com/latex/), every definition, theorem and
remark has a permanent *tag*, a four-character identifier that never changes
and is never reused, even when the item moves, is renumbered or is reworded;
cite results by tag, not by number. Its navigation menu leads to the
dependency graph of ModernMath, to the list of all tags and to a
[PDF](https://modernmath.com/latex/modernmath.pdf) of the whole work. On both
sites, each statement is followed by links to what it uses, to what uses it,
to its tag and to its proof tree. The
[search of ModernMath](https://modernmath.com/search/), also in a box or the
menu of every page, finds statements by title, tag, label, number or the words of
their text and proofs, entries, areas and classes of MSC2020, and links each result
to every view that shows it;
on this site, Ctrl K or Command K also searches the words of the pages.

Every theorem, proposition, lemma and corollary carries a flag that says what
evidence there is for it: *certified* (full green), when a proof assistant
certifies it, because a declaration of a formal library such as Lean's Mathlib
proves it and the library's proofs are checked by machine; *published* (light
green), when it has appeared in a journal or a book but is not certified; and
*only in preprints* (orange), when it has so far appeared only in preprints or
manuscripts. The flag is shown next to each statement, on its tag page, in the
proof trees and in the maps; [the flags of the results](https://modernmath.com/latex/status.html)
explains how they are read off the sources and counts them area by area.

The lists of what each statement uses make up one directed graph, the
*dependency graph* of ModernMath: an arrow runs from one statement to another
when the second, in its statement or in its proof, uses the first. No
statement rests on itself, even through other statements, so the graph has no
cycles and is drawn in layers, each statement above what it rests on; the
drawings leave out the arrows implied by others. The *proof tree* of a
statement is the part of this graph that lies below it: the statement and
everything it rests on, directly or through other statements, in whatever area,
together with the results of other works that these statements and their
proofs cite with a precise locator. Around a statement, the dependency graph
shows both what it rests on and what rests on it; the proof tree shows only what
lies below the statement, but all of it, across the areas and out to the works
cited. A proof tree need not be a tree: a statement reached along two paths is
drawn once, and the two branches meet there.

The [dependency graph of each area](https://modernmath.com/depgraph/) has
three views: the entries of the area, one entry, and one statement with what it
rests on, what rests on it, or both, to a chosen depth. It tells the uses in a
statement apart from the uses in its proof, and groups by area what the area
takes from other areas; opened at a statement and followed down to every depth,
it shows the part of the statement's proof tree that is reached without leaving
the area. Each entry shows its own graph, folded under its title, and each
statement links to its place in the graph of its area. The
[interactive proof tree](https://modernmath.com/proof-tree/) draws the
dependency graph of the whole encyclopaedia, with the results of other works
that its statements cite with a precise locator, and with the main results, the
theorems that no other statement uses, at the top; selecting a statement shows
it with its proof and marks what it rests on and what rests on it, and “Show
what it rests on” keeps only its proof tree. The tag page of a statement draws
its proof tree when it is small enough to be read there, and the
[proof trees of the main results](https://modernmath.com/proof-tree/main/) are
collected on one page.

The [atlas](https://modernmath.com/atlas/) draws every statement
on one map, each area in a sector of its own: what is formalised lies at the
centre, and everything else farther out the more of what it rests on remains
to be formalised. Each entry, each statement and each class of MSC2020 that
holds entries links to its place in the atlas. The map
below shows the areas of ModernMath, with the sub-areas of each and the areas
it rests on; selecting an area shows its entries by sub-area, with the entries
each one rests on, and selecting a sub-area shows a map of its results.

## The areas

The entries of ModernMath lie in eleven areas of MSC2020, which come in the
order of MSC2020. Each area opens with an introduction that describes its
entries, fixes its conventions and states how its entries were written and
checked.

[Mathematical logic and foundations](#sec-about-mathematical-logic) holds the
entries on descriptive set theory, which measures how hard it is to describe a
set or to classify a family of objects. They start from the actions of Polish
groups, standard Borel spaces and analytic sets, rank sets by the Borel
hierarchy and compare them by Wadge reducibility. They then compare
classification problems by Borel reducibility of the equivalence relations
that define them, most of which are orbit equivalence relations of Polish
group actions: the Silver and Glimm–Effros dichotomies, countable Borel
equivalence relations, the way the classes of Polish groups are reflected in
their orbit equivalence relations, classification by countable structures,
turbulence and a scale of benchmark relations. The last entries determine
which Borel classes Polish subgroups (the subgroups usually called
Polishable) and operator ranges can have; the proofs follow, reproduced from
the manuscript in which these results appear.

[Order, lattices, ordered algebraic structures](#sec-about-order) treats
groups and rings with an order compatible with their operations: partially
ordered, bi-ordered and lattice-ordered groups, with Hölder's theorem on
Archimedean groups and Hahn's embedding theorem, and ordered and
lattice-ordered rings.

[Field theory and polynomials](#sec-about-field-theory) treats fields with an
order or a topology: ordered fields, real closed fields, and topological
fields, with absolute values and their completions.

[Associative rings and algebras](#sec-about-associative-rings) studies rings
whose multiplication need not be commutative, and their modules. It develops
the structure of semisimple rings, from Schur's lemma to the Wedderburn–Artin
theorem; the Jacobson radical, with Nakayama's lemma, the Hopkins–Levitzki
theorem, Maschke's theorem on group rings, primitive rings and the Jacobson
density theorem; division rings and central simple algebras, with the theorems
of Wedderburn and Frobenius, the double centraliser and Skolem–Noether
theorems and the Brauer group; rings of fractions, with Ore localisation and
Goldie's theorem; and von Neumann regular rings, with von Neumann's
coordinatisation of complemented modular lattices and unit-regular rings. It
also treats the zero divisors of group rings, topological rings and modules,
and two generalisations of rings: near-rings, such as the near-rings of maps
on a group, and semirings, such as the tropical semiring.

[Category theory; homological algebra](#sec-about-category-theory) is the
language of morphisms, functors and universal properties in which the other
areas are written. It treats categories, functors and natural
transformations, from their origin in the work of Eilenberg and Mac Lane, and
equivalences of categories; the Yoneda lemma, limits and colimits and their
construction; adjunctions, the adjoint functor theorems, monads and Beck's
monadicity theorem; additive, abelian, exact and quasi-abelian categories,
with Grothendieck's axioms, the left heart and the regular, Barr-exact and
homological categories, and their application to Polish groups: the left
heart of the category of abelian Polish groups is the category of abelian
groups with a Polish cover and Borel-definable homomorphisms, and the exact
completion of the category of all Polish groups has the same description; and
sheaves on a space and on a site, Grothendieck toposes and Giraud's theorem.

[Group theory and generalizations](#sec-about-group-theory) treats
automorphism groups of countable structures, profinite groups, and one-sided
orders on groups: the criteria for their existence, their realisation by
actions on the real line, Conradian orders and spaces of orders. It also
measures the classification of finitely generated groups and of countable
abelian groups by Borel reducibility.

[Topological groups, Lie groups](#sec-about-topological-groups) studies groups
with a topology in which their operations are continuous. It treats
topological groups in general (neighbourhoods of the identity, subgroups,
quotients and products, separation, where every $T_0$ group is completely
regular, and connected components), with their left, right, two-sided and
Roelcke uniformities and their Raikov and Weil completions; Polish groups, the
topological groups whose topology is separable and completely metrizable, such
as the permutation group of a countable set, the isometry group of a complete
separable metric space, the homeomorphism group of a compact metrizable space
and the unitary group of a separable Hilbert space, with their general theory
(invariant metrics, subgroups and quotients, universal Polish groups) and
their main classes (non-Archimedean, TSI, CLI and abelian groups); locally
compact groups, with the open mapping theorem, Haar measure, van Dantzig's
theorem and Pontryagin duality; and categories of topological groups: the
Hausdorff, locally compact and Polish abelian groups form quasi-abelian
categories that are not abelian; and topological groupoids and their
continuous cohomology, with the cohomological length of groupoids, which
compares real, bounded real and circle coefficients.

[Functions of a complex variable](#sec-about-complex-variable) treats the
classification of Riemann surfaces up to conformal equivalence: by a theorem of
Hjorth and Kechris it is Borel bireducible with the universal countable Borel
equivalence relation.

[Dynamical systems and ergodic theory](#sec-about-dynamical-systems) holds the
entries on the classification of measure-preserving actions, and on topological
dynamics, which studies continuous actions of topological groups on compact
spaces. They centre on the universal minimal
flow of a topological group, the minimal flow that maps onto every other: its
construction from the greatest ambit; the extremely amenable groups, whose
universal minimal flow is a point, and their sources in concentration of
measure and, through the Kechris–Pestov–Todorcevic correspondence, in
structural Ramsey theory; and the computation of universal minimal flows for
homeomorphism groups, automorphism groups of countable structures, and groups
from analysis and operator algebras. A last entry measures topological conjugacy
of subshifts by Borel reducibility.

[Functional analysis](#sec-about-functional-analysis) treats Banach spaces,
the complete normed spaces, and C\*-algebras. For Banach spaces it treats the
basic theory (bounded operators, the classical sequence and function spaces,
Hilbert spaces), the Hahn–Banach theorem, the uniform boundedness principle and
the open mapping theorem, duality, weak and weak\* topologies, reflexivity,
separability and the Krein–Milman theorem; Schauder bases, unconditional
bases and the James space, the classical spaces $c_0$ and $\ell^p$, and the
subspace structure of general Banach spaces, from Rosenthal's $\ell^1$ theorem
to Tsirelson's space and Gowers's dichotomy; and classes of Banach spaces:
uniformly convex and superreflexive spaces, weakly compactly generated and
weakly Lindelöf determined spaces, Asplund spaces and the Radon–Nikodým
property, and the standard Borel space of separable Banach spaces, in which
isomorphism is a complete analytic equivalence relation. C\*-algebras are
Banach algebras with an involution that satisfies the C\*-identity
$\|a^*a\|=\|a\|^2$; by the Gelfand–Naimark theorem they are, up to
isomorphism, the norm-closed self-adjoint algebras of operators on Hilbert
spaces. The area develops their basic theory, from Banach algebras, the
spectrum and the functional calculus to positivity and ideals;
representations, with von Neumann algebras, states, the
Gelfand–Naimark–Segal construction and compact operators; and the main
constructions and examples: AF algebras, multiplier algebras and extensions,
completely positive maps, tensor products and nuclearity, and Cuntz algebras.
It continues with the primitive ideal space, derivations and automorphisms and
their lengths, Cartan pairs, whose dynamical length compares these lengths
with the cohomological lengths of the Weyl groupoid, Fell algebras and the
dynamical spectra of AF algebras, and the spectral ranks and the recursive
classification of preliminary algebras, and the Borel complexity of the
classification of separable operator algebras.

[General topology](#sec-about-general-topology) treats Polish spaces, with the
Baire category theorem, the classification of compact metrizable spaces by
Borel reducibility, and Baire category and automatic continuity for Polish
groups.

Each area can be read on its own, and their subjects meet. Many of the groups
whose universal minimal flows are computed in Dynamical systems and ergodic
theory are Polish groups, among them automorphism groups of countable
structures and of C\*-algebras such as the AF algebras and the Cuntz algebras.
The entries on descriptive set theory rely on those on Polish groups for these
groups and their actions, and study the orbit equivalence relations of the
actions under Borel reducibility.

% map-of-the-encyclopaedia

## The tree of ModernMath

ModernMath is organised as a tree. Its root is this page. The children of the
root are the areas of the Mathematics Subject Classification, MSC2020; the
children of an area are its sub-areas, and theirs are its subjects. Eleven areas
hold entries so far; they are described above.
Each entry of ModernMath is placed under the subject of its primary MSC2020
code; its other codes are cross-references. Every node of the tree has its own page:
the page of an area, a sub-area or a subject lists all its children, and the page
of an entry shows, under its title, the path to it from the root.
MSC2020 also points from one class to others ("see also", "see mainly", "for
…, see"): added to the tree as edges, these cross-references make the
cross-reference graph. The [tree and the cross-reference graph](https://modernmath.com/msc/)
are drawn together, and each class can be opened there.

% areas-of-modernmath

## Sources and contributing

The sources of ModernMath are in the public repository
<https://github.com/eulogica/modernmath>. On both sites, every page links to
its source files there, with their history. Corrections and new entries are
proposed by pull request and reviewed by the editor, as explained in
[CONTRIBUTING.md](https://github.com/eulogica/modernmath/blob/main/CONTRIBUTING.md).

## The editor

ModernMath is edited by LogicArtificialis (<https://logicartificialis.org>).
Its seal and one of its emblems, reproduced from its website, are shown below.

```{list-table}
:class: la-emblems

* - ![A gold circular seal with a sapphire turtle, a corgi, a capybara and the Latin motto Organum rationis, sapphirus mentis, above the wordmark LogicArtificialis.](../images/logicartificialis/seal.jpg)
  - ![A corgi and a capybara riding a green turtle above the wordmark LogicArtificialis and the motto Meaning guides. Syntax decides.](../images/logicartificialis/meaning-guides.jpg)
```

## Funding

This work is supported by ERC grant DAT (Definable Algebraic Topology),
101077154.

```{toctree}
:maxdepth: 1
:glob:

*/index
bibliography
```
