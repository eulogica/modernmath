---
description: "Algebraic geometry: the prime spectrum of a commutative ring, the Zariski topology, maps of spectra, and the structure sheaf; affine, projective, and complete varieties; elliptic curves given by Weierstrass equations and their group law."
---

(sec-about-algebraic-geometry)=
# Algebraic geometry

This area of [ModernMath](#sec-modernmath) is the area 14-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/14-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with O.

* [14Axx Foundations of algebraic geometry](https://modernmath.com/msc/14Axx/): the
  prime spectrum of a commutative ring with the Zariski topology, the maps between
  spectra, and the structure sheaf; affine, projective, and general algebraic varieties over an
  algebraically closed field, their products, and complete varieties.
* [14Bxx Local theory in algebraic geometry](https://modernmath.com/msc/14Bxx/):
  singularities and their deformations, infinitesimal methods, local cohomology, and the
  local structure of morphisms.
* [14Cxx Cycles and subschemes](https://modernmath.com/msc/14Cxx/): Chow and Hilbert
  schemes, Chow groups and motives, intersection theory, divisors and linear systems,
  Picard groups, Hodge theory, and Riemann–Roch theorems.
* [14Dxx Families, fibrations in algebraic geometry](https://modernmath.com/msc/14Dxx/):
  monodromy, degenerations, the variation of Hodge structures, deformations, moduli
  spaces and stacks, and the geometric Langlands program.
* [14Exx Birational geometry](https://modernmath.com/msc/14Exx/): rational and
  birational maps, rationality questions, the resolution of singularities, coverings and
  ramification, embeddings, and the minimal model program.
* [14Fxx (Co)homology theory in algebraic geometry](https://modernmath.com/msc/14Fxx/):
  sheaves and their derived categories, vanishing theorems, étale, de Rham, crystalline,
  and motivic cohomology, Brauer groups, and fundamental groups.
* [14Gxx Arithmetic problems in algebraic geometry; Diophantine geometry](https://modernmath.com/msc/14Gxx/):
  rational points, zeta functions, the Hasse principle, varieties over finite, local,
  and global fields, rigid analytic and perfectoid spaces, Shimura varieties, and
  Arakelov theory.
* [14Hxx Curves in algebraic geometry](https://modernmath.com/msc/14Hxx/): elliptic
  curves over an arbitrary field, given by Weierstrass equations: the discriminant, the
  $j$-invariant, the group law, division polynomials, and the points of finite order.
* [14Jxx Surfaces and higher-dimensional varieties](https://modernmath.com/msc/14Jxx/):
  moduli and classification, K3 surfaces, Enriques surfaces, elliptic surfaces,
  Calabi–Yau manifolds, Fano varieties, mirror symmetry, and vector bundles on them.
* [14Kxx Abelian varieties and schemes](https://modernmath.com/msc/14Kxx/): isogenies,
  moduli, subvarieties, complex multiplication, theta functions, and Jacobians.
* [14Lxx Algebraic groups](https://modernmath.com/msc/14Lxx/): formal groups, group
  varieties and group schemes, affine algebraic groups, geometric invariant theory, and
  group actions on varieties.
* [14Mxx Special varieties](https://modernmath.com/msc/14Mxx/): complete intersections,
  determinantal varieties, Grassmannians and flag manifolds, homogeneous spaces,
  rational and rationally connected varieties, toric varieties, and character varieties.
* [14Nxx Projective and enumerative algebraic geometry](https://modernmath.com/msc/14Nxx/):
  the Segre and Veronese embeddings, products of projective varieties, hypersurface sections,
  and rational normal curves.
* [14Pxx Real algebraic and real-analytic geometry](https://modernmath.com/msc/14Pxx/):
  real algebraic, semialgebraic, and semi-analytic sets, Nash functions, and the
  topology of real varieties.
* [14Qxx Computational aspects in algebraic geometry](https://modernmath.com/msc/14Qxx/):
  curves, surfaces, and varieties of higher dimension, effectivity and complexity, and
  numerical algebraic geometry.
* [14Rxx Affine geometry](https://modernmath.com/msc/14Rxx/): the classification of
  affine varieties, affine spaces, the Jacobian problem, group actions, and affine
  fibrations.
* [14Txx Tropical geometry](https://modernmath.com/msc/14Txx/): foundations, the
  combinatorial, geometric, and arithmetic sides of tropical varieties, and
  applications.

The area rests on the area [Commutative algebra](#sec-about-commutative-algebra), and in
particular on the page on [prime ideals and rings of
fractions](#sec-prime-ideals-and-localisation). The topological properties of spectra are studied
in general on the page on [spectral spaces](#sec-spectral-spaces), and sheaves on the page on
[presheaves and sheaves on a space](#sec-sheaves-on-spaces). Algebraic sets, the zero sets of
polynomials, and Hilbert's Nullstellensatz are on [a page of the area Commutative
algebra](#sec-nullstellensatz). The pages on varieties begin with [affine
varieties](#sec-affine-varieties), rest on these results, and do not use the prime spectrum. They use
[graded rings](#sec-graded-rings-and-modules) for the projective varieties. The pages on elliptic curves do not use the prime spectrum either. They need the
page on [separable extensions of fields](#sec-separable-extensions), and the proof of the group law uses
the [invertible fractional ideals](#sec-dedekind-domains) of an integral domain.

**Conventions.** Rings are commutative and have an identity element $1$, and homomorphisms of
rings preserve $1$. The zero ring is allowed, and its spectrum is empty. A quasi-compact space is
called compact, whether it is a Hausdorff space or not. Varieties are sets of points over an algebraically closed field. They can be
reducible.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The first chapter of the *Éléments de géométrie algébrique*, published in 1960, begins with the
spectrum of an arbitrary commutative ring (Chapitre I, 1.1 of {cite}`EGAI`). The formulas for the
general Weierstrass equation, which hold in every characteristic, are in the survey of the arithmetic of
elliptic curves that Tate published in 1974 (Section 2 of {cite}`Tate1974`). The histories of the pages
give the details.

The page on the prime spectrum follows the book of Görtz and Wedhorn {cite:p}`GortzWedhorn2020`. The definition of an algebraic
variety by gluing, with sheaves of functions, is that of Serre {cite:p}`Serre1955`. The
proof of the group law is that of Angdinata and Xu {cite:p}`AngdinataXu2023`.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**14-XX**](https://modernmath.com/msc/14-XX/) Algebraic geometry: [`Mathlib/AlgebraicGeometry`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry)
* [**14Axx**](https://modernmath.com/msc/14Axx/) Foundations of algebraic geometry
  * [**14A05**](https://modernmath.com/msc/14A05/) Relevant commutative algebra: [`Mathlib/RingTheory/Spectrum`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/Spectrum)
  * [**14A10**](https://modernmath.com/msc/14A10/) Varieties and morphisms: [`Mathlib/AlgebraicGeometry/AlgClosed`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/AlgClosed)
  * [**14A15**](https://modernmath.com/msc/14A15/) Schemes and morphisms: [`Mathlib/AlgebraicGeometry/Scheme.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Scheme.lean), [`Mathlib/AlgebraicGeometry/AffineScheme.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/AffineScheme.lean), [`Mathlib/AlgebraicGeometry/Spec.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Spec.lean), [`Mathlib/AlgebraicGeometry/StructureSheaf.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/StructureSheaf.lean), [`Mathlib/AlgebraicGeometry/GammaSpecAdjunction.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/GammaSpecAdjunction.lean), [`Mathlib/AlgebraicGeometry/Gluing.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Gluing.lean), [`Mathlib/AlgebraicGeometry/Pullbacks.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Pullbacks.lean), [`Mathlib/AlgebraicGeometry/OpenImmersion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/OpenImmersion.lean), [`Mathlib/AlgebraicGeometry/Properties.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Properties.lean), [`Mathlib/AlgebraicGeometry/Restrict.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Restrict.lean), [`Mathlib/AlgebraicGeometry/Stalk.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Stalk.lean), [`Mathlib/AlgebraicGeometry/ResidueField.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/ResidueField.lean), [`Mathlib/AlgebraicGeometry/Noetherian.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Noetherian.lean), [`Mathlib/AlgebraicGeometry/Artinian.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Artinian.lean), [`Mathlib/AlgebraicGeometry/AffineSpace.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/AffineSpace.lean), [`Mathlib/AlgebraicGeometry/QuasiAffine.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/QuasiAffine.lean), [`Mathlib/AlgebraicGeometry/Fiber.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Fiber.lean), [`Mathlib/AlgebraicGeometry/Over.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Over.lean), [`Mathlib/AlgebraicGeometry/Limits.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Limits.lean), [`Mathlib/AlgebraicGeometry/FunctionField.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/FunctionField.lean), [`Mathlib/AlgebraicGeometry/Normalization.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Normalization.lean), [`Mathlib/AlgebraicGeometry/SpreadingOut.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/SpreadingOut.lean), [`Mathlib/AlgebraicGeometry/ValuativeCriterion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/ValuativeCriterion.lean), [`Mathlib/AlgebraicGeometry/ZariskisMainTheorem.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/ZariskisMainTheorem.lean), [`Mathlib/AlgebraicGeometry/Morphisms`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Morphisms), [`Mathlib/AlgebraicGeometry/Cover`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Cover), [`Mathlib/AlgebraicGeometry/IdealSheaf`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/IdealSheaf), [`Mathlib/AlgebraicGeometry/ProjectiveSpectrum`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/ProjectiveSpectrum), [`Mathlib/AlgebraicGeometry/Geometrically`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Geometrically)
* [**14Bxx**](https://modernmath.com/msc/14Bxx/) Local theory in algebraic geometry
  * [**14B25**](https://modernmath.com/msc/14B25/) Local structure of morphisms in algebraic geometry: étale, flat, etc.: [`Mathlib/AlgebraicGeometry/Morphisms/Etale.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Morphisms/Etale.lean), [`Mathlib/AlgebraicGeometry/Morphisms/Smooth.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Morphisms/Smooth.lean), [`Mathlib/AlgebraicGeometry/Morphisms/Flat.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Morphisms/Flat.lean), [`Mathlib/AlgebraicGeometry/Morphisms/FormallyUnramified.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Morphisms/FormallyUnramified.lean)
* [**14Cxx**](https://modernmath.com/msc/14Cxx/) Cycles and subschemes
  * [**14C20**](https://modernmath.com/msc/14C20/) Divisors, linear systems, invertible sheaves: [`Mathlib/AlgebraicGeometry/OrderOfVanishing`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/OrderOfVanishing)
  * [**14C25**](https://modernmath.com/msc/14C25/) Algebraic cycles: [`Mathlib/AlgebraicGeometry/AlgebraicCycle`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/AlgebraicCycle)
* [**14Exx**](https://modernmath.com/msc/14Exx/) Birational geometry
  * [**14E05**](https://modernmath.com/msc/14E05/) Rational and birational maps: [`Mathlib/AlgebraicGeometry/Birational`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Birational)
* [**14Fxx**](https://modernmath.com/msc/14Fxx/) (Co)homology theory in algebraic geometry
  * [**14F06**](https://modernmath.com/msc/14F06/) Sheaves in algebraic geometry: [`Mathlib/AlgebraicGeometry/Modules`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Modules)
  * [**14F20**](https://modernmath.com/msc/14F20/) Étale and other Grothendieck topologies and (co)homologies: [`Mathlib/AlgebraicGeometry/Sites`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Sites)
* [**14Gxx**](https://modernmath.com/msc/14Gxx/) Arithmetic problems in algebraic geometry; Diophantine geometry
  * [**14G45**](https://modernmath.com/msc/14G45/) Perfectoid spaces and mixed characteristic: [`Mathlib/RingTheory/Perfectoid`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/Perfectoid)
* [**14Hxx**](https://modernmath.com/msc/14Hxx/) Curves in algebraic geometry
  * [**14H52**](https://modernmath.com/msc/14H52/) Elliptic curves: [`Mathlib/AlgebraicGeometry/EllipticCurve`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/EllipticCurve)
* [**14Kxx**](https://modernmath.com/msc/14Kxx/) Abelian varieties and schemes
  * [**14K05**](https://modernmath.com/msc/14K05/) Algebraic theory of abelian varieties: [`Mathlib/AlgebraicGeometry/Group/Abelian.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Group/Abelian.lean)
* [**14Lxx**](https://modernmath.com/msc/14Lxx/) Algebraic groups
  * [**14L05**](https://modernmath.com/msc/14L05/) Formal groups, $p$-divisible groups: [`Mathlib/RingTheory/FormalGroup`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/FormalGroup)
  * [**14L15**](https://modernmath.com/msc/14L15/) Group schemes: [`Mathlib/AlgebraicGeometry/Group`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicGeometry/Group)
* [**14Mxx**](https://modernmath.com/msc/14Mxx/) Special varieties
  * [**14M15**](https://modernmath.com/msc/14M15/) Grassmannians, Schubert varieties, flag manifolds: [`Mathlib/RingTheory/Grassmannian.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/Grassmannian.lean)
% end mathlib
