---
description: "Group theory and geometric group theory, including profinite and hyperbolic groups, groups acting on trees, quasi-isometries, and classification."
---

(sec-about-group-theory)=
# Group theory and generalizations

This area of [ModernMath](#sec-modernmath) is the area 20-XX of MSC2020, the
Mathematics Subject Classification. Its entries treat automorphism groups of
countable structures, profinite groups, groups acting on trees and one-sided orders on
groups, the geometric group theory of small cancellation, quasi-isometries and
hyperbolic groups, and the classification of finitely generated groups and of
countable abelian groups, measured by Borel reducibility.
Permanent tags assigned in this area begin with E; items that already had a
tag keep it.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/20-XX/) shows the area
with its sub-areas and subjects. *20Bxx Permutation groups* treats
[automorphism groups of countable structures](#sec-automorphism-groups).
*20Exx Structure and classification of infinite or finite groups* treats
[groups acting on trees](#sec-groups-acting-on-trees), with amalgamated free products,
HNN extensions and graphs of groups, and [profinite groups](#sec-profinite). *20Fxx Special aspects of infinite or
finite groups* turns to [left-orderable groups](#sec-left-orderable) and
[the criteria for left-orderability](#sec-orderability-criteria), the
[realisation of orders by actions on the line](#sec-dynamical-realisation),
[Conradian orders](#sec-conradian) and [spaces of orders](#sec-spaces-of-orders);
then to [small cancellation](#sec-small-cancellation),
[quasi-isometries of finitely generated groups](#sec-quasi-isometries),
[hyperbolic groups and patterns of geodesics](#sec-hyperbolic-groups) and
[acylindrically hyperbolic groups](#sec-acylindrically-hyperbolic), and ends with the
[classification of finitely generated groups](#sec-fg-groups-classification) up to
isomorphism, commensurability, virtual isomorphism and quasi-isometry.
*20Kxx Abelian groups* treats the
[classification of countable abelian groups](#sec-abelian-classification),
from the Ulm invariants and Baer's types to the torsion-free groups of finite
rank and the Borel completeness of torsion-free abelian groups.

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
entries on classification rest on the
[countable Borel equivalence relations](#sec-countable-borel) and the
[classification by countable structures](#sec-countable-structures) of the area
[Mathematical logic and foundations](#sec-about-mathematical-logic).

**Conventions.** In the entries on orders, groups are written
multiplicatively, with identity $1$, except that abelian groups may be written
additively. An order on a group $G$ is a strict total order $<$ of its
elements; it is a *left order* if $g<h$ implies $fg<fh$, a *right order* if
$g<h$ implies $gf<hf$, and a *bi-order* if it is both, for all $f,g,h\in G$.
The one-sided orders of these entries are left orders, as in
{cite}`ClayRolfsen2016`; Glass works with right orders {cite}`Glass1999`, and
the two kinds correspond to each other with the same positive cone
([](#sec-left-orderable)). The *positive cone* of an order is the set of
elements greater than $1$, without the identity. In
[](#sec-automorphism-groups), $\mathbb{N}=\{0,1,2,\dots\}$, the identity of a
group $G$ is $1_G$, and *isomorphic* means isomorphic as topological groups
(Section 1.2 of {cite}`BeckerKechris1996`). In [](#sec-profinite), the identity
of a group $G$ is $e_G$, or $e$, compact groups are Hausdorff, and a space is
*totally disconnected* if its connected components are points, as in
Chapter I, §11, no. 5 of {cite}`Bourbaki1989`.
In [](#sec-groups-acting-on-trees) and
[](#sec-left-orderable)–[](#sec-acylindrically-hyperbolic),
graphs are graphs in the sense of Serre ({prf:ref}`def-serre-graph`), with an
inverse for every edge; metric graphs, such as Cayley graphs, have edges of length one;
and actions of groups on metric spaces are by isometries.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
