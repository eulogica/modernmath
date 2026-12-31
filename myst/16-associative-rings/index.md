---
description: "Noncommutative algebra and associative rings, including modules and their rank, radicals, simple algebras, orders, rings of fractions, free products of algebras, group rings, and semirings."
---

(sec-about-associative-rings)=
# Associative rings and algebras

This area of [ModernMath](#sec-modernmath) is the area 16-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/16-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with C; items that already had a tag
keep it.

* [16Bxx General and miscellaneous](https://modernmath.com/msc/16Bxx/): methods of
  category theory and of logic.
* [16Dxx Modules, bimodules and ideals in associative algebras](https://modernmath.com/msc/16Dxx/):
  quotient modules and projections, the invariant basis number, simple and semisimple
  modules, the Wedderburn–Artin theorem, the Jacobson density theorem, flat modules, and
  Morita equivalence.
* [16Exx Homological methods in associative algebras](https://modernmath.com/msc/16Exx/):
  von Neumann regular rings, the lattice of their principal right ideals with von
  Neumann's coordinatisation theorem, unit-regular rings, separative exchange rings, and
  projective and global dimension, with that of incidence algebras.
* [16Gxx Representation theory of associative rings and algebras](https://modernmath.com/msc/16Gxx/):
  the representation theory of Artinian rings, quivers, partially ordered sets, and
  orders, representation type, and Auslander–Reiten sequences.
* [16Hxx Associative algebras and orders](https://modernmath.com/msc/16Hxx/): orders in
  semisimple algebras with their discriminants, and maximal orders.
* [16Kxx Division rings and semisimple Artin rings](https://modernmath.com/msc/16Kxx/):
  division rings with Wedderburn's little theorem, maximal subfields and the double
  centraliser theorem, central simple algebras, the Brauer group, and the reduced norm.
* [16Lxx Local rings and generalizations](https://modernmath.com/msc/16Lxx/):
  noncommutative local, semilocal, and perfect rings, and quasi-Frobenius rings.
* [16Nxx Radicals and radical properties of associative rings](https://modernmath.com/msc/16Nxx/):
  the Jacobson radical with Nakayama's lemma, and prime and primitive rings.
* [16Pxx Chain conditions, growth conditions, and other forms of finiteness for associative rings and algebras](https://modernmath.com/msc/16Pxx/):
  Artinian rings with the Hopkins–Levitzki theorem, and Goldie's theorem on rings of
  quotients.
* [16Rxx Rings with polynomial identity](https://modernmath.com/msc/16Rxx/): varieties
  of algebras, rings of matrices over commutative rings, trace rings, and functional and
  other identities.
* [16Sxx Associative rings and algebras arising under various constructions](https://modernmath.com/msc/16Sxx/):
  group rings with Maschke's theorem, orders and zero divisors in group rings, and free
  algebras and free products of algebras.
* [16Txx Hopf algebras, quantum groups and related topics](https://modernmath.com/msc/16Txx/):
  coalgebras, bialgebras, Hopf algebras, and group-like elements.
* [16Uxx Conditions on elements](https://modernmath.com/msc/16Uxx/): Ore localisation.
* [16Wxx Associative rings and algebras with additional structure](https://modernmath.com/msc/16Wxx/):
  topological rings and modules, and their completions.
* [16Yxx Generalizations](https://modernmath.com/msc/16Yxx/): near-rings with their
  N-groups and ideals, distributively generated near-rings, and semirings with their
  ideals, congruences, and semimodules.
* [16Zxx Computational aspects of associative rings](https://modernmath.com/msc/16Zxx/):
  computation in associative rings, with Gröbner–Shirshov bases.

The ring and module theory of this area is used in other areas, for instance
for [Banach algebras](#sec-banach-algebras) and C\*-algebras, in the area
[Functional analysis](#sec-about-functional-analysis), whose semisimple
Banach algebras are the J-semisimple ones of
[](#sec-jacobson-radical). [](#sec-group-rings) rests on the one-sided orders
of the area [Group theory and generalizations](#sec-about-group-theory), and
[](#sec-topological-rings) on the topological groups of the area
[Topological groups, Lie groups](#sec-about-topological-groups), and
[topological fields](#sec-topological-fields), in the area
[Field theory and polynomials](#sec-about-field-theory), rest on
[](#sec-topological-rings).

**Conventions.** Rings are associative and have an identity $1$, which
subrings contain; they are not assumed to be commutative. Modules are unital,
and are left modules unless stated otherwise; results about left modules have
right analogues, obtained by passing to the opposite ring. Endomorphisms of a
left module are written on the right of their arguments, so that a left $R$-module $M$ is a module on the right over
$\mathrm{End}({}_RM)$ and $\mathrm{End}({}_RR)\cong R$. Ideals are two-sided. On the pages in 16Txx, maps, including endomorphisms, act on the left.
A *domain* is a non-zero ring without zero divisors, a *division ring* is a
non-zero ring in which every non-zero element is invertible, and fields are
commutative. A *semisimple* ring is one whose modules are all semisimple
([](#sec-wedderburn-artin)); the rings with zero Jacobson radical are called
*J-semisimple*, which is what the pages on C\*-algebras call semisimple
([](#sec-jacobson-radical)). The pages on rings of fractions work with right ideals and right modules. On the pages about
central simple algebras, algebras over a field are finite-dimensional unless
stated otherwise. The pages on regular rings also work with right ideals and right modules. In [](#sec-group-rings), orders on
groups are left orders, as in the area
[Group theory and generalizations](#sec-about-group-theory). In
[](#sec-topological-rings), rings need not have an identity, topological rings
need not be Hausdorff, and topological modules are over topological rings with
an identity. Near-rings and semirings are not rings, and their axioms are not the same
everywhere: here near-rings are right near-rings, with
maps written on the left of their arguments ([](#sec-near-rings)), and
semirings have a zero and an identity
([](#sec-semirings)).

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The theory began with systems of numbers. Hamilton published the quaternions in 1844
{cite:p}`Hamilton1844`, and in 1877 Frobenius determined the division algebras of finite
dimension over the real numbers {cite:p}`Frobenius1878`. Wedderburn proved in 1905 that finite
division rings are commutative {cite:p}`Wedderburn1905`, and gave in a paper of 1908 the
structure of the algebras of finite dimension over an arbitrary field {cite:p}`Wedderburn1908`.
In the 1920s the finite dimension was replaced by chain conditions. Artin extended Wedderburn's
theorems to rings with such conditions in 1927 {cite:p}`Artin1927Hyperkomplex`, and Noether
joined them with the representations of groups in 1929, by treating a representation as a module
{cite:p}`Noether1929`. In the following years Brauer, Noether, and Hasse developed the theory of
simple algebras and classified the division algebras over number fields
{cite:p}`Brauer1929, Noether1933, BrauerHasseNoether1932`.

In the 1930s rings without a minimum condition came to the fore. Ore showed in 1931 which
domains have a division ring of right fractions {cite:p}`Ore1931`, and van Dantzig defined
topological rings in the same year {cite:p}`VanDantzig1931`. Von Neumann introduced regular
rings in 1936, to give coordinates to continuous geometries {cite:p}`VonNeumann1936`. The step
to arbitrary rings was made by Jacobson in 1945, with a radical defined for every ring
{cite:p}`Jacobson1945Radical` and the density theorem {cite:p}`Jacobson1945Simple`. In 1958 and
1960 Goldie found the rings whose classical ring of right quotients is semisimple
{cite:p}`Goldie1958, Goldie1960`.

The two generalisations of rings are nearly as old. Dickson constructed near-fields in 1905
{cite:p}`Dickson1905`, and Vandiver studied semirings in 1934 {cite:p}`Vandiver1934`.

The pages on semisimple rings, division rings, and the radical follow the book of Lam
{cite:p}`Lam2001`, who writes endomorphisms on the side opposite to the ring. Those on regular
rings follow von Neumann's lectures {cite:p}`VonNeumann1960` and the book of Tuganbaev
{cite:p}`Tuganbaev2002`, and those on rings of fractions the books of Cohn {cite:p}`Cohn2006`
and Stenström {cite:p}`Stenstrom1971`; these authors work on the right. For near-rings the main
source is Pilz {cite:p}`Pilz1983`, and for semirings Golan {cite:p}`Golan1999`. The History of
each page says more.
