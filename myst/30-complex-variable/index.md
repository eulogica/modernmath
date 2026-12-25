---
description: "Complex analysis and Riemann surfaces: holomorphic functions, Cauchy's integral formula, the maximum modulus principle, the Schwarz lemma, Fuchsian groups, and the classification of Riemann surfaces."
---

(sec-about-complex-variable)=
# Functions of a complex variable

This area of [ModernMath](#sec-modernmath) is the area 30-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat the theory
of holomorphic functions, from the complex derivative and Cauchy's integral formula to the
maximum modulus principle and the Schwarz lemma, the classification of Riemann surfaces up to conformal
equivalence, measured by Borel reducibility, the Riemann surfaces and limit
sets of Fuchsian groups, and the Kleinian groups.
Permanent tags assigned in this area begin with I; items that already had a tag
keep it.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/30-XX/) shows the area
with its sub-areas and subjects. *30Axx General properties of functions of one complex variable* treats holomorphic
functions, the Cauchy–Riemann equations, and power series
([](#sec-holomorphic-functions)). *30Cxx Geometric function theory* treats the
identity theorem, the maximum modulus principle, and the open mapping theorem
([](#sec-maximum-modulus-principle)); the maximum principle for unbounded
regions, with the three lines theorem ([](#sec-phragmen-lindelof-principle)); and the
[Schwarz lemma](#sec-schwarz-lemma) and its invariant form, the Schwarz–Pick lemma, together with the
automorphisms of the disc.
*30Dxx Entire and meromorphic functions of one complex variable, and related topics*
treats Liouville's theorem, the fundamental theorem of algebra, removable singularities, and
limits of holomorphic functions ([](#sec-liouville-theorem)). *30Exx Miscellaneous topics of analysis in the complex plane*
treats path integrals, Cauchy's integral theorem and
integral formula, and the Taylor series of a holomorphic function
([](#sec-cauchy-integral-formula)). *30Fxx Riemann surfaces* treats the
[classification of Riemann surfaces](#sec-riemann-surfaces-classification),
whose main result is that conformal equivalence of Riemann
surfaces is Borel bireducible with the universal countable Borel equivalence
relation. It also treats the discrete groups of isometries of the hyperbolic plane,
the Fuchsian groups: their [cusps](#sec-fuchsian-cusps), [Jørgensen's
inequality and the thick part](#sec-jorgensen-inequality), their
[limit sets](#sec-limit-sets-fuchsian), and the
[compact Riemann surfaces that they define](#sec-fuchsian-riemann-surfaces),
with the genus and the area. The [Kleinian groups](#sec-kleinian-groups)
are the discrete groups of matrices that act on hyperbolic three-space. Their
[fundamental domains and their covolume](#sec-covolume-kleinian-groups) are treated on a page of their own.

The pages on holomorphic functions rest on the basic theory of Banach spaces and of the
integral of functions with values in them ([](#sec-hahn-banach) and
[](#sec-bochner-integral)). They should be read in this order:
[](#sec-holomorphic-functions), [](#sec-cauchy-integral-formula),
[](#sec-liouville-theorem), [](#sec-maximum-modulus-principle), and [](#sec-phragmen-lindelof-principle). The page on
the Schwarz lemma follows the one on the maximum modulus principle. The theory of holomorphic functions is used in the spectral theory of
the area [Functional analysis](#sec-about-functional-analysis), for instance on [](#sec-banach-algebras).

The Schwarz–Pick lemma says that holomorphic maps do not increase the hyperbolic distance
of the disc. This distance is treated in the area Geometry, on the page on the
[Poincaré disc](#sec-poincare-disc). The pages on Fuchsian groups rest on the fundamental
domains and polygons of the same area, [](#sec-dirichlet-domains) and
[](#sec-side-pairings). The pages on Kleinian groups rest on the action on
[hyperbolic three-space](#sec-hyperbolic-three-space) in that area. The [Bianchi groups](#sec-bianchi-groups), which are
Kleinian groups of an arithmetic kind, are treated in the area Number theory.

[](#sec-riemann-surfaces-classification) rests on the
[countable Borel equivalence relations](#sec-countable-borel) and the
[turbulence theory](#sec-turbulence) of the area
[Mathematical logic and foundations](#sec-about-mathematical-logic). The
[classification of measure-preserving actions](#sec-measure-preserving-classification)
in the area [Dynamical systems and ergodic theory](#sec-about-dynamical-systems) and
the [classification of finitely generated groups](#sec-fg-groups-classification)
in the area [Group theory and generalizations](#sec-about-group-theory) meet the same
benchmarks.

**Conventions.** On the pages on holomorphic functions, $U$ is an open subset of
$\mathbb{C}$, and the functions have values in a complex Banach space $E$. The main case is
$E=\mathbb{C}$. The open and the closed disc with centre $c$ and radius $R$ are $B(c,R)$ and
$\overline B(c,R)$. A Riemann surface is a connected complex manifold of
dimension one, and Riemann surfaces are compared up to conformal equivalence,
that is, biholomorphic bijection. A complex domain is a connected open subset of
$\mathbb{C}$; $\mathbb{H}$ is the upper half-plane and $\mathbb{D}$ the open unit
disc.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Cauchy's textbook of 1821 contains the criterion for the convergence of a power series (Chapter
IX, §2, Theorem 1 of {cite}`Cauchy1821`). Whittaker and Watson trace the integral theorem to a
memoir of Cauchy of 1825, and they attribute the Cauchy–Riemann equations to Riemann (Sections
5.12 and 5.2 of {cite}`WhittakerWatson1920`). According to Lebl, these equations first appeared
in the work of d'Alembert (Section 2.1, p. 28 of {cite}`Lebl2026`). In 1900 Goursat explained that
the integral theorem needs only the existence of the derivative {cite:p}`Goursat1900`.
Phragmén and Lindelöf extended the maximum principle to unbounded regions in 1908 {cite:p}`PhragmenLindelof1908`.

Riemann surfaces are named after Riemann, whose paper of 1857 on Abelian functions rests on them
{cite:p}`Riemann1857`. The basic theorem on them is the uniformisation theorem: a simply
connected Riemann surface is conformally equivalent to the sphere, the plane, or the disc.
Poincaré had stated in 1883 that every analytic function can be uniformised, with a proof that
had gaps, and the theorem was proved in 1907 by Koebe {cite:p}`Koebe1907` and by Poincaré
{cite:p}`Poincare1907`. Its history up to that year is told in the book of de Saint-Gervais
{cite:p}`SaintGervais2016`. A Riemann surface is therefore the quotient of one of three surfaces
by a discrete group of conformal maps.

Poincaré introduced the Fuchsian groups in a note of 1881 {cite:p}`Poincare1881a`, and he treated them, with their genus, in the memoir of 1882 {cite:p}`Poincare1882`. The formula for the area in terms of the genus and the orders of the
stabilisers, and the least possible area, are attributed to Siegel in Martin's survey {cite:p}`Martin2013`. In a memoir of 1883 Poincaré studied the Kleinian groups by means of their action on the half-space {cite:p}`Poincare1883a`.

How complicated the invariants of a classification have to be is a question of logic. Becker,
Henson, and Rubel considered it for plane domains in 1980 {cite:p}`BeckerHensonRubel1980`, and
Hjorth and Kechris answered it for all Riemann surfaces in 2000 within the theory of Borel
reducibility {cite:p}`HjorthKechris2000`. Their proof starts from the uniformisation theorem.
[](#sec-riemann-surfaces-classification) follows their paper.

The Schwarz lemma goes back to a paper of Schwarz of 1869–70 on conformal maps, and Carathéodory stated it
for all bounded holomorphic functions, under its present name, in 1912 {cite:p}`Caratheodory1912`. Lindelöf found the inequality for the derivative at an
arbitrary point in 1909 {cite:p}`Lindeloef1909`, and Pick the invariant form for distances in 1915 {cite:p}`Pick1915`.
