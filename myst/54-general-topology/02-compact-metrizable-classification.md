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

All spaces in this entry are nonempty. Every compact metrizable space is homeomorphic
to a compact subset of the Hilbert cube $Q=[0,1]^{\mathbb{N}}$
({prf:ref}`thm-hilbert-cube`), and the space $K(Q)$ of nonempty compact subsets of
$Q$, with the Vietoris topology ({prf:ref}`prop-homeomorphism-compact`), is compact
metrizable (Section 1.1 of {cite}`Gao2009`); so homeomorphism of compact metrizable
spaces is an equivalence relation on $K(Q)$. For a countable relational language
$L$, a *compact metrizable $L$-structure* is a compact metrizable space $M$
with a closed relation $R^M\subseteq M^n$ for each $n$-ary symbol $R$ of $L$; it is a
*compact metric structure* if a compatible metric is fixed. Two such
structures are *homeomorphically isomorphic* if a homeomorphism carries the
relations of one onto those of the other; for compact metric structures one also
considers isometric and bi-Lipschitz isomorphism
(Section 1 of {cite}`RosendalZielinski2018`).
:::

:::{prf:example} Closed orientable surfaces
:label: ex-surfaces-genus

A closed orientable surface is classified up to homeomorphism by its genus, a
natural number computed from a finite triangulation; so homeomorphism of closed
orientable surfaces is Borel bireducible with $\mathrm{id}(\mathbb{N})$
(Example 15.1.1 of {cite}`Gao2009`).
:::

:::{prf:theorem} Rosendal–Zielinski
:label: thm-zielinski

For every countable relational language $L$, homeomorphic isomorphism of compact
metrizable $L$-structures is Borel bireducible with the universal orbit equivalence
relation $E_{\mathrm{orb}}$ ({prf:ref}`thm-universal-orbit-er`)
(Proposition 2.1 of {cite}`RosendalZielinski2018`). The case of the empty language is
homeomorphism of compact metrizable spaces
({prf:ref}`thm-zielinski-compact-homeomorphism`). In that case the reduction to an
orbit equivalence relation of a Polish group action is a theorem of Kechris and
Solecki, reproved by Farah, Toms and Törnquist
(Theorem 1.4 of {cite}`FarahTomsTornquist2014`); the reduction of $E_{\mathrm{orb}}$
to homeomorphism is Zielinski's, building on Sabok's work on Choquet simplices
(Theorem 1 and Section 1 of {cite}`Zielinski2016`; Section 1 and proof of Proposition 2.1 of {cite}`RosendalZielinski2018`). This
settles an open problem, posed for instance by Gao and Kechris
(Section 1 of {cite}`Zielinski2016`).
:::

:::{prf:corollary}
:label: cor-commutative-cstar-complete

The map $K\mapsto C(K)$ is a Borel reduction of homeomorphism of compact metrizable
spaces to isomorphism of separable unital commutative C*-algebras, and the map taking
$K$ to its simplex of Borel probability measures is a Borel reduction of the same
relation to affine homeomorphism of metrizable Choquet simplices (Section 1 of {cite}`RosendalZielinski2018`).
Both relations are Borel reducible to orbit equivalence relations of Polish group
actions ({prf:ref}`thm-separable-cstar-orbit` and {prf:ref}`thm-nuclear-turbulent`),
so both are Borel bireducible with $E_{\mathrm{orb}}$
({prf:ref}`thm-zielinski-compact-homeomorphism`). Compare Sabok's theorem for
simple separable C*-algebras ({prf:ref}`thm-sabok`) and Gelfand duality
({prf:ref}`thm-commutative-gelfand-naimark`).
:::

:::{prf:theorem}
:label: thm-compact-metric-structures

Let $L$ be a countable relational language.

1. Isometric isomorphism of compact metric $L$-structures is smooth
   (Theorem 1.3 of {cite}`RosendalZielinski2018`), by a modification of Gromov's proof
   for compact metric spaces ({prf:ref}`thm-gromov-compact`).
1. Bi-Lipschitz isomorphism of compact metric $L$-structures is Borel
   bireducible with the complete $K_\sigma$ equivalence relation
   (Theorem 1.4 of {cite}`RosendalZielinski2018`) ({prf:ref}`thm-rosendal`); for
   compact metric spaces, the case of the empty language, this is due to Rosendal
   (Section 1 of {cite}`RosendalZielinski2018`).
:::

:::{prf:remark} Locally compact and Roelcke precompact groups
:label: rem-compact-structures-groups

Rosendal and Zielinski apply compact metrizable structures to Polish groups with
canonical compactifications. Topological isomorphism of locally compact Polish
groups, and of Roelcke precompact Polish groups, is Borel reducible to
$E_{\mathrm{orb}}$ (Theorem 1.5 of {cite}`RosendalZielinski2018`); for the
non-Archimedean groups in these classes it is classifiable by countable
structures, as Kechris, Nies and Tent also proved
(Proposition 1.6 of {cite}`RosendalZielinski2018`).
:::
