---
description: "General topology, including topological spaces, filters, subspaces, products and quotients, gluing, continuous and open maps, local homeomorphisms, separation axioms, Urysohn's lemma and Tietze's theorem, compact, locally compact, and paracompact spaces, partitions of unity, proper maps, the one-point and Stone–Čech compactifications, connected, path-connected, and totally disconnected spaces, locally constant maps, irreducible, sober, and Noetherian spaces, constructible sets, linearly ordered spaces, closed orders, monotone maps, the Scott and Lawson topologies, Priestley spaces, Alexandrov-discrete spaces, topological lattices, spectral spaces, extremally disconnected spaces, the small inductive dimension, indecomposable and chainable continua, the pseudo-arc, metric spaces, complete and compact metric spaces, uniform spaces and their completions, uniform convergence, equicontinuity and compact sets of continuous maps, the compact-open topology, the Stone–Weierstrass theorem, ideals of continuous functions, semicontinuous functions, functions with locally finite support, set-valued maps and continuous selections, spaces of sequences and trees, Polish and compact metrizable spaces, Baire category, perfect sets, automatic continuity, and the topology of operator images."
---

(sec-about-general-topology)=
# General topology

This area of [ModernMath](#sec-modernmath) is the area 54-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/54-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with J; items that already had a tag
keep it.

* [54Axx Generalities in topology](https://modernmath.com/msc/54Axx/): topological
  spaces and derived sets, the comparison of topologies, the convergence of filters, and
  uniform convergence.
* [54Bxx Basic constructions in general topology](https://modernmath.com/msc/54Bxx/):
  subspaces, products and sums, quotient spaces, coherent topologies and gluing, and the
  Vietoris topology on sets of subsets.
* [54Cxx Maps and general types of topological spaces defined by maps](https://modernmath.com/msc/54Cxx/):
  continuous, open, closed, strict, and proper maps, local homeomorphisms, the extension
  of maps from dense subspaces, semicontinuous functions, function spaces with the
  Arzelà–Ascoli theorem and the compact-open topology, the Stone–Weierstrass theorem,
  and set-valued maps.
* [54Dxx Fairly general properties of topological spaces](https://modernmath.com/msc/54Dxx/):
  connected and locally connected spaces, the separation axioms with Urysohn's lemma and
  Tietze's theorem, Lindelöf and paracompact spaces, compact and locally compact spaces
  with Tychonoff's theorem, compactifications, compactly generated and sequential
  spaces, countability axioms, and spaces of ultrafilters.
* [54Exx Topological spaces with richer structures](https://modernmath.com/msc/54Exx/):
  uniform spaces with their completions, metric spaces with their maps, compact and
  complete metric spaces, the Hausdorff and the Gromov–Hausdorff distance, metrizable
  and Polish spaces, and Baire category.
* [54Fxx Special properties of topological spaces](https://modernmath.com/msc/54Fxx/):
  order topologies, closed orders, monotone maps, topologies on preordered sets with the
  Scott and Lawson topologies, Priestley spaces, chainable and indecomposable continua
  with the pseudo-arc, its continuous decompositions, and its homeomorphisms, arcs and curves of
  pseudo-arcs, and zero-dimensional spaces with the small inductive dimension.
* [54Gxx Peculiar topological spaces](https://modernmath.com/msc/54Gxx/): extremally
  disconnected spaces, and scattered spaces with the Cantor–Bendixson derivatives.
* [54Hxx Connections of general topology with other structures, applications](https://modernmath.com/msc/54Hxx/):
  perfect sets and the Cantor set, the topology of operator images, spectral spaces,
  automatic continuity for Polish groups, topological lattices, and Banach's fixed-point
  theorem.
* [54Jxx Nonstandard topology](https://modernmath.com/msc/54Jxx/).

The pages on convergence and compactness use the
[filters and ultrafilters](#sec-ultraproducts-compactness) of the area Mathematical logic and
foundations. [](#sec-baire-category), [](#sec-sequence-spaces), [](#sec-polish-spaces), and
[](#sec-perfect-sets) set up the spaces and the notions of size of descriptive set theory, in
the area [Mathematical logic and foundations](#sec-about-mathematical-logic), and
[](#sec-automatic-continuity) belongs with the Polish groups of the area
[Topological groups, Lie groups](#sec-about-topological-groups). The area
[Functional analysis](#sec-about-functional-analysis) uses the Baire category theorem
({prf:ref}`thm-baire-category`), and the open mapping theorem for Polish groups
({prf:ref}`cor-open-mapping`) contains the open mapping theorem for separable Banach spaces.
[](#sec-compact-metrizable-classification) measures homeomorphism by the Borel reducibility of
the area Mathematical logic and foundations, and it continues the
[classification of Polish metric spaces](#sec-polish-metric-spaces) there. The operator images
of [](#sec-operator-image-topology) are the [Fréchet subspaces](#sec-operator-ranges) of the
area Mathematical logic and foundations, seen with the topology inherited from their targets.

**Conventions.** Filters are as in {prf:ref}`def-ultrafilter` and may be
improper, and of two topologies on one set the finer has more open sets.
Regular, completely regular, and normal spaces need not be $T_1$ spaces, and compact,
countably compact, sequentially compact, locally compact, and paracompact spaces need not
be Hausdorff spaces. Uniform spaces need not be Hausdorff spaces, either.
The Krull dimension of the empty space is $-\infty$, and its small inductive dimension is $-1$.
Lindelöf spaces need not be regular spaces. Countable sets are finite or equinumerous
with $\mathbb{N}$ ({prf:ref}`def-cardinality`), and sequences are indexed by
$\mathbb{N}$.
$\mathbb{N}=\{0,1,2,\dots\}$, and the Baire space
$\mathbb{N}^{\mathbb{N}}$ carries the product of the discrete topologies. A
Polish space is a separable, completely metrizable topological space.
Topological groups are Hausdorff. In [](#sec-automatic-continuity), the
identity of a group $G$ is $1_G$, and an isomorphism of topological groups is
an algebraic isomorphism that is also a homeomorphism.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Limit points and closed sets were first studied by Cantor, for sets of points of Euclidean
spaces, and perfect sets were defined in 1883 {cite:p}`Cantor1883`. The decomposition of a
closed set into a perfect and a countable set, with the derived sets iterated along the
ordinals, took its final form in the same year with a correction by Bendixson
{cite:p}`Bendixson1883`. In 1906 Fréchet passed to abstract sets with convergent sequences or
with a distance {cite:p}`Frechet1906`. Topological spaces are due to Hausdorff, who founded them
in 1914 on axioms for the neighbourhoods of points and developed with them the theory of
subspaces, continuous maps, countability, and connectedness {cite:p}`Hausdorff1914`. Kuratowski
gave axioms for the closure in 1922 {cite:p}`Kuratowski1922Closure`, and Alexandroff for the
open sets in 1925 {cite:p}`Alexandroff1925`. Tychonoff introduced the product topology for
infinitely many factors, in papers of 1930 {cite:p}`Tychonoff1930` and 1935
{cite:p}`Tychonoff1935Fixpunkt`, Baer and Levi defined quotient spaces in general in 1932
{cite:p}`BaerLevi1932`, and Cartan introduced filters in 1937 {cite:p}`Cartan1937`. The first
edition of Bourbaki's book, of 1940, built the theory on these notions {cite:p}`Bourbaki1940`.

Compact spaces, as they are defined here, were found independently by Vietoris in 1921
{cite:p}`Vietoris1921` and by Alexandroff and Urysohn in 1923 {cite:p}`AlexandroffUrysohn1923`.
Separation became a subject of its own in the same years: Tietze stated the axiom of normality
in 1923 {cite:p}`Tietze1923`, and Urysohn's lemma appeared in 1925 {cite:p}`Urysohn1925`. Čech
{cite:p}`Cech1937` and M. H. Stone {cite:p}`Stone1937` constructed the largest compactification
of a completely regular space in 1937, and Dieudonné introduced paracompact spaces in 1944
{cite:p}`Dieudonne1944`.

Osgood in 1897 {cite:p}`Osgood1897` and Baire in 1899 {cite:p}`Baire1899` proved the category
theorem for the line and for Euclidean spaces, and Hausdorff proved it for complete metric
spaces in 1914. Alexandroff described the completely metrizable subspaces in 1924, for separable
spaces {cite:p}`Alexandroff1924Premiere`. Urysohn determined the metrizable spaces among the
compact Hausdorff spaces in 1924, as the second countable ones {cite:p}`Urysohn1924`, and among
the second countable Hausdorff spaces in a paper of 1925, as the normal ones
{cite:p}`Urysohn1925a`; Tychonoff showed that regularity is enough {cite:p}`Tychonoff1926`.
Banach proved the open mapping theorem for Polish groups in 1931 {cite:p}`Banach1931`, and
Pettis proved in 1950 the theorem on sets with the Baire property from which automatic
continuity follows {cite:p}`Pettis1950`. Gleason determined the projective compact Hausdorff
spaces in 1958 {cite:p}`Gleason1958`. Later subjects are the topology of operator images, which
Banakh, Dobrowolski, and Plichko studied in 2000 {cite:p}`BDP2000` and Lupini in a preprint of
2026 that has not been refereed {cite:p}`LupiniOperatorImages2026`, and the complexity of
homeomorphism of compact metrizable spaces, which Zielinski determined in 2016
{cite:p}`Zielinski2016`.

In the theory of metric spaces Hausdorff also introduced, in 1914, the completion and a distance
for the sets of a space {cite:p}`Hausdorff1914`, and Vietoris defined in 1922 a topology on sets
of closed subsets {cite:p}`Vietoris1922`, which Michael studied in general in 1951
{cite:p}`Michael1951`. The survey of Kolmogorov and Tikhomirov of 1959 presents the theory of
covering numbers {cite:p}`KolmogorovTikhomirov1959`. A distance between compact metric spaces
was defined by Edwards in 1975 {cite:p}`Edwards1975` and, in another form, by Gromov in 1981
{cite:p}`Gromov1981`. Uniform spaces, which extend uniform continuity and completeness beyond
metric spaces, are due to Weil, in a note of 1936 {cite:p}`Weil1936` and a memoir of 1937 (notes to
Section 8.1 of {cite}`Engelking1989`; notes to Section 35, p. 316 of {cite}`Willard1970`). Monna
introduced non-Archimedean uniformities in 1950 (Definition 4, p. 481 of {cite}`Monna1950`; p. 21 of
{cite}`vanRooij1970`). The study of spaces of maps is older: Ascoli introduced equicontinuity in
1883 and characterised the compact sets of continuous functions (Historical Note to Chapter X, p.
347 of {cite}`Bourbaki1989b`). Fox defined the compact-open topology in 1945 (pp. 429–430 of
{cite}`Fox1945`; notes to Section 3.4 of {cite}`Engelking1989`). In 1937 Stone extended
Weierstrass's theorem of 1885 on the approximation of functions by polynomials
{cite:p}`Weierstrass1885` to compact Hausdorff spaces, and determined the closed ideals of their
rings of continuous functions (Theorems 82 and 85 of {cite}`Stone1937`). Linearly ordered sets are
examples of topological spaces in Hausdorff's book of 1914 (Chapter VII, p. 214 of
{cite}`Hausdorff1914`). Topological spaces with a closed order were studied by Nachbin, in notes of
1948 and a thesis of 1950 {cite:p}`Nachbin1965`. Baire introduced semicontinuous functions in 1899,
for real functions of several real variables (§§5–7, pp. 6–7 of {cite}`Baire1899`), and Michael
proved the theorem on continuous selections of set-valued maps in 1956 (Theorem 3.2'' of
{cite}`Michael1956`). The small inductive dimension was defined by Urysohn in 1922 and by Menger in
1923 (notes to Section 1.1 of {cite}`Engelking1978`). Stone represented distributive lattices by the
compact open sets of certain $T_0$ spaces in 1937 (Theorem 15 of {cite}`Stone1937Lattices`).
Priestley represented them by ordered topological spaces in 1970 {cite:p}`Priestley1970`, and Scott
defined his topology in a paper of 1972 on continuous lattices {cite:p}`Scott1972`. For algebraic
varieties with the Zariski topology, Serre considered irreducible spaces and the descending chain
condition for closed sets in 1955 (no. 30 of {cite}`Serre1955`), and Grothendieck treated
irreducible and Noetherian spaces and generic points in 1960 (Chapitre 0, §2 of {cite}`EGAI`) and
constructible sets in 1961 (Chapitre 0, §9 of {cite}`EGAIII1`). In 1969 Hochster showed that the
spectral spaces are the spaces of prime ideals of commutative rings (Theorem 6 of
{cite}`Hochster1969`).

The pages on spaces, maps, and constructions follow mainly Bourbaki (Chapter I of
{cite}`Bourbaki1989`) and Engelking (Sections 1.1–1.6 and 2.1–2.4 of {cite}`Engelking1989`).
Those on countability, separation, compactness, and compactifications also use Kelley (Chapters
1, 2, 4, and 5 of {cite}`Kelley1975`), Willard (Sections 13–15, 18–20, and 43 of
{cite}`Willard1970`), and Engelking (Chapter 3 of {cite}`Engelking1989`), and
[](#sec-separated-maps) begins as in the Stacks Project {cite:p}`StacksProject`. The pages on
connectedness follow Bourbaki (Chapter I, §11 of {cite}`Bourbaki1989`), Hausdorff (Chapter VII,
§7 of {cite}`Hausdorff1914`), Willard (Section 27 of {cite}`Willard1970`), and Engelking (Chapter
6 of {cite}`Engelking1989`), whose Section 6.2 is also the source for zero-dimensional spaces.
[](#sec-metric-spaces), [](#sec-bounded-sets-proper-spaces), [](#sec-complete-metric-spaces),
[](#sec-compact-metric-spaces), [](#sec-metric-completion), [](#sec-metrizable-spaces), and
[](#sec-completely-metrizable-spaces) follow Chapter 4 of Engelking's book, the first of the
last two also Chapter 6 of Kelley's, and [](#sec-derived-sets) follows Section 1.3 of
Engelking's. [](#sec-cantor-bendixson) follows Section 6.C of the book of Kechris
{cite:p}`Kechris1995`. [](#sec-gluing-metric-spaces) and [](#sec-gromov-hausdorff) follow
Chapter I.5 of the book of Bridson and Haefliger {cite:p}`BridsonHaefliger1999`. The meaning of
an isomorphism of topological groups is as in Becker and Kechris (Section 1.2 of
{cite}`BeckerKechris1996`). The pages on uniform spaces follow Bourbaki (Chapter II of
{cite}`Bourbaki1989`), Kelley (Chapter 6 of {cite}`Kelley1975`), and Engelking (Chapter 8 of
{cite}`Engelking1989`), those on uniform convergence and spaces of maps follow Bourbaki (Chapter
X of {cite}`Bourbaki1989b`), Kelley (Chapter 7 of {cite}`Kelley1975`), and Engelking (Section
3.4 of {cite}`Engelking1989`), those on algebras of continuous functions also use Conway
{cite:p}`Conway1985`, those on linearly ordered spaces follow Munkres (Sections 14, 16, 24, and 27
of {cite}`Munkres2000`), Engelking, and Bourbaki, those on topologies defined by an order and
on topological lattices follow Gierz, Hofmann, Keimel, Lawson, Mislove, and Scott
{cite:p}`GierzEtAl2003`, those on irreducible, sober,
Noetherian, and spectral spaces and on constructible sets follow Grothendieck {cite:p}`EGAI`,
{cite:p}`EGAIII1`, Hochster {cite:p}`Hochster1969`, the Stacks Project, and Goubault-Larrecq
{cite:p}`GoubaultLarrecq2013`, the one on the small inductive dimension follows another book of
Engelking (Section 1.1 of {cite}`Engelking1978`), the one on set-valued maps follows Aliprantis
and Border (Chapter 17 of {cite}`AliprantisBorder2006`), and
[](#sec-non-archimedean-uniformities) follows papers of van Rooij
{cite:p}`vanRooij1970` and Windisch {cite:p}`Windisch2021`. Each page gives its own history.
