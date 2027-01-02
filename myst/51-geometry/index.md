---
description: "Geometry, the area 51-XX of MSC2020 in ModernMath: projective spaces, affine spaces with barycentric coordinates, Euclidean geometry with triangles, circles, and inversions, the hyperbolic plane with its isometries, lines, polygons, and Fuchsian groups, and hyperbolic space of any dimension."
---

(sec-about-geometry)=
# Geometry

This area of [ModernMath](#sec-modernmath) is the area 51-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/51-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with V.

* [51Axx Linear incidence geometry](https://modernmath.com/msc/51Axx/): the projective spaces of vector spaces with their subspaces, the dimension formula,
  frames, and the numbers of subspaces over finite fields; the theorems of Desargues and
  Pappus, and projective planes with coordinates; and projective duality with
  correlations and polarities.
* [51Bxx Nonlinear incidence geometry](https://modernmath.com/msc/51Bxx/): Möbius
  geometries, Laguerre geometries, Minkowski geometries, and Lie geometries.
* [51Cxx Ring geometry (Hjelmslev, Barbilian, etc.)](https://modernmath.com/msc/51Cxx/):
  ring geometry, that is, geometry over rings that need not be fields.
* [51Dxx Geometric closure systems](https://modernmath.com/msc/51Dxx/): abstract
  geometries with exchange or with parallelism, combinatorial geometries, lattices of
  subspaces, and continuous geometries.
* [51Exx Finite geometry and special incidence structures](https://modernmath.com/msc/51Exx/):
  block designs and Steiner systems, generalized polygons, nets, finite affine and
  projective planes, blocking sets, codes and caps, spreads, and buildings.
* [51Fxx Metric geometry](https://modernmath.com/msc/51Fxx/): absolute planes and
  spaces, reflection groups, congruence and orthogonality, orthogonal and unitary
  groups, and the Lipschitz and coarse geometry of metric spaces.
* [51Gxx Ordered geometries (ordered incidence structures, etc.)](https://modernmath.com/msc/51Gxx/).
* [51Hxx Topological geometry](https://modernmath.com/msc/51Hxx/): topological incidence
  structures, and geometries on manifolds with a differentiable or an algebraic
  structure.
* [51Jxx Incidence groups](https://modernmath.com/msc/51Jxx/): incidence groups,
  kinematic spaces, and their representation by near-fields.
* [51Kxx Distance geometry](https://modernmath.com/msc/51Kxx/): distance geometry and
  synthetic differential geometry.
* [51Lxx Geometric order structures](https://modernmath.com/msc/51Lxx/): curves and
  surfaces described by the number of their points on lines or other figures.
* [51Mxx Real and complex geometry](https://modernmath.com/msc/51Mxx/): Euclidean affine
  spaces, triangles, circles and spheres, triangle centres, and inversion; the
  hyperbolic plane with its isometries, lines, triangles, and disc model; hyperbolic
  space; and convex polygons, Dirichlet domains, and Poincaré's polygon theorem.
* [51Nxx Analytic and descriptive geometry](https://modernmath.com/msc/51Nxx/): affine spaces with their maps and subspaces, barycentric coordinates, midpoints and
  centroids, Ceva's theorem and Varignon's theorem, and the homogenisation of an affine
  space; the cross-ratio and harmonic points; and quadrics and conics in projective,
  affine, and Euclidean spaces.
* [51Pxx Classical or axiomatic geometry and physics](https://modernmath.com/msc/51Pxx/):
  the relations of classical and axiomatic geometry with physics.

A Euclidean affine space is an [affine space](#sec-affine-spaces) over a real inner product space. The pages on Euclidean geometry rest on the theory of [inner product spaces and orthogonal projections](#sec-hilbert-spaces) in the area Functional analysis. The page on triangles also uses the [derivatives of functions of one variable](#sec-derivatives-one-variable), and the page on inversions uses the [derivatives of maps between
normed spaces](#sec-frechet-derivative), both in the area Real functions. The pages on both geometries use the theory of [metric spaces](#sec-metric-spaces) and their
[isometries](#sec-isometries) in the area General topology, and those on hyperbolic space rest also on that of
[Riemannian metrics](#sec-riemannian-metrics-open-sets) in the area Differential geometry. Discrete groups of isometries of
the hyperbolic plane are examples of the
[properly discontinuous actions](#sec-properly-discontinuous-actions) in the area Topological groups, Lie groups. In
the area Group theory and generalizations, the [hyperbolic groups](#sec-hyperbolic-groups) are the groups
whose large-scale geometry resembles that of the hyperbolic plane.

The pages on projective geometry rest on linear algebra. They use the [dual space of a vector space](#sec-algebraic-dual-spaces),
[bilinear forms](#sec-bilinear-forms), and [quadratic forms](#sec-quadratic-forms), in the area Linear and multilinear
algebra. [Projective planes](#sec-projective-planes) that are given by axioms are also treated in the area Combinatorics.

**Conventions.** In a Euclidean affine space the difference $Q-P$ of two points is a vector, and $d(P,Q)$ is its norm. The angle $\angle AOB$ at the point $O$ lies in $[0,\pi]$ and has no sign. A segment $[A,B]$ contains its endpoints, and
the vertices of a triangle are not collinear. The sides $a,b,c$ of a triangle $ABC$ are opposite the angles $\alpha,\beta,\gamma$ at $A,B,C$.

The hyperbolic plane is the upper half-plane
$\mathbb{H}=\{z\in\mathbb{C}:\operatorname{Im}z>0\}$ with the hyperbolic distance, for which the
curvature is $-1$. The Poincaré disc $\mathbb{D}=\{z\in\mathbb{C}:|z|<1\}$ has the distance for which it is isometric
to the half-plane. A map between metric spaces is isometric if it preserves the distances, and an isometry
if it is also bijective. A line of the hyperbolic plane is the image of an isometric map $\mathbb{R}\to\mathbb{H}$. Hyperbolic space of dimension $n$ is the upper half-space
$\mathbb{H}^n\subseteq\mathbb{R}^n$, and $\mathbb{H}$ is identified with $\mathbb{H}^2$. The points at infinity of $\mathbb{H}$ are the elements of
$\mathbb{R}\cup\{\infty\}$. The vertices of a convex polygon are listed anticlockwise, and some of them may lie at infinity.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Euclid's *Elements* treat the congruence and the similarity of triangles, the theorem of Pythagoras, and the theorems on chords, tangents, and angles of circles
(Books I, III, and VI of {cite}`EuclidFitzpatrick2008`). Ptolemy's theorem is in the *Almagest*, where it serves to compute chords (Book I, Chapter IX of {cite}`Ptolemy1813`). The line through the circumcentre, the centroid, and the orthocentre
is in a paper of Euler {cite:p}`Euler1767`, and the nine-point circle in a paper of Brianchon and Poncelet {cite:p}`BrianchonPoncelet1821`. The pages on Euclidean geometry
use vectors, so most of their theorems hold in any dimension.

The cross-ratio, projective pencils, conics, and polarities of real projective geometry are treated in books of Möbius {cite:p}`Moebius1827`, Steiner
{cite:p}`Steiner1832`, Chasles {cite:p}`Chasles1837`, and von Staudt {cite:p}`Staudt1847`. The pages on projective geometry start from a vector space over a
field, as the book of Gruenberg and Weir {cite:p}`GruenbergWeir1977` does.

Hyperbolic geometry arose from the question whether the parallel postulate follows from the other axioms of Euclid. After
attempts by Wallis, Saccheri, and Lambert, among others, to prove it, Gauss, János Bolyai, and Lobachevsky developed a geometry in
which it fails. Bolyai had the foundations by 1823, and Lobachevsky was the first to publish, in 1829
(Section 2 of {cite}`CannonFloydKenyonParry1997`).

In 1868 Beltrami showed that this geometry is the one of the surfaces and spaces of constant negative curvature, and gave analytic
models of it {cite:p}`Beltrami1869`. The name hyperbolic geometry is due to Klein, in 1871 (p. 11 of {cite}`Milnor1982`).
The line element of the disc is a special case of a formula in Riemann's
lecture of 1854 {cite:p}`Riemann1868`. Poincaré used the upper half-plane in his theory of Fuchsian groups, and noted
that Lobachevsky's theorems hold in it (Section II of {cite}`Poincare1882`); the half-space of dimension $3$ is in a note of 1881 on Kleinian groups
{cite:p}`Poincare1881`. The memoir on Fuchsian groups also shows how a polygon whose sides are matched in pairs generates such a group
(Section VI of {cite}`Poincare1882`). The pages on the hyperbolic plane follow the lecture notes of Katok
{cite:p}`Katok2010` and the survey of Cannon, Floyd, Kenyon, and Parry {cite:p}`CannonFloydKenyonParry1997`, and those on hyperbolic space the books of Bridson and
Haefliger {cite:p}`BridsonHaefliger1999` and of Voight {cite:p}`Voight2021`. The History of each page gives the
details.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**51Exx**](https://modernmath.com/msc/51Exx/) Finite geometry and special incidence structures
  * [**51E15**](https://modernmath.com/msc/51E15/) Finite affine and projective planes (geometric aspects): [`Mathlib/Combinatorics/Configuration.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Configuration.lean)
* [**51Fxx**](https://modernmath.com/msc/51Fxx/) Metric geometry: [`Mathlib/Analysis/Normed/Affine/MazurUlam.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Affine/MazurUlam.lean), [`Mathlib/Topology/MetricSpace/GromovProduct.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/MetricSpace/GromovProduct.lean)
* [**51Gxx**](https://modernmath.com/msc/51Gxx/) Ordered geometries (ordered incidence structures, etc.)
  * [**51G05**](https://modernmath.com/msc/51G05/) Ordered geometries (ordered incidence structures, etc.): [`Mathlib/Analysis/Convex/Between.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Between.lean), [`Mathlib/Analysis/Convex/BetweenList.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/BetweenList.lean), [`Mathlib/Analysis/Convex/Side.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Side.lean)
* [**51Mxx**](https://modernmath.com/msc/51Mxx/) Real and complex geometry
  * [**51M04**](https://modernmath.com/msc/51M04/) Elementary problems in Euclidean geometries: [`Mathlib/Geometry/Euclidean/Triangle.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Triangle.lean), [`Mathlib/Geometry/Euclidean/Congruence.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Congruence.lean), [`Mathlib/Geometry/Euclidean/Similarity.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Similarity.lean), [`Mathlib/Geometry/Euclidean/BritishFlag.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/BritishFlag.lean), [`Mathlib/Geometry/Euclidean/EulerQuadrilateral.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/EulerQuadrilateral.lean), [`Mathlib/Geometry/Euclidean/NinePointCircle.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/NinePointCircle.lean), [`Mathlib/Geometry/Euclidean/MongePoint.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/MongePoint.lean), [`Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean), [`Mathlib/Geometry/Euclidean/Sphere/Power.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Sphere/Power.lean), [`Mathlib/LinearAlgebra/AffineSpace/Ceva.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/AffineSpace/Ceva.lean), [`Mathlib/Analysis/Normed/Affine/Ceva.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Affine/Ceva.lean)
  * [**51M05**](https://modernmath.com/msc/51M05/) Euclidean geometries (general) and generalizations: [`Mathlib/Geometry/Euclidean`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean)
  * [**51M10**](https://modernmath.com/msc/51M10/) Hyperbolic and elliptic geometries (general) and generalizations: [`Mathlib/Analysis/Complex/UpperHalfPlane`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/UpperHalfPlane)
  * [**51M20**](https://modernmath.com/msc/51M20/) Polyhedra and polytopes; regular figures, division of spaces: [`Mathlib/Geometry/Polygon`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Polygon)
  * [**51M25**](https://modernmath.com/msc/51M25/) Length, area and volume in real or complex geometry: [`Mathlib/Geometry/Euclidean/Volume`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Volume)
* [**51Nxx**](https://modernmath.com/msc/51Nxx/) Analytic and descriptive geometry
  * [**51N10**](https://modernmath.com/msc/51N10/) Affine analytic geometry: [`Mathlib/LinearAlgebra/AffineSpace`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/AffineSpace)
  * [**51N15**](https://modernmath.com/msc/51N15/) Projective analytic geometry: [`Mathlib/LinearAlgebra/Projectivization`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Projectivization)
% end mathlib
