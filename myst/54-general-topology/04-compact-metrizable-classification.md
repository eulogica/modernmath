(sec-compact-metrizable-classification)=
# Classification of compact metrizable spaces

Nonempty compact metrizable spaces are coded by the nonempty compact subsets of the
Hilbert cube,
and homeomorphism becomes an analytic equivalence relation on a standard Borel
space. Some classes have concrete invariants, such as the genus of a closed
orientable surface. In general, homeomorphism of compact metrizable spaces is as
complicated as an orbit equivalence relation of a Polish group action can be
({prf:ref}`thm-zielinski-compact-homeomorphism`), and the same holds when the spaces
carry closed relations. Equipping the spaces with metrics changes the picture: isometry is
smooth, while bi-Lipschitz homeomorphism is a complete $K_\sigma$ equivalence
relation.

:::{prf:definition} Compact metrizable structures
:label: def-compact-metrizable-structure

All spaces on this page are nonempty. Every compact metrizable space is homeomorphic
to a compact subset of the Hilbert cube $Q=[0,1]^{\mathbb{N}}$
({prf:ref}`thm-compact-metrizable`). The cube is metrizable by
{prf:ref}`thm-hilbert-cube` and compact by {prf:ref}`thm-tychonoff`. Hence the space
$K(Q)$ of nonempty compact subsets of $Q$, with the Vietoris topology
({prf:ref}`def-vietoris-topology`), is compact by {prf:ref}`thm-vietoris-compact`
and metrizable by {prf:ref}`cor-hausdorff-vietoris`, and homeomorphism of compact
metrizable spaces is an equivalence relation on $K(Q)$
({prf:ref}`prop-homeomorphism-compact`). For a countable relational language
$L$, a *compact metrizable $L$-structure* is a compact metrizable space $M$
with a closed relation $R^M\subseteq M^n$ for each $n$-ary symbol $R$ of $L$; it is a
*compact metric structure* if a compatible metric is fixed. Two such
structures are *homeomorphically isomorphic* if a homeomorphism carries the
relations of one onto those of the other; for compact metric structures one also
considers isometric and bi-Lipschitz isomorphism.
:::

:::{prf:example} Closed orientable surfaces
:label: ex-surfaces-genus

A closed orientable surface is classified up to homeomorphism by its genus, a
natural number computed from a finite triangulation; so homeomorphism of closed
orientable surfaces is Borel bireducible with $\mathrm{id}(\mathbb{N})$.
:::

:::{prf:theorem} Homeomorphic isomorphism of compact metrizable structures
:label: thm-zielinski

For every countable relational language $L$, homeomorphic isomorphism of compact
metrizable $L$-structures is Borel bireducible with the universal orbit equivalence
relation $E_{\mathrm{orb}}$ ({prf:ref}`thm-universal-orbit-er`). The case of the empty language is
homeomorphism of compact metrizable spaces
({prf:ref}`thm-zielinski-compact-homeomorphism`).
:::

:::{prf:corollary}
:label: cor-commutative-cstar-complete

The map $K\mapsto C(K)$ is a Borel reduction of homeomorphism of compact metrizable
spaces to isomorphism of separable unital commutative C*-algebras, and the map taking
$K$ to its simplex of Borel probability measures is a Borel reduction of the same
relation to affine homeomorphism of metrizable Choquet simplices.
Both relations are Borel reducible to orbit equivalence relations of Polish group
actions ({prf:ref}`thm-separable-cstar-orbit` and {prf:ref}`thm-nuclear-turbulent`),
so both are Borel bireducible with $E_{\mathrm{orb}}$
({prf:ref}`thm-zielinski-compact-homeomorphism`). Compare{prf:ref}`thm-sabok` on
simple separable C*-algebras, and Gelfand duality
({prf:ref}`thm-commutative-gelfand-naimark`).
:::

:::{prf:theorem}
:label: thm-compact-metric-structures

Let $L$ be a countable relational language.

1. Isometric isomorphism of compact metric $L$-structures is smooth; the case of the empty
   language is{prf:ref}`thm-gromov-compact`.
1. Bi-Lipschitz isomorphism of compact metric $L$-structures is Borel
   bireducible with the complete $K_\sigma$ equivalence relation ({prf:ref}`thm-rosendal`); the case of the empty language is bi-Lipschitz homeomorphism of compact metric spaces.
:::

:::{prf:remark} Locally compact and Roelcke precompact groups
:label: rem-compact-structures-groups

Compact metrizable structures apply to Polish groups with
canonical compactifications. Topological isomorphism of locally compact Polish
groups, and of Roelcke precompact Polish groups, is Borel reducible to
$E_{\mathrm{orb}}$; for the
non-Archimedean groups in these classes it is classifiable by countable
structures.
:::

% history

The classification of closed surfaces is older than the notion of a topological space. Brahana
gave a complete combinatorial account of the reduction of a polygon with identified sides to a
normal form in 1921 {cite:p}`Brahana1921`, and Radó proved in 1925 that every surface with a
countable basis can be triangulated {cite:p}`Rado1925`. For compact metrizable spaces in
general, and for metric spaces, the difficulty of the classification is measured by Borel
reductions; the history of the metric side is in [](#sec-polish-metric-spaces).

Kechris and Solecki showed that homeomorphism of compact metrizable spaces is reducible to an
orbit equivalence relation of a Polish group action, by means of $Z$-sets in the Hilbert cube
(Exercise 4.21 of {cite}`Hjorth2000`). Farah, Toms, and Törnquist proved this again in their work
on nuclear C*-algebras (Theorem 1.4 of {cite}`FarahTomsTornquist2014`). Whether every such
relation is in turn reducible to homeomorphism of compact metrizable spaces was asked, among
others, by Gao and Kechris (Problem 10.3 of {cite}`GaoKechris2003`). Sabok proved in 2016 that
affine homeomorphism of metrizable Choquet simplices is of this maximal complexity
{cite:p}`Sabok2016`, and in the same year Zielinski deduced the answer for compact spaces, by
coding a closed relation on a compact space in the topology of another one
{cite:p}`Zielinski2016`.

The structures of {prf:ref}`def-compact-metrizable-structure` are from the paper of Rosendal and
Zielinski of 2018, which began with a question of Caprace on the isomorphism of totally
disconnected locally compact groups (Section 1 of {cite}`RosendalZielinski2018`). They proved
{prf:ref}`thm-zielinski` for all languages, gave a direct proof of the reduction in the other
direction that does not use Sabok's construction, and recovered Sabok's theorem from it. In
{prf:ref}`thm-compact-metric-structures`, the first part is a modification of Gromov's proof for
compact metric spaces {cite:p}`Gromov1999`; the second extends a theorem that Rosendal proved
for compact metric spaces in 2005 {cite:p}`Rosendal2005`. The last statement of
{prf:ref}`rem-compact-structures-groups` was proved independently, by other means, by Kechris,
Nies, and Tent, who also showed that the bound is attained {cite:p}`KechrisNiesTent2018`.

The text follows the papers of Zielinski and of Rosendal and Zielinski, and Gao's book
{cite:p}`Gao2009` for the coding of the spaces and the example of surfaces.
