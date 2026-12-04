(sec-about-associative-rings)=
# Associative rings and algebras

This area of [ModernMath](#sec-modernmath) is the area 16-XX of MSC2020, the
Mathematics Subject Classification. Its entries treat noncommutative rings and
their modules: the structure of semisimple rings, von Neumann regular rings,
division rings and central simple algebras, the Jacobson radical and primitive
rings, chain conditions and rings of fractions, group rings and topological
rings, and two generalisations of rings, near-rings and semirings. Permanent
tags assigned in this area begin with C; items that already had a tag keep it.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/16-XX/) shows the area
with its sub-areas and subjects. *16Dxx Modules, bimodules and ideals in
associative algebras* runs from
[simple and semisimple modules and Schur's lemma](#sec-semisimple-modules) to
[semisimple rings and the Wedderburn–Artin theorem](#sec-wedderburn-artin), and
proves [the Jacobson density theorem](#sec-density). *16Exx Homological methods
in associative algebras* characterises
[regular rings by idempotents and by flatness](#sec-regular-rings), treats
[the lattice of principal right ideals, von Neumann's coordinatisation theorem
and rank functions](#sec-principal-right-ideals), and treats
[unit-regular rings, cancellation and the separativity
problem](#sec-unit-regular). *16Kxx Division rings and semisimple Artin rings*
proves the theorems of Wedderburn and Frobenius on
[division rings](#sec-division-rings), the double centraliser theorem and the
theory of [maximal subfields](#sec-maximal-subfields), and treats
[central simple algebras, the Skolem–Noether theorem and the Brauer
group](#sec-central-simple). *16Nxx Radicals and radical properties of
associative rings* treats
[the Jacobson radical and Nakayama's lemma](#sec-jacobson-radical) and
[prime and primitive rings](#sec-primitive-rings). *16Pxx Chain conditions,
growth conditions, and other forms of finiteness* treats
[artinian rings and the Hopkins–Levitzki theorem](#sec-hopkins-levitzki) and
[Goldie's theorem](#sec-goldie). *16Sxx Associative rings and algebras arising
under various constructions* treats
[group rings and Maschke's theorem](#sec-maschke), and
[orders and zero divisors in group rings](#sec-group-rings). *16Uxx Conditions
on elements* treats [Ore localisation](#sec-ore). *16Wxx Associative rings and
algebras with additional structure* treats
[topological rings and modules and their completions](#sec-topological-rings).
*16Yxx Generalizations* treats
[near-rings and near-rings of maps on a group, their zero-symmetric and
constant parts](#sec-near-rings),
[N-groups and ideals, the simplicity of $M_0(\Gamma)$](#sec-n-groups),
[distributively generated near-rings](#sec-dg-near-rings),
[semirings and their conventions, idempotent and cancellative semirings, rings
of differences](#sec-semirings), and
[ideals, congruences and semimodules](#sec-semiring-ideals).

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
left module are written on the right of their arguments, as in
{cite}`Lam2001`, so that a left $R$-module $M$ is a module on the right over
$\mathrm{End}({}_RM)$ and $\mathrm{End}({}_RR)\cong R$. Ideals are two-sided.
A *domain* is a non-zero ring without zero divisors, a *division ring* is a
non-zero ring in which every non-zero element is invertible, and fields are
commutative. A *semisimple* ring is one whose modules are all semisimple
([](#sec-wedderburn-artin)); the rings with zero Jacobson radical are called
*J-semisimple*, which is what the entries on C\*-algebras call semisimple
([](#sec-jacobson-radical)). The entries on rings of fractions follow their
sources and work on the right {cite}`Cohn2006,Stenstrom1971`. In the entries on
central simple algebras, algebras over a field are finite-dimensional unless
stated otherwise. The entries on regular rings follow von Neumann and
Tuganbaev and work with right ideals and right modules
{cite}`VonNeumann1960,Tuganbaev2002`. In [](#sec-group-rings), orders on
groups are left orders, as in the area
[Group theory and generalizations](#sec-about-group-theory). In
[](#sec-topological-rings), rings need not have an identity, topological rings
need not be Hausdorff, and topological modules are over topological rings with
an identity. Near-rings and semirings are not rings, and their sources differ
on the axioms: near-rings are right near-rings, as in {cite}`Pilz1983`, with
maps written on the left of their arguments ([](#sec-near-rings)), and
semirings have a zero and an identity, as in {cite}`Golan1999`
([](#sec-semirings)).

**Status of the seed entries.** The seed entries were drafted with the help of
an AI assistant from the full texts of the cited works, in the editor's
reference library. Every statement and attribution was checked against the full
text of the work cited for it, with the locator given there. Attributions to
authors whose papers are not cited directly are those of the cited works, and
say so. The proofs and proof sketches follow the cited sources; where an entry
draws a consequence that its sources do not state, it says so and gives the
argument.

The bibliographic records of the entries on rings and modules, near-rings and
semirings were checked against the publisher's catalogue (Springer, Cambridge
University Press, Elsevier, the American Mathematical Society and Princeton
University Press) or, for Meldrum's and Passman's books and Ara's survey,
against the title page, library catalogues and the MathSciNet record; for
Milne's book the text read was the author's electronic version of the 2017
edition, for Ara's survey its arXiv version, and for von Neumann's lectures the
1998 reprint. Before publication (29 November 2026), the statements, proofs and
attributions of these entries were checked by an independent AI-assisted review
against the full texts of the cited works, except Stenström's lecture notes,
whose full text could then no longer be read in the editor's library; the
review added locators in the books of Pierce, of Farb and Dennis and of
Passman.

The bibliographic records of [](#sec-group-rings) were checked against
MathSciNet or Crossref, and during the merge into ModernMath (28 November 2026)
its statements and attributions were checked by AI-assisted review against the
full texts of the cited works. Those of [](#sec-topological-rings) were checked
against the publisher's record or the publisher's copy of the edition read; it
was then reviewed against the same sources by a second AI assistant, in a
review of the entries on topological algebra that corrected some of their
proofs, hypotheses and locators. The entries have not yet been reviewed by the
editor or by experts.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
