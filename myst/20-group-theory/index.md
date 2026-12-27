---
description: "Group theory and geometric group theory, including profinite, hyperbolic, Coxeter, linear, and classical groups, groups acting on trees, quasi-isometries, and classification."
---

(sec-about-group-theory)=
# Group theory and generalizations

This area of [ModernMath](#sec-modernmath) is the area 20-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat group actions, Sylow's theorems on
finite groups, solvable and nilpotent groups, the simplicity of the alternating groups, automorphism groups of
countable structures, profinite groups, groups acting on trees, and one-sided orders on
groups, generators and relations, the geometric group theory of small cancellation, quasi-isometries,
hyperbolic groups, word metrics, and growth, Coxeter groups, linear and classical groups, the homology and cohomology of groups, their bounded cohomology, and the classification of finitely generated groups and of
countable abelian groups, measured by Borel reducibility.
Permanent tags assigned in this area begin with E; items that already had a
tag keep it.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary codes; the
[tree of ModernMath](https://modernmath.com/msc/20-XX/) shows the area with its
sub-areas and subjects. *20Bxx Permutation groups* treats
[group actions](#sec-group-actions), with the orbit–stabiliser theorem, the class equation, and Cauchy's theorem,
[primitive permutation groups and the simplicity of the alternating groups](#sec-primitive-groups), and
[automorphism groups of countable structures](#sec-automorphism-groups).
*20Cxx Representation theory of groups* treats [representations of finite groups](#sec-finite-group-representations),
and [their characters and orthogonality](#sec-finite-group-characters).
*20Dxx Abstract finite groups* treats
[finite $p$-groups and Sylow's theorems](#sec-sylow-theorems). *20Exx Structure and
classification of infinite or finite groups* treats
[groups acting on trees](#sec-groups-acting-on-trees), with amalgamated free products, HNN
extensions, and graphs of groups, and [profinite groups](#sec-profinite). *20Fxx Special aspects
of infinite or finite groups* begins with [solvable groups, composition series, and the Jordan–Hölder theorem](#sec-solvable-groups)
and with [nilpotent groups and the Frattini subgroup](#sec-nilpotent-groups). It turns to [left-orderable groups](#sec-left-orderable) and
[the criteria for left-orderability](#sec-orderability-criteria), the
[realisation of orders by actions on the line](#sec-dynamical-realisation),
[Conradian orders](#sec-conradian), and [spaces of orders](#sec-spaces-of-orders); then to
[generators and relations](#sec-generators-and-relations), [small cancellation](#sec-small-cancellation),
[quasi-isometries of finitely generated groups](#sec-quasi-isometries),
[hyperbolic groups and patterns of geodesics](#sec-hyperbolic-groups),
[acylindrically hyperbolic groups](#sec-acylindrically-hyperbolic),
[Cayley graphs and word metrics](#sec-cayley-graphs), the [growth of groups](#sec-growth-of-groups), and [Coxeter groups with the exchange property](#sec-coxeter-groups)
and [their geometric representation](#sec-geometric-representation-coxeter-groups), and ends with the
[classification of finitely generated groups](#sec-fg-groups-classification) up to isomorphism,
commensurability, virtual isomorphism, and quasi-isometry.
*20Gxx Linear algebraic groups and related topics* treats
[transvections and the simplicity of the projective special linear groups](#sec-projective-special-linear-groups).
*20Hxx Other groups of matrices* treats the [general and special linear groups](#sec-general-and-special-linear-groups) and the
[unitary, orthogonal, and symplectic groups](#sec-unitary-orthogonal-and-symplectic-groups).
*20Jxx Connections of group theory with homological algebra and category theory* treats the
[homology and cohomology of groups](#sec-homology-of-groups), their [bounded cohomology](#sec-bounded-cohomology-of-groups) and
[$\ell^1$-homology](#sec-l1-homology-of-groups), which rest on the [normed chain complexes](#sec-normed-chain-complexes) of the area
Functional analysis, and [quasimorphisms](#sec-quasimorphisms). *20Kxx Abelian groups* treats the
[classification of countable abelian groups](#sec-abelian-classification), from the Ulm
invariants and the types of the groups of rank one to the torsion-free groups of finite rank and
the Borel completeness of torsion-free abelian groups.

The Weyl groups of root systems, which are treated in the area [Nonassociative rings and algebras](#sec-about-nonassociative-rings), are Coxeter groups
({prf:ref}`thm-weyl-group-coxeter`).
[](#sec-sylow-theorems) treats the finite case of Sylow's theorems for [profinite groups](#sec-profinite).
[](#sec-automorphism-groups) continues the
[non-Archimedean groups](#sec-non-archimedean) of the area
[Topological groups, Lie groups](#sec-about-topological-groups), and
[](#sec-profinite) its [locally compact groups](#sec-locally-compact-groups).
Many of the groups whose universal minimal flows are computed in the area
[Dynamical systems and ergodic theory](#sec-about-dynamical-systems) are
automorphism groups of countable structures. The one-sided orders continue the
[bi-orderable groups](#sec-bi-orderable) of the area
[Order, lattices, ordered algebraic structures](#sec-about-order), and the
area [Associative rings and algebras](#sec-about-associative-rings) treats
[orders and zero divisors in group rings](#sec-group-rings). The two
pages on classification rest on the
[countable Borel equivalence relations](#sec-countable-borel) and the
[classification by countable structures](#sec-countable-structures) of the area
[Mathematical logic and foundations](#sec-about-mathematical-logic).

**Conventions.** In [](#sec-group-actions), [](#sec-sylow-theorems), [](#sec-solvable-groups), [](#sec-nilpotent-groups),
and [](#sec-primitive-groups), groups are written multiplicatively, with identity $1$, and they may be infinite unless a statement
says that they are finite. They act from the left, and permutations are composed from right to left. Commutators are
$[g,h]=ghg^{-1}h^{-1}$. On the pages about orders, groups are written
multiplicatively, with identity $1$, except that abelian groups may be written
additively. An order on a group $G$ is a strict total order $<$ of its
elements; it is a *left order* if $g<h$ implies $fg<fh$, a *right order* if
$g<h$ implies $gf<hf$, and a *bi-order* if it is both, for all $f,g,h\in G$.
The one-sided orders of these pages are left orders; elsewhere right orders are used, and
the two kinds correspond to each other with the same positive cone
([](#sec-left-orderable)). The *positive cone* of an order is the set of
elements greater than $1$, without the identity. In
[](#sec-automorphism-groups), $\mathbb{N}=\{0,1,2,\dots\}$, the identity of a
group $G$ is $1_G$, and *isomorphic* means isomorphic as topological groups. In [](#sec-profinite), the identity
of a group $G$ is $e_G$, or $e$, compact groups are Hausdorff, and a space is
*totally disconnected* if its connected components are points.
In [](#sec-groups-acting-on-trees), in [](#sec-small-cancellation), and from
[](#sec-left-orderable) to [](#sec-acylindrically-hyperbolic),
graphs are those of {prf:ref}`def-serre-graph`, with an
inverse for every edge; metric graphs, such as Cayley graphs, have edges of length one;
and actions of groups on metric spaces are by isometries. In [](#sec-cayley-graphs)
graphs are those of {prf:ref}`def-graph`, without loops and multiple edges.
In [](#sec-homology-of-groups) and the three pages after it modules over a group are left modules. In [](#sec-coxeter-groups) and [](#sec-geometric-representation-coxeter-groups)
the set of generators of a Coxeter group may be infinite. On the pages on [representations](#sec-finite-group-representations) and [characters](#sec-finite-group-characters),
groups act from the left, with composition from right to left. Modules are unital.
The inner product of characters is linear in the first variable.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Burnside's book of 1897 is an early account of the theory of finite groups. According to its preface, this theory may be said to date from the time of Cauchy,
and Galois introduced normal subgroups and the division of groups into simple and composite ones (Preface of {cite}`Burnside1897`). Sylow
published his theorems on the subgroups of prime power order in 1872 {cite:p}`Sylow1872`, and in 1885 Frattini introduced the subgroup that bears his name {cite:p}`Frattini1885`.
The pages on these subjects follow the book of Robinson {cite:p}`Robinson1996`.

Schreier and Ulam determined the normal subgroups of the group of all permutations of
$\mathbb{N}$ in 1933 {cite:p}`SchreierUlam1933`. That the topology of this group comes from its
algebraic structure was seen later, with the uniqueness of its Polish topology, proved by
Kallman {cite:p}`Kallman1979`, and the small index property ([](#sec-automorphism-groups)).

The subgroups of free groups were studied by Nielsen {cite:p}`Nielsen1921` and Schreier
{cite:p}`Schreier1927` in the 1920s with combinatorial methods, and the subgroups of free
products by Kurosh {cite:p}`Kurosch1934`. Serre and Bass derived these results from actions of
groups on trees {cite:p}`Serre1977`. The profinite groups come from the Galois theory of
infinite extensions, which Krull developed in 1928 {cite:p}`Krull1928`; the book of Serre on
Galois cohomology gave their theory a systematic form {cite:p}`Serre1964`. Groups with a
one-sided order appear in papers of Cohn {cite:p}`Cohn1957` and Conrad {cite:p}`Conrad1959` of
the late 1950s. Their links with local indicability, with actions on the line, and with the
topology of the space of orders were found from the 1970s on, by Burns and Hale
{cite:p}`BurnsHale1972`, Brodskiĭ {cite:p}`Brodskii1984`, Sikora {cite:p}`Sikora2004`, Navas
{cite:p}`Navas2010`, and others.

Von Dyck studied groups that are given by generators and relations in 1882 {cite:p}`Dyck1882`, and Milnor
compared the growth of fundamental groups with the curvature of manifolds in 1968 {cite:p}`Milnor1968`. Dehn stated the word problem in 1911 and solved it for surface groups by means of hyperbolic
geometry ({cite}`Dehn1911`; {cite}`Dehn1912`). Small cancellation theory made the algebraic side
of this method general, in the work of Tartakovskiĭ {cite:p}`Tartakovskii1949`, Greendlinger
{cite:p}`Greendlinger1960`, and Lyndon {cite:p}`Lyndon1966`. The geometric side became a subject
of its own with Gromov, who made quasi-isometry the basic relation between finitely generated
groups {cite:p}`Gromov1984` and introduced hyperbolic groups {cite:p}`Gromov1987`.
Acylindrically hyperbolic groups, defined by Osin in 2016 {cite:p}`Osin2016`, extend many of the
methods to a much larger class. Coxeter groups come from the study of finite groups that are generated by reflections, and Tits placed them
in a purely algebraic framework (Historical Note to Chapters IV to VI of {cite}`BourbakiLie2002`).

The homology and cohomology groups of a group were defined between 1943 and 1945, by Eilenberg and Mac Lane
{cite:p}`EilenbergMacLane1945Relations` and independently by Freudenthal, Hopf, and Eckmann (Section 2.2 of {cite}`Weibel1999`). Bounded cohomology goes back to Johnson {cite:p}`Johnson1972` and
Trauber, and the paper of Gromov of 1982 {cite:p}`Gromov1982` made it a subject of its own (Introduction of {cite}`Frigerio2017`).

Ulm classified the countable torsion abelian groups in 1933 {cite:p}`Ulm1933`, and Baer the
torsion-free groups of rank one in 1937 {cite:p}`Baer1937`. The theory of Borel reducibility
made it possible to prove that other classes of groups have no classification of this kind.
Thomas and Veličković did this for finitely generated groups in 1999
{cite:p}`ThomasVelickovic1999`, Thomas for torsion-free abelian groups of finite rank in 2003
{cite:p}`Thomas2003JAMS`, and Paolini and Shelah for countable torsion-free abelian groups in
2024 {cite:p}`PaoliniShelah2024`. The proofs on quasi-isometry in
[](#sec-fg-groups-classification), taken from preprints of LogicArtificialis that have not been
refereed ({cite}`LupiniQuasiIsometry2026`; {cite}`LupiniQIKsigma2026`), combine this theory with
small cancellation, hyperbolic groups, and pattern rigidity.

The sources differ in their conventions. Clay and Rolfsen use left orders
{cite:p}`ClayRolfsen2016`, as these pages do, and Glass right orders {cite:p}`Glass1999`. The
meaning of isomorphism in [](#sec-automorphism-groups) is that of Becker and Kechris (Section
1.2 of {cite}`BeckerKechris1996`), and that of total disconnectedness in [](#sec-profinite) is
that of Bourbaki (Chapter I, §11, no. 5 of {cite}`Bourbaki1989`). The History of each page
gives the details.
