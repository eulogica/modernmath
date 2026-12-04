(sec-about-topological-groups)=
# Topological groups, Lie groups

This area of [ModernMath](#sec-modernmath) is the area 22-XX of MSC2020, the
Mathematics Subject Classification. Its entries treat topological groups: their
general theory, without assuming them metrizable; Polish groups, the
topological groups whose topology is separable and completely metrizable, and
their main classes; locally compact groups, Pontryagin duality and
categories of topological abelian groups; unitary representations of locally
compact groups and Moore groups; and topological groupoids and their
cohomology. Permanent tags assigned in this area
begin with F; items that already had a tag keep it.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/22-XX/) shows the area
with its sub-areas and subjects. *22Axx Topological and differentiable
algebraic systems* covers
[group topologies and the neighbourhoods of the identity](#sec-topological-groups),
[subgroups, quotients, products, inverse limits and the isomorphism theorems](#sec-subgroups-quotients-products),
[separation](#sec-separation), where a $T_0$ group turns out to be completely
regular, [the connected component and its relatives](#sec-connectedness), the
[left, right, two-sided and Roelcke uniformities](#sec-group-uniformities) and
the [Raikov and Weil completions](#sec-group-completions). It then turns to
[Polish groups and their metrics](#sec-polish-groups),
[subgroups, quotients and homomorphisms](#sec-subgroups-quotients) and
[universal Polish groups](#sec-universal), and takes up the main classes of
Polish groups in turn: [non-Archimedean groups](#sec-non-archimedean),
[TSI groups](#sec-tsi), [CLI groups](#sec-cli) and
[abelian groups](#sec-abelian). It ends with
[topological groupoids and their continuous cohomology](#sec-topological-groupoids)
and, from a preprint of LogicArtificialis whose proofs are reproduced in
[](#sec-proofs-cohomological-length-groupoids), the
[cohomological length of groupoids](#sec-cohomological-length-groupoids). *22Bxx Locally compact abelian groups (LCA
groups)* treats [Pontryagin duality](#sec-pontryagin-duality), and shows that
[the Hausdorff, the locally compact and the Polish abelian groups](#sec-categories-abelian-groups)
form quasi-abelian categories that are not abelian, with many thick
subcategories, Pontryagin duality as an equivalence and the known projective
and injective objects. *22Dxx Locally compact groups and their algebras*
treats [locally compact groups, the open mapping theorem and Haar
measure](#sec-locally-compact-groups),
[van Dantzig's theorem on totally disconnected groups](#sec-van-dantzig),
[locally compact Polish groups](#sec-locally-compact), [unitary representations,
group C*-algebras and the dual of a locally compact group](#sec-unitary-representations),
and [Moore groups](#sec-moore-groups), whose irreducible unitary representations are all
finite-dimensional. From a manuscript of LogicArtificialis with Alessandro
Codenotti and Francesco Milizia, whose proofs are reproduced in
[](#sec-proofs-ranks-moore-groups), it determines [the pairs of Fell and Pedersen
ranks of Moore groups](#sec-ranks-moore-groups).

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

**Conventions.** The entries on topological groups in general, from
[](#sec-topological-groups) to [](#sec-group-completions) and from
[](#sec-pontryagin-duality) to [](#sec-van-dantzig), follow
{cite}`AussenhoferDikranjanGiordanoBruno2022` and {cite}`Bourbaki1989`.
Topological groups are not assumed to be Hausdorff there; locally compact and
compact groups are. The identity of a group $G$ is $e_G$, or $e$, and
$\mathcal{V}(e_G)$ is the filter of its neighbourhoods. The right uniformity
of $G$ has the entourages $\{(x,y):yx^{-1}\in V\}$ and the left uniformity
the entourages $\{(x,y):x^{-1}y\in V\}$, for $V\in\mathcal{V}(e_G)$, as in
Chapter III, §3, no. 1 of {cite}`Bourbaki1989`; the right uniformity is the
one of {prf:ref}`def-ruc`. A group is *complete* when it is complete in the
sense of Raikov, for its two-sided uniformity, and *Weil complete* when it is
complete for its left (equivalently, its right) uniformity, as in Chapter 7 of
{cite}`AussenhoferDikranjanGiordanoBruno2022`; Bourbaki's complete groups are
the Weil complete ones. A space is *totally disconnected* if its connected
components are points, as in Chapter I, §11, no. 5 of {cite}`Bourbaki1989` and
Section 5.1 of {cite}`EnglerPrestel2005`; Außenhofer, Dikranjan and Giordano
Bruno call such spaces hereditarily disconnected
({prf:ref}`rem-kinds-of-disconnectedness`). In the categories of topological
groups of [](#sec-categories-abelian-groups) the morphisms are the continuous
homomorphisms, and a Polish subgroup is as in
{prf:ref}`def-cc-polish-subgroup`; the cited papers call these subgroups
Polishable. Exact, left exact and right exact functors between quasi-abelian
categories are as in {prf:ref}`def-exact-functors`, which follows Section 2.3
of {cite}`Lupini2024Heart`; the entries on category theory also use
*left exact* for functors that preserve finite limits
({prf:ref}`def-preserve-reflect-create`).

The entries on Polish groups, from [](#sec-polish-groups) to
[](#sec-abelian) and [](#sec-locally-compact), follow
{cite}`BeckerKechris1996` and {cite}`Gao2009`. There
$\mathbb{N}=\{0,1,2,\dots\}$, and $\mathbb{N}^{\mathbb{N}}$ is the Baire space.
A Polish space is a separable, completely metrizable topological space. The
identity of a group $G$ is $1_G$. An isomorphism of topological groups is an
algebraic isomorphism that is also a homeomorphism, and *isomorphic* always
means isomorphic as topological groups (Section 1.2 of
{cite}`BeckerKechris1996`). A metric $d$ on $G$ is left-invariant if
$d(gh,gk)=d(h,k)$, right-invariant if $d(hg,kg)=d(h,k)$, and two-sided
invariant if it is both. For a closed subgroup $H$ of $G$, $G/H$ is the space
of left cosets $gH$, as in {cite}`BeckerKechris1996`; Gao works with right
cosets (Section 2.2 of {cite}`Gao2009`), and the results quoted from him hold
for either. We write *non-Archimedean*, *TSI* and *CLI*, as Gao and Xuan do
{cite}`GaoXuan2014`; Gao writes *cli* (Definition 2.2.5 of {cite}`Gao2009`).

The entries on groupoids, [](#sec-topological-groupoids)
to [](#sec-proofs-cohomological-length-groupoids), write $s$ and $r$ for the
source and range maps, let the transformation groupoid of a left action have
the arrows $(x,h)$ from $x$ to $hx$, and use the sign $b\circ r-b\circ s$ for
coboundaries in degree one; Renault {cite}`Renault1980` writes $d$ for the source
map and uses right actions. Phantom lengths are as in
{prf:ref}`def-la-phantom-length`.

**Status of the seed entries.** The seed entries were drafted with the help of
an AI assistant from the full texts of the cited books and papers, in the
editor's reference library. Every statement and attribution was checked
against the full text of the work cited for it, with the locator given there.
Attributions to authors whose works are not cited directly are those of the
cited works, and say so. The short proofs follow the cited sources, except for
a few short deductions from cited results in the entries on topological groups
in general, such as the proof of {prf:ref}`prop-compact-discrete-abelian`. The
bibliographic records of the entries on topological groups in general were
checked against the publisher's record or the publisher's copy of the edition
read, and these entries were then reviewed against the same sources by a
second AI assistant, which corrected some proofs, hypotheses and locators. The bibliographic records of the entries on Polish
groups were checked against MathSciNet, Crossref or the publisher's copy. The entries on
groupoids (2 December 2026) were drafted in the same way, from the full texts of
the cited works and of the preprint whose results they state; their bibliographic
records were checked against Crossref, MathSciNet or Zenodo. The
entries have not yet been reviewed by the editor or by experts.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
