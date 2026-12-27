---
description: "Combinatorics, the area 05-XX of MSC2020 in ModernMath, with double counting, inclusion–exclusion, derangements, Stirling, Bell, Catalan, and Schröder numbers, compositions and partitions of integers, Young diagrams, matroids, block designs, projective planes, tilings, graphs, their degrees, paths, cycles, and connectedness, Eulerian trails, trees, distances in graphs, cliques, colourings, matchings, Tutte's theorem, extremal graph theory, Turán's theorem, Szemerédi's regularity lemma, quivers, directed graphs, multigraphs, hypergraphs, Kőnig's infinity lemma, ends of graphs, Hindman's theorem, the Hales–Jewett theorem, Hall's marriage theorem, the pigeonhole principle, extremal set theory, the combinatorial Nullstellensatz, and semistandard Young tableaux."
---

(sec-about-combinatorics)=
# Combinatorics

This area of [ModernMath](#sec-modernmath) is the area 05-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat, in the sub-area 05Axx Enumerative combinatorics,
[double counting](#sec-double-counting), the [inclusion–exclusion principle](#sec-inclusion-exclusion),
[derangements](#sec-derangements), [Stirling numbers](#sec-stirling-numbers), [Bell numbers](#sec-bell-numbers) and partitions of
sets, [Catalan numbers](#sec-catalan-numbers) with binary trees and Dyck words,
[Schröder numbers](#sec-schroeder-numbers), [compositions of integers](#sec-integer-compositions),
[partitions of integers](#sec-integer-partitions) with Euler's theorem and Glaisher's theorem,
[Euler's pentagonal number theorem](#sec-pentagonal-number-theorem), and [Young diagrams](#sec-young-diagrams); in the sub-area 05Bxx Designs and configurations,
[matroids](#sec-matroids) on finite and infinite sets, their [duality and minors](#sec-matroid-duality-minors),
[closures and flats](#sec-matroid-closure), [circuits](#sec-matroid-circuits), the [rank function](#sec-matroid-rank),
[loops, preimages, and direct sums](#sec-matroid-loops-sums),
[incidence systems and block designs](#sec-incidence-systems-and-designs), [projective planes](#sec-projective-planes) with the
De Bruijn–Erdős theorem on points and lines, and [tiles and tilings](#sec-tiles-and-tilings); in the sub-area 05Cxx Graph theory,
[graphs and the degrees](#sec-graphs-and-degrees) of their vertices,
[walks, paths, and cycles](#sec-walks-paths-cycles) with Kőnig's characterisation of bipartite graphs,
[connected graphs](#sec-connected-graphs) and bridges, [Eulerian trails](#sec-eulerian-trails),
[trees and forests](#sec-trees-and-forests), [distances in graphs](#sec-distance-in-graphs),
[cliques, independent sets, and vertex covers](#sec-cliques-and-independent-sets),
[colourings of graphs](#sec-graph-colourings), [matchings](#sec-matchings-and-tutte-theorem) with Tutte's theorem,
extremal graph theory with [Turán's theorem](#sec-turan-theorem), the
[Andrásfai–Erdős–Sós theorem](#sec-andrasfai-erdos-sos-theorem), the [Erdős–Stone theorem](#sec-erdos-stone-theorem), the
[Zarankiewicz problem](#sec-zarankiewicz-problem), [Szemerédi's regularity lemma](#sec-szemeredi-regularity-lemma), the
[triangle removal lemma](#sec-triangle-removal-lemma), [quivers and directed graphs](#sec-quivers), their
[paths and free categories](#sec-paths-in-quivers), [connected and strongly connected quivers](#sec-connected-quivers),
[arborescences](#sec-arborescences), [coverings of quivers and Schreier graphs](#sec-coverings-of-quivers), the
[digraphs of nonnegative matrices](#sec-digraphs-of-matrices), [multigraphs](#sec-multigraphs),
[edge cuts and bonds](#sec-edge-cuts-and-bonds), [hypergraphs](#sec-hypergraphs),
[Kőnig's infinity lemma](#sec-koenig-infinity-lemma) for graphs, ordered
sets, trees, and sequences of finite sets, and the [ends of infinite graphs](#sec-graph-ends); in the sub-area 05Dxx Extremal combinatorics,
[Hindman's theorem](#sec-hindman-theorem) on finite sums and products,
the [Hales–Jewett theorem](#sec-hales-jewett-theorem) with van der Waerden's theorem on arithmetic
progressions, [Hall's marriage theorem](#sec-hall-marriage-theorem) with Rado's selection
principle and the De Bruijn–Erdős theorem on colourings of infinite graphs, the
[pigeonhole principle](#sec-pigeonhole-principle), extremal set theory with
[Sperner's theorem](#sec-sperner-theorem) on antichains, the
[Kruskal–Katona theorem](#sec-kruskal-katona-theorem) on shadows,
[intersecting families](#sec-intersecting-families) and correlation inequalities, and the
[Vapnik–Chervonenkis dimension](#sec-vapnik-chervonenkis-dimension), and the
[combinatorial Nullstellensatz](#sec-combinatorial-nullstellensatz); and, in the sub-area 05Exx Algebraic combinatorics,
[semistandard Young tableaux](#sec-semistandard-tableaux). Permanent tags assigned in this area begin with L.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the [tree of ModernMath](https://modernmath.com/msc/05-XX/) shows the area with
its sub-areas and subjects. The graphs in which every edge has an inverse edge and the
trees on which groups act are treated in
[groups acting on trees](#sec-groups-acting-on-trees), in the area of group theory, and trees of
finite sequences in [sequence spaces](#sec-sequence-spaces), in the area of general topology. The
[Möbius function of a partially ordered set](#sec-incidence-algebras), which generalises the principle of
inclusion and exclusion, is treated in the area of ordered sets. The
[semigroups of ultrafilters](#sec-ultrafilter-semigroups) that are used for Hindman's theorem are
treated in the area of topological groups.

How much of a directed graph can one reach from an independent set in two steps ([](#sec-outward-quasi-kernels))? On a standard Borel space one must also choose the set or colouring measurably ([](#sec-borel-kernels-and-colourings)). For lattice actions we treat oriented colourings ([](#sec-oriented-lattice-colourings)) and continuous homomorphisms ([](#sec-lattice-graph-homomorphisms)). [](#sec-borel-edge-colourings) concerns colours on edges.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Some of the oldest results of this area are about counting. Montmort found the chances in a game of cards in 1713, and with them the
numbers of derangements {cite:p}`Montmort1713`. Stirling introduced the numbers that bear his name in 1730 (Section 2 of {cite}`Boyadzhiev2012`).
Euler found a formula for the Catalan numbers in 1751 (Section 2 of {cite}`Pak2015`), and Segner proved their recurrence in a
paper that was printed in 1761 {cite:p}`Segner1761`. The theory of partitions of integers begins with Euler as well, whose paper on them was printed in
1753 {cite:p}`Euler1753Partitione`. More is said on the pages about [derangements](#sec-derangements),
[Stirling numbers](#sec-stirling-numbers), [Catalan numbers](#sec-catalan-numbers), and
[partitions of integers](#sec-integer-partitions).

Matroids were introduced by Whitney in 1935 (Section 1 of {cite}`Oxley2003`). The form of the theory for infinite sets on which
the pages of this area rest is due to Higgs, Oxley, and Bruhn, Diestel, Kriesell, Pendavingh, and Wollan (Introduction of
{cite}`BruhnEtAl2013`). More is said on the page about [matroids](#sec-matroids).

The question whether there are Steiner systems with given parameters goes back to work of Plücker, Kirkman, and Steiner between 1835 and
1853 (Section 1 of {cite}`Keevash2014`). De Bruijn and Erdős proved their theorem on points and lines in 1948
{cite:p}`DeBruijnErdos1948`. The diagrams of partitions go back to Ferrers and Sylvester, and tableaux were introduced by Alfred Young
(Section I.1, Notes and references of {cite}`Macdonald1995`). More is said on the pages about
[block designs](#sec-incidence-systems-and-designs), [projective planes](#sec-projective-planes),
[Young diagrams](#sec-young-diagrams), and [semistandard tableaux](#sec-semistandard-tableaux).

The oldest theorem on graphs in this area is Euler's theorem on the bridges of Königsberg, printed in
1741 {cite:p}`Euler1741`. It was proved completely by Hierholzer in 1873 {cite:p}`Hierholzer1873`. Trees
got their name from Cayley in 1857 {cite:p}`Cayley1857`. The histories are told on the pages about
[Eulerian trails](#sec-eulerian-trails) and [trees and forests](#sec-trees-and-forests). The theory of
colourings began with the four colour problem, which was raised by Francis Guthrie in 1852
(Chapter 5, notes of {cite}`Diestel2025`). Tutte's theorem on perfect matchings is from 1947 (Theorem IV of
{cite}`Tutte1947`). More is said on
the pages about [colourings](#sec-graph-colourings) and [matchings](#sec-matchings-and-tutte-theorem).

Extremal graph theory goes back to Turán's theorem of 1941 (Chapter 23, Section 1.1 of {cite}`HandbookCombinatorics1995`).
Erdős and Stone proved their theorem in 1946 {cite:p}`ErdosStone1946`, and Erdős and Simonovits derived the Turán density of
every graph from it in 1966 {cite:p}`ErdosSimonovits1966`. The regularity lemma was found by Szemerédi in the 1970s, for a
theorem on arithmetic progressions (Section 7.7 of {cite}`Diestel2025`). More is said on the pages about
[Turán's theorem](#sec-turan-theorem), the [Erdős–Stone theorem](#sec-erdos-stone-theorem), and
[Szemerédi's regularity lemma](#sec-szemeredi-regularity-lemma).

Quivers got their name from Gabriel in 1972, in a paper on linear representations (Section 1.1 of {cite}`Gabriel1972`), and coverings of
graphs were used by Stallings in 1983 for the study of free groups {cite:p}`Stallings1983`. The word hypergraph was suggested by Berge in
1966 (Chapter 7, Section 1.1 of {cite}`HandbookCombinatorics1995`). More is said on the pages about [quivers](#sec-quivers),
[coverings of quivers](#sec-coverings-of-quivers), and [hypergraphs](#sec-hypergraphs).

Infinite graphs were introduced by Dénes Kőnig in 1916, in a paper on graphs and their
applications to determinants and to set theory {cite:p}`Koenig1916`. The infinity lemma, which
passes from the finite to the infinite, appeared in a paper of 1926 {cite:p}`Koenig1926` and is
the subject of one of 1927, which applies it to covering theorems, to the colouring of infinite
maps, to lines of descent, and to games such as chess {cite:p}`Koenig1927`. Its history is told in
[](#sec-koenig-infinity-lemma). Freudenthal studied the ends of countable, locally finite graphs in 1944
{cite:p}`Freudenthal1944`, and Halin those of arbitrary graphs in 1964 {cite:p}`Halin1964`; more is said in
[](#sec-graph-ends).

Hall's marriage theorem was found by Philip Hall in 1935 for finitely many sets (Theorem 1 of
{cite}`Hall1935`). In 1927 van der Waerden proved his theorem on arithmetic progressions
{cite:p}`VanDerWaerden1927`, which Hales and Jewett derived in 1963 from a theorem on words
(Section 2 of {cite}`HalesJewett1963`). Hindman's theorem on finite sums is from 1974 {cite:p}`Hindman1974`.
The histories of these theorems are told on the pages about
[Hall's marriage theorem](#sec-hall-marriage-theorem),
[the Hales–Jewett theorem](#sec-hales-jewett-theorem), and
[Hindman's theorem](#sec-hindman-theorem).

The first result of extremal set theory is Sperner's theorem of 1928 {cite:p}`Sperner1928`. Erdős,
Ko, and Rado proved their theorem on intersecting families in 1938 and published it in 1961
{cite:p}`ErdosKoRado1961`, and the theorem on shadows is due to Kruskal in 1963
({cite}`Kruskal1963`; Chapter 24, p. 1296 of {cite}`HandbookCombinatorics1995`) and Katona in 1968 (Theorem 1, p. 189 of {cite}`Katona1968`). The bound for the size of a family of
given Vapnik–Chervonenkis dimension was found several times around 1970, among others by Sauer
{cite:p}`Sauer1972`. Alon published the combinatorial Nullstellensatz in 1999 {cite:p}`Alon1999`. More is said on the pages about [Sperner's theorem](#sec-sperner-theorem),
[intersecting families](#sec-intersecting-families), the
[Kruskal–Katona theorem](#sec-kruskal-katona-theorem), the
[Vapnik–Chervonenkis dimension](#sec-vapnik-chervonenkis-dimension), and the
[combinatorial Nullstellensatz](#sec-combinatorial-nullstellensatz).

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**05-XX**](https://modernmath.com/msc/05-XX/) Combinatorics: [`Mathlib/Combinatorics`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics)
* [**05Axx**](https://modernmath.com/msc/05Axx/) Enumerative combinatorics: [`Mathlib/Combinatorics/Enumerative`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Enumerative)
  * [**05A05**](https://modernmath.com/msc/05A05/) Permutations, words, matrices: [`Mathlib/Combinatorics/Derangements`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Derangements)
  * [**05A10**](https://modernmath.com/msc/05A10/) Factorials, binomial coefficients, combinatorial functions: [`Mathlib/Data/Nat/Choose`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Data/Nat/Choose), [`Mathlib/Data/Nat/Factorial`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Data/Nat/Factorial), [`Mathlib/RingTheory/Polynomial/Pochhammer.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/Polynomial/Pochhammer.lean)
  * [**05A15**](https://modernmath.com/msc/05A15/) Exact enumeration problems, generating functions: [`Mathlib/Combinatorics/Enumerative/Catalan`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Enumerative/Catalan), [`Mathlib/Combinatorics/Enumerative/DyckWord.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Enumerative/DyckWord.lean), [`Mathlib/Combinatorics/Enumerative/Schroder.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Enumerative/Schroder.lean), [`Mathlib/Data/Sym/Card.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Data/Sym/Card.lean)
  * [**05A17**](https://modernmath.com/msc/05A17/) Combinatorial aspects of partitions of integers: [`Mathlib/Combinatorics/Enumerative/Partition`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Enumerative/Partition), [`Mathlib/Combinatorics/Enumerative/Composition.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Enumerative/Composition.lean)
  * [**05A18**](https://modernmath.com/msc/05A18/) Partitions of sets: [`Mathlib/Combinatorics/Enumerative/Bell.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Enumerative/Bell.lean)
  * [**05A19**](https://modernmath.com/msc/05A19/) Combinatorial identities, bijective combinatorics: [`Mathlib/Combinatorics/Enumerative/DoubleCounting.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Enumerative/DoubleCounting.lean), [`Mathlib/Combinatorics/Enumerative/InclusionExclusion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Enumerative/InclusionExclusion.lean)
* [**05Bxx**](https://modernmath.com/msc/05Bxx/) Designs and configurations
  * [**05B05**](https://modernmath.com/msc/05B05/) Combinatorial aspects of block designs: [`Mathlib/Combinatorics/Design`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Design)
  * [**05B25**](https://modernmath.com/msc/05B25/) Combinatorial aspects of finite geometries: [`Mathlib/Combinatorics/Configuration.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Configuration.lean)
  * [**05B35**](https://modernmath.com/msc/05B35/) Combinatorial aspects of matroids and geometric lattices: [`Mathlib/Combinatorics/Matroid`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Matroid)
  * [**05B45**](https://modernmath.com/msc/05B45/) Combinatorial aspects of tessellation and tiling problems: [`Mathlib/Combinatorics/Tiling`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Tiling)
* [**05Cxx**](https://modernmath.com/msc/05Cxx/) Graph theory: [`Mathlib/Combinatorics/SimpleGraph`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph), [`Mathlib/Combinatorics/Graph`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Graph)
  * [**05C05**](https://modernmath.com/msc/05C05/) Trees: [`Mathlib/Combinatorics/SimpleGraph/Acyclic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Acyclic.lean), [`Mathlib/Combinatorics/Quiver/Arborescence.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Quiver/Arborescence.lean)
  * [**05C07**](https://modernmath.com/msc/05C07/) Vertex degrees: [`Mathlib/Combinatorics/SimpleGraph/DegreeSum.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/DegreeSum.lean)
  * [**05C12**](https://modernmath.com/msc/05C12/) Distance in graphs: [`Mathlib/Combinatorics/SimpleGraph/Metric.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Metric.lean), [`Mathlib/Combinatorics/SimpleGraph/Diam.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Diam.lean)
  * [**05C15**](https://modernmath.com/msc/05C15/) Coloring of graphs and hypergraphs: [`Mathlib/Combinatorics/SimpleGraph/Coloring`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Coloring)
  * [**05C20**](https://modernmath.com/msc/05C20/) Directed graphs (digraphs), tournaments: [`Mathlib/Combinatorics/Digraph`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Digraph), [`Mathlib/Combinatorics/Quiver`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Quiver)
  * [**05C25**](https://modernmath.com/msc/05C25/) Graphs and abstract algebra (groups, rings, fields, etc.): [`Mathlib/Combinatorics/SimpleGraph/Cayley.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Cayley.lean), [`Mathlib/Combinatorics/SimpleGraph/Circulant.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Circulant.lean), [`Mathlib/Combinatorics/Quiver/Schreier.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Quiver/Schreier.lean)
  * [**05C35**](https://modernmath.com/msc/05C35/) Extremal problems in graph theory: [`Mathlib/Combinatorics/SimpleGraph/Extremal`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Extremal), [`Mathlib/Combinatorics/SimpleGraph/Regularity`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Regularity), [`Mathlib/Combinatorics/SimpleGraph/Triangle`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Triangle), [`Mathlib/Combinatorics/Extremal`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Extremal)
  * [**05C38**](https://modernmath.com/msc/05C38/) Paths and cycles: [`Mathlib/Combinatorics/SimpleGraph/Walk`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Walk), [`Mathlib/Combinatorics/SimpleGraph/Paths.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Paths.lean), [`Mathlib/Combinatorics/SimpleGraph/Girth.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Girth.lean), [`Mathlib/Combinatorics/SimpleGraph/CycleGraph.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/CycleGraph.lean)
  * [**05C40**](https://modernmath.com/msc/05C40/) Connectivity: [`Mathlib/Combinatorics/SimpleGraph/Connectivity`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Connectivity), [`Mathlib/Combinatorics/Graph/Connected`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Graph/Connected)
  * [**05C45**](https://modernmath.com/msc/05C45/) Eulerian and Hamiltonian graphs: [`Mathlib/Combinatorics/SimpleGraph/Hamiltonian.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Hamiltonian.lean), [`Mathlib/Combinatorics/SimpleGraph/Hamiltonian`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Hamiltonian), [`Mathlib/Combinatorics/SimpleGraph/Trails.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Trails.lean)
  * [**05C50**](https://modernmath.com/msc/05C50/) Graphs and linear algebra (matrices, eigenvalues, etc.): [`Mathlib/Combinatorics/SimpleGraph/AdjMatrix.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/AdjMatrix.lean), [`Mathlib/Combinatorics/SimpleGraph/LapMatrix.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/LapMatrix.lean), [`Mathlib/Combinatorics/SimpleGraph/IncMatrix.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/IncMatrix.lean)
  * [**05C60**](https://modernmath.com/msc/05C60/) Isomorphism problems in graph theory (reconstruction conjecture, etc.) and homomorphisms (subgraph embedding, etc.): [`Mathlib/Combinatorics/SimpleGraph/Copy.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Copy.lean), [`Mathlib/Combinatorics/SimpleGraph/Maps.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Maps.lean)
  * [**05C62**](https://modernmath.com/msc/05C62/) Graph representations (geometric and intersection representations, etc.): [`Mathlib/Combinatorics/SimpleGraph/UnitDistance`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/UnitDistance)
  * [**05C63**](https://modernmath.com/msc/05C63/) Infinite graphs: [`Mathlib/Combinatorics/SimpleGraph/Ends`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Ends)
  * [**05C65**](https://modernmath.com/msc/05C65/) Hypergraphs: [`Mathlib/Combinatorics/Hypergraph`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Hypergraph)
  * [**05C69**](https://modernmath.com/msc/05C69/) Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.): [`Mathlib/Combinatorics/SimpleGraph/Clique.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Clique.lean), [`Mathlib/Combinatorics/SimpleGraph/VertexCover.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/VertexCover.lean)
  * [**05C70**](https://modernmath.com/msc/05C70/) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.): [`Mathlib/Combinatorics/SimpleGraph/Matching.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Matching.lean), [`Mathlib/Combinatorics/SimpleGraph/Tutte.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Tutte.lean), [`Mathlib/Combinatorics/SimpleGraph/Hall.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Hall.lean)
  * [**05C76**](https://modernmath.com/msc/05C76/) Graph operations (line graphs, products, etc.): [`Mathlib/Combinatorics/SimpleGraph/LineGraph.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/LineGraph.lean), [`Mathlib/Combinatorics/SimpleGraph/Prod.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Prod.lean), [`Mathlib/Combinatorics/SimpleGraph/Sum.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Sum.lean)
* [**05Dxx**](https://modernmath.com/msc/05Dxx/) Extremal combinatorics
  * [**05D05**](https://modernmath.com/msc/05D05/) Extremal set theory: [`Mathlib/Combinatorics/SetFamily`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SetFamily), [`Mathlib/Combinatorics/KatonaCircle.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/KatonaCircle.lean), [`Mathlib/Combinatorics/Colex.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Colex.lean)
  * [**05D10**](https://modernmath.com/msc/05D10/) Ramsey theory: [`Mathlib/Combinatorics/HalesJewett.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/HalesJewett.lean), [`Mathlib/Combinatorics/Hindman.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Hindman.lean)
  * [**05D15**](https://modernmath.com/msc/05D15/) Transversal (matching) theory: [`Mathlib/Combinatorics/Hall`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Hall)
  * [**05D40**](https://modernmath.com/msc/05D40/) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.): [`Mathlib/Combinatorics/Nullstellensatz.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Nullstellensatz.lean)
* [**05Exx**](https://modernmath.com/msc/05Exx/) Algebraic combinatorics
  * [**05E05**](https://modernmath.com/msc/05E05/) Symmetric functions and generalizations: [`Mathlib/RingTheory/MvPolynomial/Symmetric`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/MvPolynomial/Symmetric)
  * [**05E10**](https://modernmath.com/msc/05E10/) Combinatorial aspects of representation theory: [`Mathlib/Combinatorics/Young`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Young)
  * [**05E30**](https://modernmath.com/msc/05E30/) Association schemes, strongly regular graphs: [`Mathlib/Combinatorics/SimpleGraph/StronglyRegular.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/StronglyRegular.lean)
% end mathlib
