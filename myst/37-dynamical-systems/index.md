---
description: "Dynamical systems and ergodic theory, including measure-preserving and ergodic maps, Poincaré recurrence, ergodic theorems, measure-preserving actions, flows and semiflows, omega-limit sets, topological dynamics, universal minimal flows, symbolic dynamics, fixed points in flows, recurrence, entropy, and rotations of the circle."
---

(sec-about-dynamical-systems)=
# Dynamical systems and ergodic theory

This area of [ModernMath](#sec-modernmath) is the area 37-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat measure-preserving,
conservative, and ergodic maps, the ergodic theorems, and the classification of measure-preserving
actions, in the sub-area 37Axx Ergodic theory; in the sub-area 37Bxx Topological dynamics, the limit sets of maps and flows, the topological dynamics of topological
groups, with an emphasis on universal minimal flows, subshifts, and the topological entropy
of maps; in the sub-area 37Cxx Smooth dynamical systems: general theory, flows and
semiflows and the fixed points and periodic points of maps; and, in the sub-area 37Exx Low-dimensional dynamical
systems, the rotations of the circle. Permanent tags assigned in this area
begin with G; items that already had a tag keep it.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the [tree of ModernMath](https://modernmath.com/msc/37-XX/) shows the area with
its sub-areas and subjects. *37Axx Ergodic theory* begins with the
[maps that preserve a measure](#sec-measure-preserving-maps): the rules for
them, their invariant measures, and the first examples. It continues with
[conservative maps and the Poincaré recurrence theorem](#sec-conservative-maps-recurrence),
by which almost every point of a set returns to it infinitely often if the measure is
finite, and with [ergodic maps](#sec-ergodic-maps), whose invariant sets are null or
conull. Then it turns to the averages of a function along the orbits:
[Birkhoff sums and the maximal ergodic theorem](#sec-birkhoff-sums), the
[mean ergodic theorem](#sec-koopman-operator-mean-ergodic-theorem) for the operator that
composes a function with the map, and the convergence at almost every point,
[Birkhoff's pointwise ergodic theorem](#sec-pointwise-ergodic-theorem). It also treats the
[classification of measure-preserving actions](#sec-measure-preserving-classification)
up to conjugacy and orbit equivalence, measured by Borel reducibility. *37Bxx Topological dynamics* begins with
the [omega-limit sets of maps and flows](#sec-omega-limit-sets), which describe where the orbits
go in the long run. It introduces
the [flows of topological groups on compact spaces](#sec-flows), [minimal flows](#sec-minimal),
[the greatest ambit](#sec-ambit), [the universal minimal flow](#sec-umf),
[extremely amenable groups](#sec-ea), whose universal minimal flow is a point,
and [Veech's theorem](#sec-veech) for locally compact groups. It turns to
natural examples of extremely amenable groups, from concentration of measure
in [the Gromov–Milman theorem](#sec-gromov-milman) and from
[Pestov's theorems](#sec-pestov) on groups of homeomorphisms and
automorphisms, continues with
[the universal minimal flow of $S_\infty$](#sec-glasner-weiss), and treats
[the Kechris–Pestov–Todorcevic correspondence](#sec-kpt) between extreme
amenability and structural Ramsey theory. It describes the
[metrizable universal minimal flows](#sec-metrizable) of Polish groups,
computes universal minimal flows by [order expansions](#sec-kpt-umf) and by
[maximal chains](#sec-maximal-chains), studies those of the homeomorphism
groups of [zero-dimensional spaces](#sec-zero-dim) and of
[continua](#sec-continua), and treats
[the semigroup structure of the greatest ambit](#sec-semigroup) and
[discrete groups](#sec-discrete). It ends with groups from analysis and
operator algebras: [a catalogue of extremely amenable groups](#sec-ea-catalogue),
[groups of continuous maps](#sec-maps-transformations),
[automorphism groups of C\*-algebras](#sec-operator-algebras), and
[inductive limits of compact Lie groups](#sec-inductive-limits). The next pages are on symbolic
dynamics: [full shifts and subshifts](#sec-subshifts),
[subshifts of finite type](#sec-subshifts-of-finite-type) with the numbers of their periodic points,
and the Borel complexity of [topological conjugacy of subshifts](#sec-subshift-conjugacy). They are followed by
[the topological entropy of maps of uniform spaces](#sec-topological-entropy), and by the universal minimal
flows of [groups of measurable maps and of measure-space transformations](#sec-measurable-umf)
and of [wreath products](#sec-wreath-umf).
Three more pages treat the
[fixed points of elements of finite order](#sec-torsion-fixed-points) in flows, with groups that have no free
action on a compact space, minimal flows with [meagre orbits](#sec-meagre-orbits) and what they say on the
universal minimal flow, and [topological and Bohr recurrence](#sec-bohr-recurrence) of sets of integers.
*37Cxx Smooth dynamical systems: general theory* treats
[flows and semiflows on topological spaces](#sec-flows-and-semiflows), their orbits, invariant sets, and
semiconjugacies, and the
[fixed points and periodic points of maps of sets](#sec-periodic-points). *37Exx Low-dimensional dynamical systems* treats the
[rotations of the circle](#sec-circle-rotations), whose orbits are either finite or dense, and
[the three gap theorem](#sec-three-gap-theorem) on the arcs between the first points of an orbit.

Many of the groups studied here are Polish groups, the subject of pages of
the area [Topological groups, Lie groups](#sec-about-topological-groups),
whose uniform structures ({prf:ref}`def-uniform-structure`) are those of the
page on topological entropy; the
area [Group theory and generalizations](#sec-about-group-theory) has a page
on [automorphism groups of countable structures](#sec-automorphism-groups).
The [AF algebras](#sec-af-algebras) and the
[Cuntz algebras](#sec-cuntz-algebras), whose automorphism groups appear in this
area, are introduced in the area
[Functional analysis](#sec-about-functional-analysis). The pages on
measure-preserving actions and on subshifts measure classification problems by
the Borel reducibility of the area
[Mathematical logic and foundations](#sec-about-mathematical-logic), with the
[countable Borel equivalence relations](#sec-countable-borel) as benchmarks for subshifts.
The [groups whose topology is determined by a sequence of compact sets](#sec-k-omega-groups) are introduced in the
area Topological groups, Lie groups, and the [theorems of Borsuk–Ulam type](#sec-borsuk-ulam) in the area
[Algebraic topology](#sec-about-algebraic-topology).

**Conventions.** Topological groups and compact spaces are Hausdorff,
except on the pages about topological entropy, on flows and semiflows, on omega-limit sets, on full shifts and subshifts, and
on fixed points and periodic points, which say so. A flow is a continuous action of a topological
group on a compact space ({prf:ref}`def-flow`); on the pages about flows and semiflows and about
omega-limit sets it is, more generally, a continuous action of a topological monoid of times
on a topological space ({prf:ref}`def-topological-flow`). Measures, measurable maps, and the words almost everywhere are
those of the area [Measure and integration](#sec-about-measure-and-integration);
the pages on single maps fix the rest of their notation on the page on
[measure-preserving maps](#sec-measure-preserving-maps). Actions
are left actions. Which uniform structure of a group is called left and which right is
a matter of convention; the names used here are fixed in {prf:ref}`def-ruc`.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Topological dynamics goes back to Poincaré and to Birkhoff, whose first paper on it is of 1912
{cite:p}`Birkhoff1912`. Its first systems were given by differential equations; the book of
Gottschalk and Hedlund of 1955 treats actions of arbitrary topological groups
{cite:p}`GottschalkHedlund1955`. Ellis introduced the universal minimal flow in 1960, for
discrete groups {cite:p}`Ellis1960`, and Veech proved in 1977 that every locally compact group
acts freely on a compact space {cite:p}`Veech1977`.

At the other extreme are the groups whose flows all have fixed points. Herer and Christensen
found the first of them in 1975 {cite:p}`HererChristensen1975`, and Gromov and Milman in 1983 a
method, the concentration of measure, which applies to the unitary group of a Hilbert space
{cite:p}`GromovMilman1983`. Giordano and Pestov applied it to groups from operator algebras and
ergodic theory {cite:p}`GiordanoPestov2007`. Pestov showed in 1998 how Ramsey's theorem leads to
further examples {cite:p}`Pestov1998`, Glasner and Weiss described the universal minimal flow of
$S_\infty$ in 2002 {cite:p}`GlasnerWeiss2002`, and Kechris, Pestov, and Todorcevic explained both
results in 2005 by a correspondence with structural Ramsey theory {cite:p}`KPT2005`. Ben Yaacov,
Melleray, and Tsankov proved in 2017 that a metrizable universal minimal flow of a Polish group
has a comeagre orbit {cite:p}`BYMT2017`.

Ergodic theory grew out of mechanics as well. Poincaré proved the recurrence theorem in 1890, for
solutions of differential equations that preserve a volume (§ 8, pp. 69–73 of {cite}`Poincare1890TroisCorps`), and
Birkhoff and Smith introduced ergodic transformations in 1928, under the name metrically transitive
(p. 365 of {cite}`BirkhoffSmith1928`). In 1931 von Neumann proved the mean ergodic theorem
{cite:p}`vonNeumann1932Ergodic`, and Birkhoff, shortly afterwards, the pointwise ergodic theorem
{cite:p}`Birkhoff1931`. Halmos asked in 1956 when two measure-preserving transformations are conjugate
{cite:p}`Halmos1956`. Foreman, Rudolph, and Weiss showed in 2011 that conjugacy of ergodic
transformations is not Borel {cite:p}`ForemanRudolphWeiss2011`. The coarser relation of orbit
equivalence was introduced by Dye in 1959 {cite:p}`Dye1959`. Topological entropy was defined in
1965 by Adler, Konheim, and McAndrew {cite:p}`AdlerKonheimMcAndrew1965`, and Clemens determined
the complexity of conjugacy of subshifts over the integers in 2009 {cite:p}`Clemens2009`.

Many results of the last pages, on groups of continuous and of measurable maps, automorphism
groups of C*-algebras, inductive limits, wreath products, fixed points of elements of finite order,
meagre orbits, and minimal homeomorphisms of the
infinite torus, come from manuscripts of 2026 that have not been refereed. The Histories of
these pages name them and their authors.
