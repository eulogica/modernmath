---
description: "Topological and Polish groups, locally compact groups, Pontryagin duality, Bohr compactifications, free Boolean groups, unitary representations, topological groupoids, and properly discontinuous actions."
---

(sec-about-topological-groups)=
# Topological groups, Lie groups

This area of [ModernMath](#sec-modernmath) is the area 22-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat topological groups: their
general theory, without assuming them metrizable; Polish groups, the
topological groups whose topology is separable and completely metrizable, and
their main classes; locally compact groups, Pontryagin duality, and
categories of topological abelian groups; unitary representations of locally
compact groups and Moore groups; topological groupoids and their
cohomology; semigroups of ultrafilters; increasing unions of groups, free Boolean groups, and Bohr compactifications; and the properly discontinuous actions of discrete groups. Permanent tags assigned in this area
begin with F; items that already had a tag keep it.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary codes; the map on
the [front page](#sec-modernmath) shows these groups, and the
[tree of ModernMath](https://modernmath.com/msc/22-XX/) shows the area with its sub-areas and
subjects. *22Axx Topological and differentiable algebraic systems* covers
[group topologies and the neighbourhoods of the identity](#sec-topological-groups),
[subgroups, quotients, products, inverse limits, the isomorphism theorems, and short exact sequences](#sec-subgroups-quotients-products),
[separation](#sec-separation), where a $T_0$ group turns out to be completely regular,
[the connected component and its relatives](#sec-connectedness), the
[left, right, two-sided, and Roelcke uniformities and uniform groups](#sec-group-uniformities),
the [Raikov and Weil completions](#sec-group-completions), and the
[groups of units](#sec-groups-of-units) of topological rings, with the general and special
linear groups. It then turns to [Polish groups and their metrics](#sec-polish-groups),
[subgroups, quotients, and homomorphisms](#sec-subgroups-quotients), and
[universal Polish groups](#sec-universal), and takes up the main classes of Polish groups in
turn: [non-Archimedean groups](#sec-non-archimedean), [TSI groups](#sec-tsi),
[CLI groups](#sec-cli), and [abelian groups](#sec-abelian). It treats increasing unions of groups and
[the groups whose topology is determined by a sequence of compact sets](#sec-k-omega-groups),
[free Boolean topological groups](#sec-free-boolean-groups), the
[Bohr compactification](#sec-bohr-compactification) with the minimally almost periodic groups, and the
idempotents of compact semigroups and the
[semigroup of the ultrafilters on a semigroup](#sec-ultrafilter-semigroups). It ends with
[topological groupoids and their continuous cohomology](#sec-topological-groupoids), the
[cohomological length of groupoids](#sec-cohomological-length-groupoids), and the equivalence of
[exactness and amenability at infinity](#sec-exactness-amenability-groupoids) for étale
groupoids. *22Bxx Locally compact abelian groups (LCA groups)* treats
[the group of real numbers modulo a period](#sec-circle-group), which is isomorphic to the circle group, with its dense
subgroups, and [Pontryagin duality](#sec-pontryagin-duality), and shows that
[the Hausdorff, the locally compact, and the Polish abelian groups](#sec-categories-abelian-groups)
form quasi-abelian categories that are not abelian, with many thick subcategories, Pontryagin
duality as an equivalence, and the known projective and injective objects. *22Dxx Locally compact
groups and their algebras* treats
[locally compact groups, the open mapping theorem, and Haar
measure](#sec-locally-compact-groups),
[van Dantzig's theorem on totally disconnected groups](#sec-van-dantzig),
[locally compact Polish groups](#sec-locally-compact),
[unitary representations,
group C*-algebras, and the dual of a locally compact group](#sec-unitary-duals),
and [Moore groups](#sec-moore-groups), whose irreducible unitary representations are all
finite-dimensional. It also determines
[the pairs of Fell and Pedersen
ranks of Moore groups](#sec-ranks-moore-groups). *22Fxx
Noncompact transformation groups* treats the
[properly discontinuous actions](#sec-properly-discontinuous-actions) of discrete groups, such
as those of the discrete subgroups of a locally compact group on its quotients by compact
subgroups, and the covering maps that they give.

The area [Group theory and generalizations](#sec-about-group-theory) treats
[automorphism groups of countable structures](#sec-automorphism-groups) and
[profinite groups](#sec-profinite), and the area
[General topology](#sec-about-general-topology) treats
[Baire category and automatic continuity](#sec-automatic-continuity) for
Polish groups. The area
[Mathematical logic and foundations](#sec-about-mathematical-logic) treats the
[actions of Polish groups](#sec-actions) and studies their orbit equivalence
relations under Borel reducibility, showing
[how the classes of Polish groups are reflected in them](#sec-orbit-classes);
it also treats, as [Polish subgroups](#sec-polish-subgroups), the subgroups
that carry a Polish group topology of their own, finer than the relative one.
The area [Dynamical systems and ergodic theory](#sec-about-dynamical-systems)
uses the right uniformity of [](#sec-group-uniformities) for its greatest
ambits, and many of the groups whose universal minimal flows it computes are
Polish groups. [](#sec-categories-abelian-groups) uses the quasi-abelian
categories of the area
[Category theory; homological algebra](#sec-about-category-theory)
([](#sec-quasi-abelian-categories)), which applies them further to
[the left heart of the category of abelian Polish groups](#sec-left-heart-polish)
and [the exact completion of the category of all Polish groups](#sec-exact-completion-polish).
The cohomological length of the Weyl groupoid of a Cartan pair agrees with the
derivation and automorphism lengths of the area
[Functional analysis](#sec-about-functional-analysis)
([](#sec-derivation-automorphism-length)) once it is at least $1$
({prf:ref}`cor-la-gcl-cartan`). The Fell and Pedersen ranks of Moore groups are those
of their group C*-algebras, defined in the same area
([](#sec-spectral-ranks)).

**Conventions.** The pages on topological groups in general, from
[](#sec-topological-groups) to [](#sec-groups-of-units) and from
[](#sec-pontryagin-duality) to [](#sec-van-dantzig), from
[](#sec-k-omega-groups) to [](#sec-bohr-compactification), and
[](#sec-properly-discontinuous-actions)
do not assume that topological groups are Hausdorff; locally compact and
compact groups are. The identity of a group $G$ is $e_G$, or $e$, and
$\mathcal{V}(e_G)$ is the filter of its neighbourhoods. The right uniformity
of $G$ has the entourages $\{(x,y):yx^{-1}\in V\}$ and the left uniformity
the entourages $\{(x,y):x^{-1}y\in V\}$, for $V\in\mathcal{V}(e_G)$; the right uniformity is the
one of {prf:ref}`def-ruc`. A group is *complete*, or Raikov complete, when it is
complete for its two-sided uniformity, and *Weil complete* when it is
complete for its left (equivalently, its right) uniformity; elsewhere *complete*
is also used for Weil complete. A space is *totally disconnected* if its connected
components are points; elsewhere such spaces are also called hereditarily disconnected
({prf:ref}`rem-kinds-of-disconnectedness`). In the categories of topological
groups of [](#sec-categories-abelian-groups) the morphisms are the continuous
homomorphisms, and a Polish subgroup is as in
{prf:ref}`def-cc-polish-subgroup`; elsewhere these subgroups are called
Polishable. Exact, left exact, and right exact functors between quasi-abelian
categories are as in {prf:ref}`def-exact-functors`; the pages on category theory also use
*left exact* for functors that preserve finite limits
({prf:ref}`def-preserve-reflect-create`).

On the pages about Polish groups, from [](#sec-polish-groups) to [](#sec-abelian) and
[](#sec-locally-compact), $\mathbb{N}=\{0,1,2,\dots\}$, and $\mathbb{N}^{\mathbb{N}}$ is the
Baire space. A Polish space is a separable, completely metrizable topological space. The
identity of a group $G$ is $1_G$. An isomorphism of topological groups is an algebraic
isomorphism that is also a homeomorphism, and *isomorphic* always means isomorphic as
topological groups. A metric $d$ on $G$ is left-invariant if $d(gh,gk)=d(h,k)$, right-invariant
if $d(hg,kg)=d(h,k)$, and two-sided invariant if it is both. For a closed subgroup $H$ of $G$,
$G/H$ is the space of left cosets $gH$; elsewhere right cosets are used, and the results hold
for either. We write *non-Archimedean*, *TSI*, and *CLI*; elsewhere *cli* is also written.

The pages on groupoids, [](#sec-topological-groupoids) and
[](#sec-cohomological-length-groupoids), write $s$ and $r$ for the source and range maps, let
the transformation groupoid of a left action have the arrows $(x,h)$ from $x$ to $hx$, and use
the sign $b\circ r-b\circ s$ for coboundaries in degree one; elsewhere the source map is also
written $d$, and right actions are used. Phantom lengths are as in
{prf:ref}`def-la-phantom-length`. The page on exactness,
[](#sec-exactness-amenability-groupoids), writes the transformation groupoid of a left action as
the set of pairs $(y,g)$ with $p(y)=r(g)$, from $g^{-1}y$ to $y$ ({prf:ref}`def-gex-amenable`).

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The continuous groups of Lie were studied before there was a general notion of topological
group. Schreier gave one in 1925 {cite:p}`Schreier1925`. Van Dantzig developed the theory from
1931 on, for groups with a countable basis {cite:p}`VanDantzig1931, VanDantzig1932`. Birkhoff
and Kakutani found in 1936 when a topological group is metrizable
{cite:p}`Birkhoff1936, Kakutani1936`. Weil introduced uniform spaces in 1937 (notes to Section
35, p. 316 of {cite}`Willard1970`), and in the book of 1940 on integration in topological groups
gave an account of the theory without assumptions of countability {cite:p}`Weil1940`. Raikov
proved in 1946 that every Hausdorff group has a completion for its two-sided uniformity
{cite:p}`Raikov1946`.

Haar constructed the invariant measure in 1933, on the locally compact groups with a countable
basis {cite:p}`Haar1933`. In the following year Pontryagin published the duality between compact
and discrete abelian groups, under the same restriction {cite:p}`Pontrjagin1934`, and van Kampen
extended it to all locally compact abelian groups {cite:p}`VanKampen1935`. Moskowitz began the
homological algebra of these groups in 1967 {cite:p}`Moskowitz1967`. Hoffmann and Spitzweck
showed in 2007 that they form a quasi-abelian category {cite:p}`HoffmannSpitzweck2007`, and
Lupini treated the abelian Polish groups in this way in 2024 {cite:p}`Lupini2024Heart`.

The theorem of Peter and Weyl of 1927 on the representations of compact groups
{cite:p}`PeterWeyl1927` was followed in 1943 by that of Gelfand and Raikov, by which every
locally compact group has enough irreducible unitary representations to separate its points
{cite:p}`GelfandRaikov1943`. Fell described the topology of the dual in 1960 {cite:p}`Fell1960`.
Around 1970 Moore and Robertson determined the groups whose irreducible unitary representations
are all finite-dimensional {cite:p}`Moore1972, Robertson1969`. The pairs of ranks of these
groups were found by LogicArtificialis with Alessandro Codenotti and Francesco Milizia, in a
preprint of 2026 that has not been refereed {cite:p}`CodenottiLupiniMilizia2026`.

Banach studied in 1931 the groups that are now called Polish, and proved that their continuous
surjective homomorphisms are open {cite:p}`Banach1931`. Klee proved in 1952 that a two-sided
invariant metric on such a group is complete {cite:p}`Klee1952`. Uspenskij showed in 1986 that
the group of homeomorphisms of the Hilbert cube contains every topological group with a
countable basis {cite:p}`Uspenskij1986`. The book of Becker and Kechris of 1996 studies the
actions of Polish groups with the methods of descriptive set theory {cite:p}`BeckerKechris1996`.

Groupoids are due to Brandt, in 1926 {cite:p}`Brandt1926`, and topological groupoids to
Ehresmann {cite:p}`Ehresmann1959`. Renault's book of 1980 treats their cohomology and their
C*-algebras {cite:p}`Renault1980`. The results on the cohomological length of groupoids
{cite:p}`LupiniGroupoidLength2026` and on the exactness of étale groupoids
{cite:p}`LupiniExactness2026` are from preprints of LogicArtificialis, which have not been
refereed. Discontinuous groups were studied by Poincaré in 1882, as groups of motions of the
half-plane {cite:p}`Poincare1882`.

The pages on topological groups in general follow the book of Außenhofer, Dikranjan, and
Giordano Bruno {cite:p}`AussenhoferDikranjanGiordanoBruno2022` and the treatise of Bourbaki
{cite:p}`Bourbaki1989`. The left and right uniformities are as in Chapter III, §3, no. 1 of
{cite}`Bourbaki1989`, and the two notions of completeness as in Chapter 7 of
{cite}`AussenhoferDikranjanGiordanoBruno2022`; the complete groups of Bourbaki are the Weil
complete ones. Totally disconnected spaces are defined as by Bourbaki (Chapter I, §11, no. 5 of
{cite}`Bourbaki1989`) and by Engler and Prestel (Section 5.1 of {cite}`EnglerPrestel2005`);
Außenhofer, Dikranjan, and Giordano Bruno call them hereditarily disconnected. The exact functors
are those of Section 2.3 of {cite}`Lupini2024Heart`. The pages on Polish groups follow the
books of Becker and Kechris (Section 1.2 of {cite}`BeckerKechris1996`) and of Gao
{cite:p}`Gao2009`. Gao works with right cosets (Section 2.2 of {cite}`Gao2009`) and writes cli
(Definition 2.2.5 of {cite}`Gao2009`); the abbreviations TSI and CLI are used as by Gao and Xuan
{cite:p}`GaoXuan2014`. In the book of Renault the source map is $d$, and groupoids act on the
right.
