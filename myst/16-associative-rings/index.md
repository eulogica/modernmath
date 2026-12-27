---
description: "Noncommutative algebra and associative rings, including modules and their rank, radicals, simple algebras, rings of fractions, free products of algebras, group rings, and semirings."
---

(sec-about-associative-rings)=
# Associative rings and algebras

This area of [ModernMath](#sec-modernmath) is the area 16-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat noncommutative rings and
their modules: the structure of semisimple rings, von Neumann regular rings,
division rings, and central simple algebras, the Jacobson radical and primitive
rings, chain conditions and rings of fractions, group rings and topological
rings, and two generalisations of rings, near-rings and semirings. Permanent
tags assigned in this area begin with C; items that already had a tag keep it.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary codes; the
[tree of ModernMath](https://modernmath.com/msc/16-XX/) shows the area with its
sub-areas and subjects. *16Dxx Modules, bimodules and ideals in associative algebras*
treats [quotient modules, projections, and complements](#sec-quotient-modules-and-projections),
and [the invariant basis number, the rank conditions, and the rank of a
module](#sec-invariant-basis-number), runs from
[simple and semisimple modules and Schur's lemma](#sec-semisimple-modules) to
[semisimple rings and the Wedderburn–Artin theorem](#sec-wedderburn-artin), and proves
[the Jacobson density theorem](#sec-density). *16Exx Homological methods in associative
algebras* characterises [regular rings by idempotents and by flatness](#sec-regular-rings),
treats
[the lattice of principal right ideals, von Neumann's coordinatisation theorem,
and rank functions](#sec-principal-right-ideals),
and treats [unit-regular rings, cancellation, and the separativity
problem](#sec-unit-regular), and
[separative exchange rings, with the Extension Theorem](#sec-separative-exchange-rings).
*16Kxx Division rings and semisimple Artin rings* proves that finite
[division rings are commutative and determines the
division algebras over the real numbers](#sec-division-rings),
the double centraliser theorem and the theory of [maximal subfields](#sec-maximal-subfields),
and treats
[central simple algebras, the Skolem–Noether theorem, and the Brauer
group](#sec-central-simple).
*16Nxx Radicals and radical properties of associative rings* treats
[the Jacobson radical and Nakayama's lemma](#sec-jacobson-radical) and
[prime and primitive rings](#sec-primitive-rings). *16Pxx Chain conditions, growth conditions,
and other forms of finiteness* treats
[artinian rings and the Hopkins–Levitzki theorem](#sec-hopkins-levitzki) and
[Goldie's theorem](#sec-goldie). *16Sxx Associative rings and algebras arising under various
constructions* treats [group rings and Maschke's theorem](#sec-maschke), [free algebras and free products
of algebras](#sec-free-algebras-and-free-products), and
[orders and zero divisors in group rings](#sec-group-rings). *16Txx Hopf algebras, quantum groups and related topics* treats [coalgebras](#sec-coalgebras),
[bialgebras](#sec-bialgebras),
[Hopf algebras](#sec-hopf-algebras),
and [group-like elements](#sec-group-like-elements). *16Uxx Conditions on elements*
treats [Ore localisation](#sec-ore). *16Wxx Associative rings and algebras with additional
structure* treats [topological rings and modules and their completions](#sec-topological-rings).
*16Yxx Generalizations* treats
[near-rings and near-rings of maps on a group, their zero-symmetric and
constant parts](#sec-near-rings),
[N-groups and ideals, the simplicity of $M_0(\Gamma)$](#sec-n-groups),
[distributively generated near-rings](#sec-dg-near-rings),
[semirings and their conventions, idempotent and cancellative semirings, rings
of differences](#sec-semirings),
and [ideals, congruences, and semimodules](#sec-semiring-ideals).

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
