---
description: How to read ModernMath (its two versions, permanent tags, the flags of the results, dependency graphs, proof trees, and the atlas), how its pages are written and reviewed, its copies for programs, and what each of its areas treats.
---

(sec-guide)=
# Guide to ModernMath

This guide explains how to read ModernMath, how its pages are written and reviewed,
how they may be reused, where programs find copies of them, and what each of its areas treats. The
[front page](index.md) lists the same areas, and the
[tree of ModernMath](https://modernmath.com/msc/) shows the pages of each by sub-area and subject.

## How to read ModernMath

ModernMath has two versions with the same pages: this site, where hovering over
a reference to a definition or theorem shows a preview of it, and the
[LaTeX version](https://modernmath.com/latex/), with a
[PDF](https://modernmath.com/latex/modernmath.pdf) of the whole work. Every
definition, theorem, and remark has a permanent *tag*, a four-character identifier
that never changes and is never reused: cite results by tag, not by number. Pages have
tags of another kind, described below. On both
sites, each statement is followed by its flag and a folded box (click
"Dependencies and links" to open it) with links to what it uses, to what uses it, to
the Lean declarations that formalise it, to its tag, and to its proof tree. Where its
*sources* are recorded, the title of the box says so, and the box gives the main places in the
literature where the definition appears or the result is proved, and those where it has another name,
another meaning, other hypotheses, or a flawed proof. "Earliest source found" means that no
earlier one is known here, not that there is none. The [search](https://modernmath.com/search/), also in a
box or the menu of every page, finds statements, pages, areas, and classes of
MSC2020. Ctrl K or Command K opens it on every page; on this site, it also leads to a
search of the words of the pages.

Each page has a *label*, such as 18A05.1: the code of its primary subject in MSC2020
and its number among the pages with that code. The statements and figures of a
page are numbered within it, so that Definition 18A05.1.1 is the first statement on Page 18A05.1.
The introduction of an area has the code of the area as its label, as in Page 18-XX. Labels,
and the numbers within them, can change when pages are added, so cite a page by its
*tag*: the same code and a keyword, as in
[05C35+triangle-removal-lemma](https://modernmath.com/latex/tag/05C35+triangle-removal-lemma.html).
The keyword belongs to the page for ever. If the page is given another code, its former tag
leads to the new one. The box under the title of each page on both sites gives its tag.

A theorem, proposition, lemma, or corollary may carry a flag for the evidence
recorded here for it: *certified* (full green) when a declaration of a formal library
such as Lean's Mathlib proves it, *published* (light green) when it has appeared in
a journal or a book, and *only in preprints* (orange) when it has so far appeared
only in preprints or manuscripts. Some results have no flag. A note on the formalisation
says which parts or special cases of a result a linked declaration covers.
[The flags of the results](https://modernmath.com/latex/status.html) explains how
they are assigned and counts them area by area.

What each statement uses, in its statement or in its proof, makes up one graph
without cycles, the *dependency graph* of ModernMath. The *proof tree* of a
statement is everything it rests on in this graph, in whatever area, together with
selected results of other works cited with a precise locator.
The [dependency graph of each area](https://modernmath.com/depgraph/)
appears folded under the title of each page. The
[interactive proof tree](https://modernmath.com/proof-tree/) of the whole
encyclopaedia includes the
[proof trees of the main results](https://modernmath.com/proof-tree/main/). The
[atlas](https://modernmath.com/atlas/) draws every statement on one map, with
what is formalised at the centre.

The [statement explorer](https://modernmath.com/explore/#tag=93IN) follows each
arrow from a prerequisite to the statement that uses it. A direct use remains
visible even if there is a longer route. Select **Reading order** to mark what
you know, or **Impact** to see which statements may need checking if a result
changes. Marks last until you reload or close the page.

(sec-how-written)=
## How the pages are written and reviewed

The editor of ModernMath is LogicArtificialis. The seed pages were drafted with
AI assistance from the literature and still await expert review. The text of a page names
people only in the names of mathematical objects. Where its notions and results come from is
told at its foot, under "History", which credits their authors and cites their works, as a rule
with the number of the theorem or the section, so that the page can be compared with its
sources; where the two differ, trust the source. The works are listed below it, in the
"Bibliography" under "References". The flag of a result says what evidence there is for the result
itself, not that its wording here has been reviewed.

The foot of each page gives the date when its text last changed, with links to its
source file and its history. Corrections are welcome:
[how to contribute](https://github.com/eulogica/modernmath/blob/main/CONTRIBUTING.md)
explains how to propose one.

(sec-licence)=
## Reuse and licence

The text, the figures, and the data of ModernMath are under the Creative Commons
Attribution licence, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): anyone may
copy, share, and adapt them, for any purpose, with credit. Name ModernMath and its editor,
LogicArtificialis, link to the page, or to its tag or that of the statement, and to the licence,
and say whether you changed anything. For example: "Dual spaces and adjoint operators",
ModernMath, edited by LogicArtificialis,
<https://modernmath.com/functional-analysis/duality/>, CC BY 4.0.

The licence does not cover Lean code, the classes of MSC2020, passages quoted from other
works, or the logos and artwork. Lean code and MSC2020 have licences of their own:
[the list](https://github.com/eulogica/modernmath/blob/main/README.md#licence) names them.

(sec-copies-for-programs)=
## Copies for programs

Everything here can also be read by programs, such as search engines and AI assistants,
without going through the web pages.

* **Each page as Markdown.** Replace the last `/` of the address of a page by `.md`:
  <https://modernmath.com/functional-analysis/duality.md> is the page at
  <https://modernmath.com/functional-analysis/duality/>. The maths is in TeX between
  dollar signs, each statement opens with its number, name, tag, and flag and ends with its
  sources, and the works cited are at the end. The introduction of an area
  (<https://modernmath.com/functional-analysis.md>) lists the copies of its pages, and
  this guide is at <https://modernmath.com/guide.md>. These addresses are as permanent as
  those of the pages themselves.
* **All statements as data.** <https://modernmath.com/data/statements.json> is one JSON
  object. `format` is the number of its form, now 2, which changes when a field is renamed
  or removed or has values of another type, `licence` and `credit` say how it may be reused,
  `commit` is the version of the sources, and `entries` (the pages) and `statements` are
  lists.

  A page has its `id`, which is the path of its source file without the extension, `number`,
  which is its label (such as `18A05.1`), `tag` (such as `05C35+triangle-removal-lemma`),
  `tag_url`, `title`, `area` (such as `46-XX`), `url`, `markdown`, the address of its copy, and
  `modified`, the date when its text last changed.

  A statement has its `label`, `tag`, `kind` (such as `theorem`), `number` (such as
  `18A05.1.3`), `name`, `entry` (the `id` of its page), `url`, `tag_url`, `flag`
  (`certified`, `published`, or `preprint`), `main` (whether it is a theorem that no other
  result uses), `uses` and `proof_uses` (the labels of what its statement and its proof rest
  on), `cites` (the keys of the works it is from or relies on), `sources` (the rows of its
  sources, such as `Sources` and `Other names`, each in Markdown, with the keys of the works in
  brackets), and `text`, the statement in Markdown. What
  a statement does not have is `null`: definitions, examples, and remarks have no flag.

* **Declared dependencies.** The [JSON graph](https://modernmath.com/data/graph-v2.json)
  and [SQLite database](https://modernmath.com/data/graph-v2.sqlite) give each
  statement by its tag. An edge records whether an input occurs in the statement
  (`S`), proof block 1 (`P1`), proof block 2 (`P2`), or several of these. The older
  `statements.json` omits from `proof_uses` inputs already in `uses`.
  The [Obsidian collection](https://modernmath.com/data/statements-v2.zip)
  gives each statement its own note and links to its prerequisites.
  At [H0CH](https://modernmath.com/explore/#tag=H0CH), P1 proves the geometric
  assertion and P2 proves the remaining assertions. Both are required.
  Each route includes all its parts. Only complete alternatives count as
  separate routes. Numbered source references and links to formal statements
  are listed separately. A link alone does not certify a proof.

To cite a page or a statement, give its tag: labels and numbers change when pages are added,
and a tag always leads to the same page or statement.

## The areas

The pages of ModernMath lie in the areas of MSC2020 and are described here in the
order of MSC2020. Each area opens with an introduction that describes its
pages and fixes its conventions.

[Mathematical logic and foundations](#sec-about-mathematical-logic) holds
pages on model theory (first-order structures and formulas, the compactness and
Löwenheim–Skolem theorems, types, Fraïssé limits, algebraically closed fields), on
computability (automata, recursive functions, Turing machines, enumerable sets and degrees,
Diophantine sets), on ordinals, cardinals, and the sets of Zermelo and Fraenkel, on partition
relations, with the Erdős–Rado theorem, on forcing notions (generic filters, chain
conditions, Boolean completions, Boolean-valued models, names and their valuations, weak
homogeneity, forcing notions in transitive models of set theory), and on ordinal notations and Presburger arithmetic. Its largest group of
pages is on
descriptive set theory, which measures how hard it is to describe a
set or to classify a family of objects. They start from the actions of Polish
groups, standard Borel spaces, and analytic sets, rank sets by the Borel
hierarchy, and compare them by Wadge reducibility. They then compare
classification problems by Borel reducibility of the equivalence relations
that define them, most of which are orbit equivalence relations of Polish
group actions: the Silver and Glimm–Effros dichotomies, countable Borel
equivalence relations, the way the classes of Polish groups are reflected in
their orbit equivalence relations, classification by countable structures,
turbulence, and a scale of benchmark relations. The last pages determine
which Borel classes Polish subgroups (the subgroups usually called
Polishable) and operator ranges can have, and each of them ends with the proofs of
its results, reproduced from the paper in which they appear.

[Combinatorics](#sec-about-combinatorics) treats questions of
counting, with the inclusion–exclusion principle, the Stirling, Bell, and
Catalan numbers, and the partitions of integers; matroids; block designs, projective planes, and tilings; graphs, with their paths, trees, colourings, and matchings, and
with extremal graph theory from Turán's theorem to Szemerédi's regularity lemma; quivers, multigraphs, and hypergraphs;
Kőnig's infinity lemma, by which an infinite connected graph whose vertices have
finitely many neighbours contains an infinite path; the ends of infinite graphs; the theorems of Hindman, of
Hales and Jewett, and of Hall; extremal set theory; the combinatorial Nullstellensatz; and Young diagrams and tableaux. Its introduction also lists
the folders and files of Mathlib on the subjects of the area.

[Order, lattices, ordered algebraic structures](#sec-about-order) treats the Möbius function of
a partially ordered set, Galois connections, and closure operators; the fixed points of
monotone self-maps of complete lattices, with the Knaster–Tarski theorem; and groups and rings
with an order compatible with their operations: partially ordered, bi-ordered, and
lattice-ordered groups, with Hölder's theorem on
Archimedean groups and Hahn's embedding theorem, and ordered and
lattice-ordered rings.

[General algebraic systems](#sec-about-general-algebraic-systems) treats algebras with
arbitrary operations: congruences and the isomorphism theorems, subdirect products and
subdirectly irreducible algebras, free algebras, varieties, with Birkhoff's theorem that
they are the classes defined by identities, and the completeness of equational logic.

[Number theory](#sec-about-number-theory) treats prime numbers and the factorisation of
integers, congruences and primitive roots, quadratic reciprocity, arithmetic functions, and
sums of squares. Further pages treat sums of sets of numbers, with the Cauchy–Davenport theorem
and the Erdős–Ginzburg–Ziv theorem, the Schnirelmann density of a set of natural numbers,
Freiman homomorphisms, and sets without arithmetic progressions with three terms, with Roth's
theorem and Behrend's construction. It also treats sets with few sums or products in groups:
the Plünnecke–Ruzsa inequality, approximate groups, the additive energy, and sets of very small
doubling. Another page treats subset sums and dissociated sets, the sets whose subset sums are
all different. From the theory of discontinuous groups the area treats the Bianchi groups,
which are given by matrices over the ring of integers of an imaginary quadratic field and act
on hyperbolic three-space. From the geometry of numbers it treats lattice points in sets of
large volume, with Blichfeldt's theorem and Minkowski's theorems on convex sets and on linear
forms. From algebraic number theory it treats number fields: the trace, the norm, and the
discriminant of a finite extension; the ring of integers; the infinite places; the finiteness
of the class number; and Dirichlet's unit theorem. From analytic number theory it treats
Dirichlet characters, with Gauss sums and the Pólya–Vinogradov inequality; Dirichlet series,
with Euler products for multiplicative coefficients; the Riemann zeta function and the
Dirichlet $L$-functions, with their functional equations; and Dirichlet's theorem on prime
numbers in arithmetic progressions. Its introduction also lists the folders and files of
Mathlib on the subjects of the area.

[Field theory and polynomials](#sec-about-field-theory) treats the extensions
of a field, with splitting fields, separable extensions, and the Galois correspondence;
finite fields; fields with an order or a topology: ordered fields, real closed fields, and
topological fields, with absolute values and their completions; and fields with a valuation:
valuation rings, the extensions of a valuation to larger fields, non-Archimedean absolute
values, the $p$-adic numbers, and Henselian rings, with Hensel's lemma.

[Commutative algebra](#sec-about-commutative-algebra) treats the prime ideals of
commutative rings, with local rings and rings of fractions; primary decomposition; integral
extensions; Noetherian rings; Dedekind domains; and Hilbert's Nullstellensatz. It also treats
the Krull dimension of rings and the height of prime ideals, with Krull's height theorem;
faithfully flat modules, with the equational criterion for flatness; adic completion, which is
exact on the finitely generated modules over a Noetherian ring; and Kähler differentials, with
the universal derivation, through which every derivation of an algebra over its base ring
factors uniquely.

[Algebraic geometry](#sec-about-algebraic-geometry) treats the prime spectrum of a
commutative ring: the Zariski topology and its irreducible closed sets, the maps between
spectra, the clopen sets and the idempotents of the ring, and the structure sheaf. It also
treats elliptic curves over a field, which are given by Weierstrass equations: their
$j$-invariant, the group law on their points, the division polynomials, and the points of
finite order.

[Linear and multilinear algebra; matrix theory](#sec-about-linear-algebra) treats
vector spaces over a field, with linear independence, bases, the dimension, and the
rank–nullity theorem; determinants over commutative rings; eigenvalues, with the characteristic
polynomial and the minimal polynomial; diagonalisable and semisimple endomorphisms, with the
Jordan–Chevalley decomposition; and bilinear and quadratic forms, with Sylvester's law of
inertia. It also treats tensor products of modules and of algebras over a commutative ring, and
tensor, symmetric, exterior, and Clifford algebras.

[Associative rings and algebras](#sec-about-associative-rings) studies rings
whose multiplication need not be commutative, and their modules. It develops
the structure of semisimple rings, from Schur's lemma to the Wedderburn–Artin
theorem; the Jacobson radical, with Nakayama's lemma, the Hopkins–Levitzki
theorem, Maschke's theorem on group rings, primitive rings, and the Jacobson
density theorem; division rings and central simple algebras, with the theorems
of Wedderburn and Frobenius, the double centraliser and Skolem–Noether
theorems, and the Brauer group; rings of fractions, with Ore localisation and
Goldie's theorem; and von Neumann regular rings, with von Neumann's
coordinatisation of complemented modular lattices and unit-regular rings. It
also treats the zero divisors of group rings, topological rings and modules,
and two generalisations of rings: near-rings, such as the near-rings of maps
on a group, and semirings, such as the tropical semiring. Further pages treat coalgebras;
bialgebras; Hopf algebras, with the theorem that the antipode, which generalises inversion in
a group, reverses products; and group-like elements, which form a group in every Hopf algebra.

[Nonassociative rings and algebras](#sec-about-nonassociative-rings) treats Lie algebras over
fields and over commutative rings, with their ideals, modules, and derivations. It treats
solvable and nilpotent Lie algebras, with Engel's theorem and Lie's theorem; the Killing form
and semisimple Lie algebras, with Cartan's criteria; and universal enveloping algebras, with
the Poincaré–Birkhoff–Witt theorem. It also treats root systems, with their Weyl groups, their
bases, and their Cartan matrices.

[Category theory; homological algebra](#sec-about-category-theory) is the
language of morphisms, functors, and universal properties in which the other
areas are written. It treats categories, functors, and natural
transformations, from their origin in the work of Eilenberg and Mac Lane, and
equivalences of categories; the Yoneda lemma, limits and colimits, and their
construction; adjunctions, the adjoint functor theorems, monads, and Beck's
monadicity theorem; additive, abelian, exact, and quasi-abelian categories,
with Grothendieck's axioms, the left heart, and the regular, Barr-exact, and
homological categories, and their application to Polish groups: the left
heart of the category of abelian Polish groups is the category of abelian
groups with a Polish cover and Borel-definable homomorphisms, and the exact
completion of the category of all Polish groups has the same description; and
sheaves on a space and on a site, Grothendieck toposes, and Giraud's theorem.
It also treats chain complexes and their homology, with projective resolutions; the
localisation of categories at a class of morphisms, with the calculus of fractions;
triangulated categories, with the long exact sequences of groups of morphisms that come from
distinguished triangles; and monoidal categories, with the coherence theorem.

[$K$-theory](#sec-about-k-theory) treats the Grothendieck group $K_0$ of a ring, which
classifies the finitely generated projective modules up to stable isomorphism, with its
behaviour under homomorphisms, products, and direct limits, its values for local rings,
principal ideal domains, and semisimple rings, and its invariance under equivalences of
module categories.

[Group theory and generalizations](#sec-about-group-theory) treats
group actions, with the orbit–stabiliser theorem and the class equation; primitive permutation
groups, with the simplicity of the alternating groups of degree at least $5$; Sylow's theorems
on finite groups; and solvable and nilpotent groups, with the Jordan–Hölder theorem. For
finite groups it treats their representations, with the group algebra and the averaging onto
the invariant vectors, and the characters of their finite-dimensional complex representations,
with the orthogonality relations and the criterion for irreducibility. It also treats
automorphism groups of countable structures, profinite groups, groups acting on trees, and
one-sided orders on groups: the criteria for their existence, their realisation by actions on
the real line, Conradian orders, and spaces of orders. Further pages treat generators and
relations, with Schreier's lemma and finitely presented groups; small cancellation;
quasi-isometries; hyperbolic and acylindrically hyperbolic groups; Cayley graphs, with their
word metrics; the growth of groups; and Coxeter groups, with the exchange property and their
geometric representation. The area treats the homology and cohomology of groups, with bounded
cohomology, $\ell^1$-homology, and quasimorphisms. It also measures the classification of
finitely generated groups and of countable abelian groups by Borel reducibility.

[Topological groups, Lie groups](#sec-about-topological-groups) studies groups
with a topology in which their operations are continuous. It treats
topological groups in general (neighbourhoods of the identity, subgroups,
quotients and products, separation, where every $T_0$ group is completely
regular, and connected components), with their left, right, two-sided, and
Roelcke uniformities and their Raikov and Weil completions; Polish groups, the
topological groups whose topology is separable and completely metrizable, such
as the permutation group of a countable set, the isometry group of a complete
separable metric space, the homeomorphism group of a compact metrizable space,
and the unitary group of a separable Hilbert space, with their general theory
(invariant metrics, subgroups and quotients, universal Polish groups) and
their main classes (non-Archimedean, TSI, CLI, and abelian groups); locally
compact groups, with the open mapping theorem, Haar measure, van Dantzig's
theorem, and Pontryagin duality; and categories of topological groups: the
Hausdorff, locally compact, and Polish abelian groups form quasi-abelian
categories that are not abelian; and topological groupoids and their
continuous cohomology, with the cohomological length of groupoids, which
compares real, bounded real, and circle coefficients.

[Real functions](#sec-about-real-functions) treats the topology of the real line, with its subgroups and the
closed subfields of the complex numbers, and the extended real numbers. For functions of one
variable it treats derivatives, with the mean value theorem; Taylor's theorem; convex
functions, with Jensen's inequality and the inequalities that follow from it;
functions of bounded variation, with the signed measures that they define; absolutely
continuous functions, with their description as indefinite integrals; derivatives almost
everywhere, with Lebesgue's theorem on monotone functions and the fundamental theorem of
calculus for absolutely continuous functions; integrals over intervals, with the two
fundamental theorems of calculus, integration by parts, the substitution rule, and the mean
value theorems for integrals; and improper integrals, with criteria for their convergence. For
functions of several variables it treats the derivative of maps between normed spaces; the
inverse and implicit function theorems; the change of variables in integrals; the divergence
theorem on boxes, with Green's theorem for rectangles; and integrals along curves, with the
Poincaré lemma for one-forms on star-shaped open sets and the homotopy invariance of the
integrals of closed one-forms. Its introduction also lists the folders and files of Mathlib on
the subjects of the area.

[Measure and integration](#sec-about-measure-and-integration) treats
$\sigma$-algebras and measures, with products and other constructions of measurable spaces; the
extension of a measure from a semiring of sets to the $\sigma$-algebra that the semiring
generates, and the question of when this extension is unique; and Lebesgue measure on the line. It
also treats contents, which are finitely additive, and the conditions under which they are
countably additive; null sets and the metric space of measurable sets; images, restrictions,
and sums of measures; and $\sigma$-finite measures and atoms. Further pages treat the Lebesgue
integral, with the monotone and dominated convergence theorems; measures with a density;
product measures, with Fubini's theorem and Lebesgue measure on Euclidean space; strongly
measurable functions, which are the pointwise limits of sequences of simple functions with values in a metric space;
convergence in measure, with Egorov's theorem; uniform integrability, with Vitali's convergence
theorem; locally integrable functions; and the operators on integrable functions that are
defined by set functions.
The area also treats signed measures, with the Hahn and Jordan decompositions; complex
measures, with their variation; the Lebesgue decomposition and the Radon–Nikodym theorem;
measures with values in a Banach space; and integration with respect to such measures. A
further page treats Kolmogorov's extension theorem, which constructs measures on infinite
products from compatible measures on the finite partial products. Another group of pages
connects measures with the topology, the metric, or the algebraic structure of a space. It treats
regular measures, with Lusin's theorem; the Riesz–Markov–Kakutani theorem, by which the
positive linear functionals on the continuous functions with compact support on a locally
compact Hausdorff space are the integrals with respect to the regular Borel measures; Haar
measure on locally compact groups; the modular function of such a group, and invariant
measures on its quotients by discrete subgroups, in particular by lattices; invariant measures
on groups that have a $\sigma$-algebra but need not have a topology; measures that are
invariant under the action of a group, and fundamental domains of the actions of countable
groups; Hausdorff measures and the Hausdorff dimension; volumes in finite-dimensional spaces,
with the volumes of balls; the covering theorems of Vitali and Besicovitch; and the
differentiation of measures, with Lebesgue's density theorem. Further pages treat spaces of
measures: the weak convergence of finite Borel measures, with the portmanteau theorem; tight
sets of probability measures, with Prokhorov's theorem, by which a set of probability measures
on a Polish space is tight if and only if its closure in the space of probability measures,
with the topology of weak convergence, is compact; the Lévy–Prokhorov metric, with the theorem
that the probability measures on a Polish space form a Polish space; and the measurable space
of all measures on a measurable space, with the Giry monad of probability measures. Another
page treats the Radon–Nikodym theorem for transition kernels and the disintegration of
measures: if $Y$ is a nonempty standard Borel space, then every finite measure on a product
$X\times Y$ is an integral over $X$ of probability measures, one on each section
$\{x\}\times Y$.

[Functions of a complex variable](#sec-about-complex-variable) treats holomorphic functions,
with the Cauchy–Riemann equations and power series; Cauchy's integral theorem and integral
formula; Liouville's theorem, with the fundamental theorem of algebra and removable
singularities; the maximum modulus principle, with the identity theorem and the open mapping
theorem; the Phragmén–Lindelöf principle, with the three lines theorem; and the Schwarz lemma
and the Schwarz–Pick lemma for holomorphic maps of the unit disc. It treats Fuchsian groups,
the discrete groups of isometries of the hyperbolic plane that preserve the orientation, with
their cusps, Jørgensen's inequality, their limit sets, and the Riemann surfaces that they
define; and Kleinian groups, the discrete subgroups of $\operatorname{PSL}_2(\mathbb{C})$,
which act on hyperbolic three-space, with their fundamental domains and their covolume. It also
measures the classification of Riemann surfaces by Borel reducibility: conformal equivalence of
Riemann surfaces is Borel bireducible with the universal countable Borel equivalence relation.

[Potential theory](#sec-about-potential-theory) treats harmonic functions and their
mean value property, the Poisson integral, Newtonian potentials and Green functions, and
Perron's method for the Dirichlet problem.

[Several complex variables and analytic spaces](#sec-about-several-complex-variables) treats
holomorphic functions of several complex variables: Cauchy's formula on polydiscs and the
expansion in power series; the identity theorem, the maximum modulus principle, and Montel's
theorem; Hartogs's theorem, by which a function is holomorphic if it is holomorphic in each
variable; Hartogs's extension theorem, with its consequence that, for functions of at least
two variables, isolated singularities are removable and zeros are never isolated; Riemann's
extension theorem; and Cartan's uniqueness theorem.

[Special functions](#sec-about-special-functions) treats the gamma function, with its
functional equation, its poles, the reflection and duplication formulas, and the Bohr–Mollerup
theorem. It also treats the beta function, which is expressed in terms of the gamma function.

[Ordinary differential equations](#sec-about-ordinary-differential-equations) treats the
integral curves of time-dependent vector fields on Banach spaces: their existence, by the
Picard–Lindelöf theorem, their uniqueness, and their dependence on the initial value. It also
treats Grönwall's inequality.

[Partial differential equations](#sec-about-partial-differential-equations) treats elliptic
equations of second order: the Dirichlet problem for uniformly elliptic operators in divergence
form, with weak solutions in Sobolev spaces and their relation to classical solutions, their
existence and uniqueness, and Dirichlet's principle; the regularity of weak solutions in the
interior and up to the boundary; the Neumann problem, mixed boundary conditions, and the
Fredholm alternative; maximum principles, for classical, strong, and weak solutions; the Hölder
continuity of weak solutions and of their gradients, with Harnack's inequality; and Schauder
estimates, with the solution of the Dirichlet problem in Hölder spaces. Its introduction also
lists the folders and files of Mathlib on the subjects of the area.

[Dynamical systems and ergodic theory](#sec-about-dynamical-systems) holds the
pages on the classification of measure-preserving actions, and on topological
dynamics, which studies continuous actions of topological groups on compact
spaces. They centre on the universal minimal
flow of a topological group, the minimal flow that maps onto every other: its
construction from the greatest ambit; the extremely amenable groups, whose
universal minimal flow is a point, and their sources in concentration of
measure and, through the Kechris–Pestov–Todorcevic correspondence, in
structural Ramsey theory; and the computation of universal minimal flows for
homeomorphism groups, automorphism groups of countable structures, and groups
from analysis and operator algebras. A last page measures topological conjugacy
of subshifts by Borel reducibility.

[Difference and functional equations](#sec-about-difference-and-functional-equations) treats
linear recurrence sequences, in which each term from some index on is a linear combination,
with fixed coefficients, of a fixed number of the terms immediately before it.

[Sequences, series, summability](#sec-about-sequences-series-summability) treats summable
families, whose sums do not depend on any order of their members; geometric series; the tests
of Leibniz and Dirichlet for the convergence of series; and the series of the powers $n^{-p}$,
with Cauchy's condensation test.

[Approximations and expansions](#sec-about-approximations-and-expansions) treats the
approximation of continuous functions on a compact interval by polynomials: Bernstein
polynomials, with Korovkin's theorem on sequences of positive operators; interpolation by
polynomials, with its error; the best approximation by polynomials of at most a given degree,
with the alternation theorem; Chebyshev polynomials; and Jackson's theorem, which bounds the
error of the best approximation in terms of the smoothness of the function. It also treats
sequences of nonnegative functions that peak at a point: they converge to $0$ uniformly
outside every neighbourhood of the point, and their integrals over one such neighbourhood, of
finite measure, converge to $1$. The integrals of their products with an integrable function
converge to the value of that function at the point, if it is continuous there. A further page
treats the trapezoidal rule for the approximation of integrals, with a formula for its error.

[Harmonic analysis on Euclidean spaces](#sec-about-harmonic-analysis) treats the
Stockwell transform, a time-frequency transform on the real line, with its inversion
formulas.

[Abstract harmonic analysis](#sec-about-abstract-harmonic-analysis) treats
invariant means on groups and amenable groups. It also treats the convolution of measures on
groups and monoids, with its relation to the convolution of functions on groups.

[Integral transforms, operational calculus](#sec-about-integral-transforms) treats the Laplace
transform of functions and of measures: its half-plane of convergence, on which it is
holomorphic; the transforms of derivatives and of convolutions; its uniqueness theorem, and
two formulas for its inverse; the behaviour of the transform near zero and at infinity, as it
follows from that of the function at infinity and near zero, respectively; and Bernstein's
theorem, by which a real function on the positive half-line is completely monotone if and only
if it is the Laplace transform of a measure.

[Functional analysis](#sec-about-functional-analysis) treats Banach spaces,
the complete normed spaces, and C\*-algebras. For Banach spaces it treats the
basic theory (bounded operators, the classical sequence and function spaces,
Hilbert spaces), the Hahn–Banach theorem, the uniform boundedness principle and
the open mapping theorem, duality, weak and weak\* topologies, reflexivity,
separability, and the Krein–Milman theorem; Schauder bases, unconditional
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
spectrum, and the functional calculus to positivity and ideals;
representations, with von Neumann algebras, states, the
Gelfand–Naimark–Segal construction, and compact operators; and the main
constructions and examples: AF algebras, multiplier algebras and extensions,
completely positive maps, tensor products and nuclearity, and Cuntz algebras.
It continues with the primitive ideal space, derivations and automorphisms and
their lengths, Cartan pairs, whose dynamical length compares these lengths
with the cohomological lengths of the Weyl groupoid, Fell algebras and the
dynamical spectra of AF and scattered algebras, and the spectral ranks and the recursive
classification of preliminary algebras, and the Borel complexity of the
classification of separable operator algebras. Further pages on C\*-algebras treat the minimal
dilations and the multiplicative domains of completely positive maps, with Choi's theorem on
the completely positive maps between matrix algebras; completely bounded maps; complemented
submodules and interior tensor products of Hilbert modules; and the group $K_0$ of a
C\*-algebra, with its behaviour under extensions and inductive limits, and with its order for
stably finite algebras with unit. The area also treats the Lebesgue spaces $L^p(\mu)$, with
Hölder's inequality, Minkowski's inequality, and their dense subspaces; Sobolev spaces, with
the Poincaré inequality, the Rellich–Kondrachov compactness theorem, embedding and trace
theorems, and spaces of fractional order; Hölder spaces, with Campanato's theorem; the Bochner
integral; and bounded multilinear maps. From the theory of distributions the area treats test
functions; distributions, with their derivatives and their supports; tensor products of
distributions and the Schwartz kernel theorem, by which every continuous linear operator from
test functions to distributions is given by exactly one distribution in both variables, its
kernel; and tempered distributions, which are the finite sums of derivatives of continuous
functions of at most polynomial growth.

[Operator theory](#sec-about-operator-theory) treats bounded operators between
Banach spaces: invertible operators, left and right inverses, and the spectrum of an
operator; Fredholm operators, with Atkinson's theorem and the stability of the index under
small and compact perturbations; and compact operators, with the Fredholm alternative
and the spectrum of a compact operator. It also treats operators on Hilbert spaces: the
adjoint of a bounded operator, self-adjoint, normal, positive, and unitary operators and
their spectra, partially defined operators with their adjoints and closures, and operator
monotone functions. Further pages treat singular values and ideals of operators: approximation
numbers, with the Schmidt decomposition of a compact operator between Hilbert spaces;
Hilbert–Schmidt operators, among them the integral operators with square-integrable kernels;
trace-class operators and the trace; Schatten classes and the Dixmier trace; nuclear operators
between Banach spaces; and absolutely summing operators, with Pietsch's domination theorem and
Grothendieck's inequality. The area also treats strongly continuous semigroups of operators:
their generators, with the Hille–Yosida and Lumer–Phillips theorems; the initial value problem
for the equation $u'=Au$, whose solutions are given by a semigroup if $A$ is its generator,
with the Trotter–Kato theorem on the convergence of semigroups and the Lax equivalence theorem
on the approximation of solutions in small time steps; and one-parameter groups, with Stone's
theorem on groups of unitary operators.

[Calculus of variations and optimal control; optimization](#sec-about-calculus-of-variations) treats the existence of
minima: the direct method, with coercive and weakly lower semicontinuous functionals on
reflexive spaces and integral functionals with convex integrands, and variational inequalities, with
the first variation, Stampacchia's theorem, and the obstacle problem. Its introduction also
lists the folders and files of Mathlib on the subjects of the area.

[Geometry](#sec-about-geometry) treats Euclidean geometry in any dimension: lines, distances,
and reflections; triangles, with the laws of cosines and sines and the criteria for congruence
and similarity; spheres and circles, with the theorem on inscribed angles; the Euler line and
the nine-point circle of a triangle; and inversions in spheres, with Ptolemy's theorem. From
hyperbolic geometry it treats the hyperbolic plane, with its distance,
its isometries, its lines, its triangles, and its convex polygons, in the models of the upper
half-plane and of the disc, and hyperbolic space of any dimension. It also treats the
fundamental domains of Fuchsian groups: their Dirichlet domains, and Poincaré's polygon
theorem, which says when a convex polygon whose sides are paired by isometries is a fundamental
domain of the group that these isometries generate, and then gives a presentation of this
group.

[Convex and discrete geometry](#sec-about-convex-and-discrete-geometry) treats convex sets and
convex hulls; the theorems of Carathéodory, Radon, and Helly; and convex functions, with
Jensen's inequality.

[Differential geometry](#sec-about-differential-geometry) treats Riemannian metrics
on open subsets of Euclidean space, with their distances, their Levi-Civita connections, their
curvature, and their volumes; Riemannian manifolds, with their local isometries and their
coverings; and conformal metrics on closed surfaces, where a conformal class with negative
total curvature contains exactly one metric of curvature $-1$.

[General topology](#sec-about-general-topology) treats topological
spaces and continuous maps, with the separation axioms, compact, paracompact, and connected
spaces, metric and uniform spaces, spaces of maps, and continua such as the pseudo-arc. It
also treats Polish spaces, with the Baire category theorem, the classification of compact
metrizable spaces by
Borel reducibility, and Baire category and automatic continuity for Polish
groups.

[Algebraic topology](#sec-about-algebraic-topology) treats the Borsuk–Ulam theorem and its
version for free actions of finite groups; singular homology and cohomology; bounded cohomology
and $\ell^1$-homology of spaces; equivariant CW complexes; infinite loop spaces and their maps
to finite complexes; homotopy equivalences and contractible spaces; homotopy groups and CW
complexes, with the contractibility of the unitary group of an infinite-dimensional separable
Hilbert space; the fundamental groupoid; the fundamental group, with simply connected spaces;
loop spaces and H-spaces; the fundamental group of the circle, with winding numbers; fibre
bundles; and vector bundles. It also treats the simplex category, with the face and degeneracy
operators of simplicial objects; and the skeleta of simplicial sets, with the Eilenberg–Zilber
lemma, by which every simplex comes from a unique nondegenerate simplex by a unique monotone
surjection.

[Manifolds and cell complexes](#sec-about-manifolds-and-cell-complexes) treats covering maps, with the lifting of paths, homotopies,
and maps, the action of the fundamental group on the fibres, the homotopy groups of covering
spaces, and deck transformations; orientations and fundamental classes of manifolds, with
degrees of maps and connected sums; the simplicial volume of closed manifolds; hyperbolic
manifolds, which are the quotients of hyperbolic space by discrete groups of isometries that
act freely, with their volumes and, for finite volume in dimension at least three, their
rigidity; and relative CW complexes.

[Global analysis, analysis on manifolds](#sec-about-global-analysis) treats smooth manifolds,
among them spheres and projective spaces; smooth maps and diffeomorphisms; the derivatives of
smooth maps and the tangent bundle; smooth partitions of unity; immersions and embeddings, with
the embedding of compact manifolds in Euclidean spaces; and vector fields, with their Lie
brackets and their integral curves.

[Probability theory and stochastic processes](#sec-about-probability) treats
probability spaces, random variables, and independence, with the Borel–Cantelli lemma and
Kolmogorov's zero-one law. It also treats the conditional expectation given a $\sigma$-algebra,
with Jensen's inequality. Further pages treat characteristic functions, which determine the
distributions of random vectors, with Lévy's continuity theorem; and convergence in
distribution, with its relation to convergence in probability, the continuous mapping theorem,
Slutsky's theorem, and the criterion by distribution functions. The area also treats the
variance and the covariance, with Chebyshev's inequality; moment generating functions, with
Hoeffding's inequality for sums of bounded independent variables; the usual distributions,
among them the binomial, Poisson, exponential, and gamma distributions; the normal
distributions and, more generally, Gaussian measures on separable Banach spaces, with
Fernique's theorem; and products of arbitrarily many probability spaces, which give
independent random variables with given distributions. Among the limit theorems it treats the
strong law of large numbers, with the Glivenko–Cantelli theorem; and the central limit
theorem, with Lindeberg's theorem. Another group of pages treats transition kernels, which
describe the steps of Markov chains; regular conditional distributions, which exist for random
variables with values in a standard Borel space; conditional independence; and the Ionescu
Tulcea theorem on random sequences, which gives the existence of Markov chains with a given
transition kernel on any measurable space. From the theory of stochastic processes the area
treats filtrations and stopping times; martingales, with the optional stopping theorem, Doob's
inequalities, and Doob's convergence theorem; Gaussian processes and processes with
independent increments; Kolmogorov's continuity theorem, which gives a sufficient condition
for a process to have a modification with continuous paths; and Brownian motion, with the
strong Markov property, the reflection principle, and the theorem that almost all its paths
are nowhere differentiable.

[Statistics](#sec-about-statistics) treats posterior distributions, with Bayes's formula for
their densities; and statistical decisions, with the Bayes risk, the minimax risk, and the
theorem that a decision rule has the smallest mean risk with respect to a prior distribution
if, for every observation, its decision minimises the mean loss with respect to the posterior
distribution.

[Quantum theory](#sec-about-quantum-theory) treats the mathematics of quantum information for
finite-dimensional Hilbert spaces: density operators, which describe the states of a system
and form a ball in the case of a qubit; measurements, with the uncertainty relation and
Naimark's theorem; the partial trace, reduced states, and purifications; quantum channels,
with the theorems on their Choi matrices and Kraus operators; and entanglement, with the
criteria of Peres and of the Horodeckis for separable states, dense coding, and
teleportation.

[Information and communication theory,
circuits](#sec-about-information-and-communication-theory) treats prefix-free and uniquely
decodable codes, with Kraft's inequality and the Kraft–McMillan inequality on the lengths of
their words. It also treats the Hamming distance.

Each area can be read on its own, and their subjects meet. Many of the groups
whose universal minimal flows are computed in Dynamical systems and ergodic
theory are Polish groups, among them automorphism groups of countable
structures and of C\*-algebras such as the AF algebras and the Cuntz algebras.
The pages on descriptive set theory rely on those on Polish groups for these
groups and their actions, and study the orbit equivalence relations of the
actions under Borel reducibility.

The other areas that have an introduction hold no further pages so far. Their introductions
list the folders and files of Mathlib on their subjects, by sub-area and subject:
[Numerical analysis](#sec-about-numerical-analysis), [Computer
science](#sec-about-computer-science), [Operations research, mathematical
programming](#sec-about-operations-research), and [Game theory, economics, finance, and other
social and behavioral sciences](#sec-about-game-theory-economics). The introductions of many
of the areas described above have such lists too.