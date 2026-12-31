---
description: "Order, lattices, and ordered algebraic structures, including the Möbius function of a partially ordered set, Galois connections, closure operators, transfer systems, fixed points of monotone maps on complete lattices, partially ordered and lattice-ordered groups, ordered rings, and lattice-ordered rings."
---

(sec-about-order)=
# Order, lattices, ordered algebraic structures

This area of [ModernMath](#sec-modernmath) is the area 06-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/06-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with A; items that already had a tag
keep it.

* [06Axx Ordered sets](https://modernmath.com/msc/06Axx/): the Möbius function of a
  partially ordered set with its incidence algebra, Galois connections, closure
  operators, partial automorphisms of finite ordered sets, and transfer systems.
* [06Bxx Lattices](https://modernmath.com/msc/06Bxx/): the fixed points of monotone
  self-maps of complete lattices, with the Knaster–Tarski theorem and Kleene's fixed
  point theorem.
* [06Cxx Modular lattices, complemented lattices](https://modernmath.com/msc/06Cxx/):
  modular and semimodular lattices, geometric lattices, complemented and
  orthocomplemented lattices, and continuous geometries.
* [06Dxx Distributive lattices](https://modernmath.com/msc/06Dxx/): distributive
  lattices and their representation, complete distributivity, Heyting algebras and
  frames, MV-algebras, De Morgan algebras, and the duality of lattices.
* [06Exx Boolean algebras (Boolean rings)](https://modernmath.com/msc/06Exx/): structure
  theory, chain conditions and completeness, Stone spaces, Boolean rings, Boolean
  functions, and Boolean algebras with additional operations.
* [06Fxx Ordered structures](https://modernmath.com/msc/06Fxx/): partially ordered,
  bi-ordered, and Archimedean groups, convex subgroups, Chehata's group, lattice-ordered
  groups, ordered rings, and lattice-ordered rings.

Partial orders, chains, and Zorn's lemma are on the page about
[ordinals](#sec-ordinals), in the area Mathematical logic and foundations.
The one-sided orders on groups, [left-orderable groups](#sec-left-orderable)
and what follows them, are in the area
[Group theory and generalizations](#sec-about-group-theory);
[orders and zero divisors in group rings](#sec-group-rings) are in the area
[Associative rings and algebras](#sec-about-associative-rings); and
[ordered fields](#sec-ordered-fields) and
[real closed fields](#sec-real-closed) are in the area
[Field theory and polynomials](#sec-about-field-theory).

**Conventions.** Groups are written multiplicatively, with identity $1$,
except that abelian groups may be written additively. An order on a group $G$
is a strict total order $<$ of its elements; it is a *bi-order* if $g<h$
implies $fg<fh$ and $gf<hf$ for all $f,g,h\in G$. The *positive cone* of an
order is the set of elements greater than $1$, without the identity. For a
partial order $\leq$ we write $G^+=\{g\in G : g\geq1\}$, with the identity. Rings are not assumed to be
commutative or to have an identity; in [](#sec-ordered-rings) and [](#sec-l-rings)
they are not assumed to be
associative either, unless a statement says so. Fields are commutative;
elsewhere *field* is also used for what is called a division ring here.
On the pages on [Galois connections](#sec-galois-connections), [closure operators](#sec-closure-operators), and [fixed points on complete lattices](#sec-complete-lattice-fixed-points),
a map between partially ordered sets is monotone in the sense of
{prf:ref}`def-monotone-map`, and the least and greatest elements of a complete lattice are written $0$ and $1$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The oldest results of this area concern magnitudes, which can be compared and added. Hölder's
axioms of 1901 lead to the additive group of the real numbers {cite:p}`Hoelder1901`, and Hahn
determined in 1907 the systems of magnitudes that do not satisfy the axiom of Archimedes
{cite:p}`Hahn1907`. Hilbert had used ordered systems of numbers, commutative or not, in the
foundations of geometry {cite:p}`Hilbert1899`. Lattice orders on abelian groups go back to
Dedekind, who in 1897 studied groups with an operation that behaves like the greatest common
divisor {cite:p}`Dedekind1897`.

Partially ordered groups became a subject of their own around 1940. Lorenzen's theory of ideals
of 1939 {cite:p}`Lorenzen1939` and Clifford's paper on partially ordered abelian groups
{cite:p}`Clifford1940` came from divisibility; the partially ordered spaces of Riesz
{cite:p}`Riesz1940` and Kantorovich {cite:p}`Kantorovich1937` came from functional analysis. In
1942 Birkhoff gave the general theory of lattice-ordered groups {cite:p}`Birkhoff1942`. Ordered
groups that need not be commutative were studied in the same decade by Levi {cite:p}`Levi1942`,
Šimbireva {cite:p}`Simbireva1947`, Iwasawa {cite:p}`Iwasawa1948`, and B. H. Neumann
{cite:p}`Neumann1949`. In 1963 Holland represented the lattice-ordered groups by permutations of
chains {cite:p}`Holland1963`. The orders of fields had been treated by Artin and Schreier in
1927 {cite:p}`ArtinSchreier1927`, and lattice-ordered rings by Birkhoff and Pierce in 1956
{cite:p}`BirkhoffPierce1956`.

The Möbius function of a partially ordered set was found by Weisner in 1935
{cite:p}`Weisner1935`, and Rota's paper of 1964 began its systematic use in combinatorics (Notes to Chapter 3 of {cite}`Stanley2012`). More is
said on the page about [incidence algebras](#sec-incidence-algebras).

Fuchs collected the theory of ordered algebraic structures in a book of 1963 {cite:p}`Fuchs1963`,
which also records who proved what, and on which most pages of this area rest. The pages on groups follow the later books
of Glass {cite:p}`Glass1999`, on partially ordered groups, and of Clay and Rolfsen
{cite:p}`ClayRolfsen2016`, on ordered groups and their role in topology, as well. The set $G^+$
is defined as in the books of Fuchs and Glass. Fuchs does not assume rings to be associative
(Chapter VI, Section 1 of {cite}`Fuchs1963`), and uses the word field for a division ring.

Ore treated closure operations on partially ordered sets, and Galois connexions in the order-inverting form, in 1944
(Section 1, p. 494, and Section 2, pp. 495–496 of {cite}`Ore1944`). An increasing self-map of a complete lattice has a
complete lattice of fixed points, by Tarski's theorem of 1955 (Theorem 1, pp. 286–288 of {cite}`Tarski1955`). More is
said on the pages on [Galois connections](#sec-galois-connections), [closure operators](#sec-closure-operators), and
[fixed points on complete lattices](#sec-complete-lattice-fixed-points).
