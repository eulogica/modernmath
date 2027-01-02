---
description: "Functional analysis, including Banach and Hilbert spaces, Banach algebras, von Neumann algebras, and the lengths, ranks, and classification of C*-algebras."
---

(sec-about-functional-analysis)=
# Functional analysis

This area of [ModernMath](#sec-modernmath) is the area 46-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/46-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with H; items that already had a tag
keep it.

* [46Axx Topological linear spaces and related structures](https://modernmath.com/msc/46Axx/):
  the Hahn–Banach theorem, the uniform boundedness principle, and the open mapping
  theorem, locally convex spaces with their duality, barrelled spaces, bounded sets and
  bornologies, the Krein–Milman theorem, and Choquet theory.
* [46Bxx Normed linear spaces and Banach spaces; Banach lattices](https://modernmath.com/msc/46Bxx/):
  normed and Banach spaces, dual spaces, weak topologies, and reflexivity, Schauder
  bases and their critical ideals, the classical spaces, the structure of subspaces,
  uniform convexity, type and cotype, Asplund spaces and the Radon–Nikodým property,
  nonseparable spaces, almost transitive norms, contractive projections, tensor norms,
  and Banach lattices, with free and projective ones,
  their sums, ideals, and renormings.
* [46Cxx Inner product spaces and their generalizations, Hilbert spaces](https://modernmath.com/msc/46Cxx/):
  Hilbert spaces, and finite-dimensional inner product spaces.
* [46Exx Linear function spaces and their duals](https://modernmath.com/msc/46Exx/):
  Lebesgue spaces, Hölder spaces, reproducing kernel Hilbert spaces, Sobolev spaces with
  their inequalities, embeddings, traces, and spaces of higher and fractional order, and
  the Bochner integral with functions of time.
* [46Fxx Distributions, generalized functions, distribution spaces](https://modernmath.com/msc/46Fxx/):
  test functions, distributions with their supports, the Schwartz kernel theorem, and
  the Fourier transform with tempered distributions.
* [46Gxx Measures, integration, derivative, holomorphy (all involving infinite-dimensional spaces)](https://modernmath.com/msc/46Gxx/):
  bounded multilinear and alternating maps, currying, the derivatives of multilinear
  maps, and the derivatives of bi-Lipschitz maps.
* [46Hxx Topological algebras, normed rings and algebras, Banach algebras](https://modernmath.com/msc/46Hxx/):
  Banach algebras and the spectrum, spectra in algebras over a field, unitisation, the
  spectral radius and the resolvent, ideals and characters, spectra in closed
  subalgebras, the Gelfand–Mazur theorem, and the exponential function.
* [46Jxx Commutative Banach algebras and commutative topological algebras](https://modernmath.com/msc/46Jxx/):
  function algebras, algebras of differentiable and analytic functions, ideals,
  representations, and radical algebras.
* [46Kxx Topological (rings and) algebras with an involution](https://modernmath.com/msc/46Kxx/):
  general theory, representations, Hilbert algebras, and nonselfadjoint subalgebras.
* [46Lxx Selfadjoint operator algebras ($C^*$-algebras, von Neumann ($W^*$-) algebras, etc.)](https://modernmath.com/msc/46Lxx/):
  C\*-algebras with their functional calculus, positive elements, ideals,
  representations, states, and tensor products, completely positive and completely
  bounded maps, operator spaces, Hilbert modules, von Neumann algebras with their types, factors, and matrices, AF algebras, crossed
  products, Cartan pairs, derivations and automorphisms with their lengths, and the
  group $K_0$.
* [46Mxx Methods of category theory in functional analysis](https://modernmath.com/msc/46Mxx/):
  normed chain complexes.
* [46Nxx Miscellaneous applications of functional analysis](https://modernmath.com/msc/46Nxx/):
  applications of functional analysis in optimization, differential and integral
  equations, probability theory, numerical analysis, quantum and statistical physics,
  and biology.
* [46Sxx Other (nonclassical) types of functional analysis](https://modernmath.com/msc/46Sxx/):
  gauges of sets in vector spaces over fields with an absolute value. The sub-area is also
  for quaternionic, nonstandard, constructive, and fuzzy functional analysis, and for
  analysis on superspaces.
* [46Txx Nonlinear functional analysis](https://modernmath.com/msc/46Txx/):
  infinite-dimensional manifolds and manifolds of mappings, measures and integrals on
  manifolds, and differentiable and holomorphic maps.

The pages on Banach spaces use the Baire category theorem
({prf:ref}`thm-baire-category`), in the area
[General topology](#sec-about-general-topology), and the analytic sets and
Borel reductions of the area
[Mathematical logic and foundations](#sec-about-mathematical-logic);
[](#sec-banach-descriptive) continues the study of
[Fréchet and Banach subspaces](#sec-operator-ranges) there. Separable Banach
spaces are Polish groups under addition, as in the area
[Topological groups, Lie groups](#sec-about-topological-groups), and the open
mapping theorem for Polish groups ({prf:ref}`cor-open-mapping`) contains the
open mapping theorem for separable Banach spaces. The pages on C\*-algebras
build on those on Banach spaces. The area
[Dynamical systems and ergodic theory](#sec-about-dynamical-systems) studies
the [automorphism groups of AF algebras and of Kirchberg
algebras](#sec-operator-algebras), among them the Cuntz algebras, and their
universal minimal flows. The
[classification of compact metrizable spaces](#sec-compact-metrizable-classification),
in the area General topology, covers isomorphism of separable unital
commutative C\*-algebras.

**Conventions.** On the pages about Banach spaces and locally convex spaces, the scalar field
$\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$. On those about locally convex spaces,
[](#sec-locally-convex-spaces) to [](#sec-dual-pairs), a topological vector
space need not be Hausdorff. When the only source given for a statement treats
real scalars, the statement is asserted here for real scalars; some
statements, such as those on the James space and on Asplund spaces, are
explicitly real. A *subspace* of a normed space is a linear subspace, and
closed subspaces are said to be closed, except in [](#sec-subspace-structure),
where subspaces are closed and infinite-dimensional. An *operator* is a bounded
linear map, $B(X,Y)$ is the space of operators from $X$ to $Y$ and
$B(X)=B(X,X)$, $X^*=B(X,\mathbb{F})$ is the dual space, $B_X$ is the closed
unit ball of $X$, and $X\cong Y$ means that $X$ and $Y$ are isomorphic, that
is, that there is a bijective operator between them with bounded inverse
({prf:ref}`def-equivalent-norms`). Elsewhere $E$ is also used for Banach
spaces and $\langle f,x\rangle$ or $\langle x,f\rangle$ for the
duality $f(x)$; these are the same notions. On the pages about Banach algebras and
C\*-algebras, C\*-algebras are complex. An ideal of a C\*-algebra is a norm-closed two-sided
ideal, and a representation is a $*$-homomorphism into $B(H)$, the bounded
operators on a Hilbert space $H$, whose inner product is linear in the first
variable. We write $\mathcal{K}(H)$ for the compact
operators on $H$, $\mathcal{K}$ for the compact operators on $\ell^2$, $M_n$
for the $n\times n$ complex matrices, $\sigma(a)$ for the spectrum and $r(a)$
for the spectral radius of $a$, and $\widetilde{A}$ for the unitisation of a
C\*-algebra $A$ without unit (and for $A$ itself if $A$ is unital).

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The theory of Banach spaces grew out of integral equations and of systems of linear equations in
infinitely many unknowns. Riesz determined the duals of the spaces $L^p$ in 1910
{cite:p}`Riesz1910`, and in a paper printed in 1916 used only those properties of the space of
continuous functions that now define a complete normed space {cite:p}`Riesz1916`. Banach made
these spaces a subject of their own in the thesis of 1922 {cite:p}`Banach1922` and in the book
of 1932 {cite:p}`Banach1932`. Hahn proved the extension theorem in 1927 {cite:p}`Hahn1927`, and
Banach found it again two years later {cite:p}`Banach1929`. General topological vector spaces
were defined by Kolmogorov in 1934 and by von Neumann in 1935
(p. 29 of {cite}`Kolmogorov1934`; {cite}`vonNeumann1935Complete`). In 1940 Alaoglu published the theorem on the
compactness of the dual ball {cite:p}`Alaoglu1940`, and Krein and Milman the one on extreme
points {cite:p}`KreinMilman1940`. Hu studied boundedness in general topological spaces in 1949
{cite:p}`Hu1949`. Choquet announced the theory of integral representations by
extreme points in 1956 {cite:p}`Choquet1956Unicite, Choquet1956Existence`. Enflo answered a
question of Banach's book in 1973 by a separable space without a basis {cite:p}`Enflo1973`, and
Gowers and Maurey found a space without unconditional basic sequences, published in 1993
{cite:p}`GowersMaurey1993`. Bossard introduced the standard Borel space of the separable Banach
spaces in the 1990s {cite:p}`Bossard2002`, and de Pagter and Wickstead free Banach lattices in
2015 {cite:p}`DePagterWickstead2015`.

Hilbert based the theory of integral equations in 1906 on quadratic forms in infinitely many
variables {cite:p}`Hilbert1906`. The abstract definition of a Hilbert space is due to von
Neumann, in 1927 {cite:p}`vonNeumann1927Quantum`, and so is the theory of rings of operators,
which are now called von Neumann algebras, in 1929 {cite:p}`vonNeumann1929Algebra`. From 1936 on
Murray and von Neumann classified the factors by their types and showed that there are
nonisomorphic ones of type II$_1$ {cite:p}`MurrayvonNeumann1936, MurrayvonNeumann1943`. Connes
proved in 1976 that the injective factors on a separable space are hyperfinite
{cite:p}`Connes1976`.

Gelfand developed the theory of commutative Banach algebras in 1941 {cite:p}`Gelfand1941`. Two
years later Gelfand and Neumark characterised the algebras of operators that are now called
C*-algebras {cite:p}`GelfandNeumark1943`; the name is due to Segal, whose paper of 1947 relates
states and representations {cite:p}`Segal1947`. Kaplansky studied C*-algebras by their primitive
ideals in 1951 {cite:p}`Kaplansky1951Structure`. In 1961 Fell introduced continuous trace
{cite:p}`Fell1961`, and Glimm characterised the algebras of type I {cite:p}`Glimm1961`. Kadison
and Sakai proved in 1966 that the derivations of von Neumann algebras are inner
{cite:p}`Kadison1966, Sakai1966`. Busby classified extensions in 1968 {cite:p}`Busby1968`,
and Paschke set out the theory of Hilbert C*-modules in 1973 {cite:p}`Paschke1973`.
Bratteli introduced AF algebras in 1972 {cite:p}`Bratteli1972`, which Elliott classified in 1976
{cite:p}`Elliott1976`, and Cuntz the algebras that bear Cuntz's name in 1977
{cite:p}`Cuntz1977`. Renault described Cartan pairs by twisted groupoids in 2008
{cite:p}`Renault2008`.

Several pages present results from preprints of 2026, which have not been refereed. Those on
derivation and automorphism lengths, their dependence on the primitive ideal space, Cartan
pairs, dynamical spectra, spectral ranks, and recursive classification are due to
LogicArtificialis
{cite:p}`LupiniDerivationLength2026, LupiniPrimitive2026, LupiniNormalizer2026, LupiniCartanLength2026, LupiniAFSpectra2026, LupiniSpectralRanks2026, LupiniRecursive2026`.
Those on critical ideals of bases {cite:p}`LupiniCriticalIdeals2026`, bi-Lipschitz maps
{cite:p}`LupiniLineTraces2026`, operator ideals {cite:p}`LupiniSymmetricIdeals2026`, preduals
{cite:p}`LupiniPreduals2026`, opposite algebras {cite:p}`LupiniOpposite2026`, graphs
{cite:p}`LupiniBratteliGraphs2026`, and corona algebras {cite:p}`LupiniNonmeagre2026` are due to
Lupini. A preprint of OpenAI proves that a space with the approximation property is $K$-convex
when the space and its dual have finite cotype {cite:p}`OpenAI2026`, and one of Lupini gives the
polynomial bounds {cite:p}`LupiniKConvexity2026`. The page on bi-Lipschitz maps also contains
work of Ives and Preiss {cite:p}`IvesPreiss2000`. The Histories of the single pages name the
other preprints.

The pages on Banach spaces follow in the main the books of Brezis {cite:p}`Brezis2011`, Albiac
and Kalton {cite:p}`AlbiacKalton2006`, and Davidson {cite:p}`Davidson2025`. Brezis works over the
real numbers and explains the changes for complex scalars in a separate section (Section 11.4 of
{cite}`Brezis2011`); Albiac and Kalton assume that Banach spaces are real unless stated
otherwise, and note that almost all their results hold equally for complex scalars (Preface of
{cite}`AlbiacKalton2006`). The pages on operator algebras follow the books of Davidson
{cite:p}`Davidson1996`, whose convention on inner products is used here, of Blackadar
{cite:p}`Blackadar2006`, of Pedersen {cite:p}`Pedersen2018`, and of Dixmier
{cite:p}`Dixmier1977, Dixmier1981`. The books of Blackadar and Pedersen and Dixmier's book on
C*-algebras {cite:p}`Dixmier1977` are cited by their numbered paragraphs, and Dixmier's book on
von Neumann algebras {cite:p}`Dixmier1981` by part, chapter, and section, so that III.1.2 is Part
III, Chapter 1, Section 2.
