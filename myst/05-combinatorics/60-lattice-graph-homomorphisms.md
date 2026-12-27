(sec-lattice-graph-homomorphisms)=
# Continuous graph homomorphisms of lattice actions

Every orbit of a free lattice action has a two-colouring by parity.
Choosing a continuous colouring on all orbits at once is a different
problem. A closed walk in the target can supply enough flexibility for
a continuous homomorphism in every dimension
({prf:ref}`thm-lattice-odd-torsion`). Other targets distinguish
successive dimensions ({prf:ref}`thm-lattice-target-decrease`).

:::{prf:definition} Finite targets
:label: def-lattice-target

For $d\ge1$ let $T$ be a continuous action of the discrete group
$\mathbb Z^d$ on a zero-dimensional Polish space $X$, free in the sense
that $T_gx=x$ implies $g=0$. Join each $x$ to $T_{e_i}x$ by an undirected
edge for each coordinate vector $e_i$. A finite simple graph $H$, given
the discrete topology, is a *target* for the action if this graph
on $X$ admits a continuous homomorphism to $H$. Write $\mathcal H_d$
for the targets for the free binary shift $X_d$ of
{prf:ref}`def-oriented-free-shift`.
:::

:::{prf:definition} Reduction of walks
:label: def-lattice-reduced-walks

Allow insertion or deletion of a step followed by its reverse, or of any
closed walk of length four, at any position in a walk. A closed walk is
*null* if it can be transformed into the empty walk at its base by
these moves. It has *finite order* if the concatenation of some
positive number of copies is null.
:::

:::{prf:proposition} Parity and transport
:label: prop-lattice-walk-transport

If a power of an odd closed walk is null, its exponent is even.
The existence of an odd closed walk of finite order passes along graph
homomorphisms.
:::

:::{prf:proof}
Each move changes the length by an even number. A homomorphism preserves
the length and sends a backtrack to a backtrack and a closed four-step
walk to another such walk, even if it identifies opposite corners.
Applying it to every stage of a reduction of a power proves the second claim.
:::

:::{prf:theorem} Odd torsion gives a continuous homomorphism
:label: thm-lattice-odd-torsion

If a finite simple graph contains an odd closed walk of finite order,
it is a target for every action in {prf:ref}`def-lattice-target`,
in every positive dimension. In particular it suffices that the square
of an odd closed walk be null.
:::

We use this theorem without proof. The construction replaces the two
parities by a pair of probability distributions whose supports are fully
adjacent across the pair. Continuous maps with finite range approximately
interchange the distributions on each step. For sufficiently small error
a most probable vertex for the first distribution at the next point still
belongs to the second support at the initial point. A fixed rule for ties
therefore gives a continuous homomorphism.

:::{prf:corollary} Four colours
:label: cor-lattice-four-colours

Every action in {prf:ref}`def-lattice-target` has a continuous proper
four-colouring.
:::

:::{prf:proof}
In the complete graph on $0,1,2,3$ one may replace a two-step path by any
other with the same ends. Insert the new path followed by the reverse of
the old one and cancel the two backtracks. The square of the triangle
$0120$ thus reduces as follows, with digits denoting successive vertices.
$$
 0120120\ \longrightarrow\ 0130120\ \longrightarrow\
 0132120\ \longrightarrow\ 01320\ \longrightarrow\ 0.
$$
The final move deletes a closed four-step walk.
Apply {prf:ref}`thm-lattice-odd-torsion`.
:::

:::{prf:definition} Marker graph
:label: def-lattice-marker-graph

For integers $d\ge1$ and $L\ge4$ let $B_r=[-r,r]^d\cap\mathbb Z^d$.
The vertices of $M_{d,L}$ are the subsets $D\subseteq B_{2L}$ whose
distinct points are more than $L$ apart in the maximum norm and with
$B_L\subseteq D+B_L$. Join $D,E$ if for some signed coordinate vector $g$,
$$
 z\in D\ \Longleftrightarrow\ z-g\in E
 \qquad(z,z-g\in B_{2L}).
$$
This is symmetric by reversing $g$. A loop would duplicate a point of
$D\cap B_L$ at distance one.
:::

:::{prf:proposition} Continuous marker patterns
:label: prop-lattice-clopen-patterns

The graph $M_{d,L}$ is a target for every action in
{prf:ref}`def-lattice-target` of dimension $d$.
:::

:::{prf:proof}
Cover $X$ by clopen sets disjoint from each of their translates by
$g\in B_L\setminus\{0\}$. Such neighbourhoods exist by freeness, continuity,
and finiteness of this list. Take a countable subcover by second countability.
Process the sets in sequence, retaining in each precisely the points outside
all $B_L$-translates of earlier retained sets. Each retained piece is clopen.
Their union $A$ is open. Its complement is the union of the nonzero
$B_L$-translates of $A$ by separation and the rule for discarding points,
so $A$ is clopen.

Send $x$ to $\{z\in B_{2L}:T_zx\in A\}$. This is continuous by the finite
number of clopen tests. Separation follows from the construction, and
each $T_ux$ for $u\in B_L$ is within $L$ steps in maximum norm of a marker,
which therefore lies in the larger window. Translating $x$ by a generator
gives exactly the overlap required for adjacency.
:::

:::{prf:theorem} Strict decrease of target classes
:label: thm-lattice-target-decrease

For $d\ge1$ we have $\mathcal H_{d+1}\subsetneq\mathcal H_d$.
For every $L\ge4$, $M_{d,L}$ belongs to the difference.
:::

:::{prf:proof}
Composition with the injection in {prf:ref}`lem-free-shift-embedding`
gives inclusion after forgetting the directions. The free shift is a
countable intersection of open subsets of a countable product of finite
discrete spaces, hence zero-dimensional and Polish.
{prf:ref}`prop-lattice-clopen-patterns` gives membership in $\mathcal H_d$.
We use without proof the obstruction in dimension $d+1$. It transfers a
putative homomorphism to finite graphs built from tiles, where the directions
forced by overlapping windows exclude it. This supplies strictness.
:::

% history
Ruijun Wang states the positive criterion and the marker obstruction in
(Theorem 1.4 and Propositions 7.1 and 7.7 of {cite}`WangAbelian2026`).
LogicArtificialis prepared this exposition from the unreviewed Lean
development (PositiveTheorems and Proposition77 of {cite}`WangGraphHomomorphism2026`).

% formalisation-note

Wang's [reduction rules](https://github.com/RayjunWang/GraphHomomorphism/blob/2d37d88a6c75d310c9488aaa9fd2e42c3c014e50/AbelianTargets/ReducedWalks.lean#L26-L39),
[two positive results](https://github.com/RayjunWang/GraphHomomorphism/blob/2d37d88a6c75d310c9488aaa9fd2e42c3c014e50/AbelianTargets/PositiveTheorems.lean#L55-L68),
[marker construction](https://github.com/RayjunWang/GraphHomomorphism/blob/2d37d88a6c75d310c9488aaa9fd2e42c3c014e50/AbelianTargets/MarkerExistence.lean#L193), and
[inclusion](https://github.com/RayjunWang/GraphHomomorphism/blob/2d37d88a6c75d310c9488aaa9fd2e42c3c014e50/AbelianTargets/DimensionEmbedding.lean#L106)
distinguish general actions from the free shift.

The [dependency report](https://github.com/RayjunWang/GraphHomomorphism/blob/2d37d88a6c75d310c9488aaa9fd2e42c3c014e50/docs/reference-axioms.md#L10-L22) records
no additional reference axioms for the two positive results. The
[obstruction and strict decrease](https://github.com/RayjunWang/GraphHomomorphism/blob/2d37d88a6c75d310c9488aaa9fd2e42c3c014e50/AbelianTargets/Proposition77.lean#L50-L84)
depend on three external assumptions, one
[universality theorem](https://github.com/RayjunWang/GraphHomomorphism/blob/2d37d88a6c75d310c9488aaa9fd2e42c3c014e50/AbelianTargets/References.lean#L23)
and two [finite source results](https://github.com/RayjunWang/GraphHomomorphism/blob/2d37d88a6c75d310c9488aaa9fd2e42c3c014e50/AbelianTargets/FiniteSourceReferences.lean#L33-L47).
For background see [Mathlib homomorphisms](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Maps.lean#L397)
and [mapping a walk extended by an edge in Tau Ceti](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Combinatorics/SimpleGraph/Walk/Maps.lean#L26-L29).
