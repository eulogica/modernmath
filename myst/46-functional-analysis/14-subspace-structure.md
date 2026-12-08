(sec-subspace-structure)=
# Subspaces of general Banach spaces

Does every infinite-dimensional Banach space contain one of the classical
spaces $c_0$ or $\ell^p$, an unconditional basic sequence, or a subspace that
splits as a direct sum? Rosenthal's $\ell^1$ theorem gives a sequential test for
$\ell^1$, but the other questions have negative answers, through the spaces of
Tsirelson and of Gowers and Maurey. Gowers's dichotomy then explains what can be
said in general, and it answers Banach's question on homogeneous spaces. In this
section a *subspace* is an infinite-dimensional closed subspace.

:::{prf:theorem} Rosenthal's $\ell^1$ theorem
:label: thm-rosenthal-ell1

Every bounded sequence in a Banach space has a subsequence that is either
weakly Cauchy or equivalent to the unit vector basis of $\ell^1$, and the two
alternatives exclude each other (Main Theorem of {cite}`Rosenthal1974`). Hence a
Banach space contains no subspace isomorphic to $\ell^1$ if and only if every
bounded sequence in it has a weakly Cauchy subsequence (abstract of {cite}`Rosenthal1974`; Theorem 10.2.1 and Corollary 10.2.2 of {cite}`AlbiacKalton2006`). Rosenthal states
the theorem for real Banach spaces (Main Theorem of {cite}`Rosenthal1974`); Albiac and
Kalton prove it for real and complex scalars
(Section 10.2 of {cite}`AlbiacKalton2006`).
:::

Rosenthal deduces that a weakly sequentially complete space is either reflexive
or contains $\ell^1$, and that every subspace of a space with the Schur
property contains $\ell^1$ (consequences I and II of the Main
Theorem of {cite}`Rosenthal1974`). A space with separable dual contains no copy of
$\ell^1$; the converse fails for separable spaces, as James's tree space shows
(Remark 10.2.3 of {cite}`AlbiacKalton2006`). A separable space contains no copy of
$\ell^1$ if and only if every element of its bidual is the weak\* limit of a
sequence in the space, a theorem of Odell and Rosenthal as attributed in
(Theorem 10.2.4 of {cite}`AlbiacKalton2006`).

:::{prf:theorem} Tsirelson, Figiel–Johnson
:label: thm-tsirelson

There is a reflexive Banach space $T$ with an unconditional basis that contains
no subspace isomorphic to $c_0$ or to any $\ell^p$, $1\leq p<\infty$
(Theorem 10.3.2 of {cite}`AlbiacKalton2006`; introduction of {cite}`FigielJohnson1974`).
Tsirelson constructed the first such space, a reflexive space in which the unit
vectors form an unconditional basis and every infinite-dimensional subspace is
finitely universal: for some $C$, every finite-dimensional normed space is
isomorphic to a subspace of it by an operator $T$ with $\|T\|\|T^{-1}\|\leq C$.
Since a uniformly convex space is not finitely universal, no
infinite-dimensional subspace of Tsirelson's example is isomorphic to a
uniformly convex space (introduction, Definition 1, Lemmas 1 and 4 and
Theorem of {cite}`Tsirelson1974`). The space $T$ usually called Tsirelson's space is the
dual of this example, as constructed by Figiel and Johnson
(introduction of {cite}`FigielJohnson1974`; Section 10.3 of {cite}`AlbiacKalton2006`).
Figiel and Johnson also construct a uniformly convex space with unconditional
basis containing no $\ell^p$ (abstract of {cite}`FigielJohnson1974`).
:::

Tsirelson's example answers the question whether every Banach space contains
a copy of $c_0$ or of some $\ell^p$ (introduction of {cite}`Tsirelson1974`); Albiac and Kalton motivate it by the
observation that every space met earlier in their book contains one of these
spaces (Section 10.3 of {cite}`AlbiacKalton2006`), as every subspace of $\ell^p$
contains $\ell^p$ ({prf:ref}`prop-sequence-space-subspaces`). By James's $\ell^1$
distortion theorem, a space that contains $\ell^1$ contains almost isometric
copies of it (Theorem 10.3.1 of {cite}`AlbiacKalton2006`).

:::{prf:definition} Decomposable and homogeneous spaces
:label: def-hereditarily-indecomposable

A Banach space is *decomposable* if it is the direct sum of two
infinite-dimensional closed subspaces with bounded projections, and
*hereditarily indecomposable* if no subspace is decomposable. It is
*homogeneous* if it is isomorphic to all its subspaces
(Section 1 of {cite}`Gowers2002`).
:::

:::{prf:theorem} Gowers–Maurey
:label: thm-gowers-maurey

There are Banach spaces containing no unconditional basic sequence; Gowers and
Maurey found such spaces, and many of them are hereditarily indecomposable, as
attributed in (Section 1 of {cite}`Gowers2002`) and
(Section 3.5 of {cite}`AlbiacKalton2006`). A hereditarily indecomposable space is
not isomorphic to any proper subspace of itself, a result of Gowers and
Maurey quoted in (Theorem 1.3 of {cite}`Gowers2002`).
:::

:::{prf:theorem} Gowers
:label: thm-gowers-hyperplane

There is an infinite-dimensional Banach space with an unconditional basis that
is not isomorphic to any of its proper subspaces; in particular it is not
isomorphic to its hyperplanes, which answers Banach's hyperplane problem in the
negative (abstract and Theorem of {cite}`Gowers1994`). Gowers recalls that the
companion question, whether every infinite-dimensional space is isomorphic to its
square, had been answered in the negative by James's space
(see also {prf:ref}`ex-james-space`) (introduction of {cite}`Gowers1994`).
:::

:::{prf:theorem} Gowers's dichotomy
:label: thm-gowers-dichotomy

Every infinite-dimensional Banach space has a subspace that either has an
unconditional basis or is hereditarily indecomposable
(Theorem 1.4 of {cite}`Gowers2002`). Combined with the theorem of Komorowski and
Tomczak-Jaegermann that a homogeneous space either is isomorphic to $\ell^2$ or
has no unconditional basis (Theorem 1.1 and Corollary 1.2 of {cite}`Gowers2002`),
and with {prf:ref}`thm-gowers-maurey`, this shows that every homogeneous
Banach space is isomorphic to $\ell^2$, answering a question of Banach
(abstract and Section 1 of {cite}`Gowers2002`).
:::

:::{prf:proof}
*Deduction of the homogeneous space theorem.*
Let $X$ be homogeneous and not isomorphic to $\ell^2$. By the result of
Komorowski and Tomczak-Jaegermann, $X$ and hence each of its subspaces has no
unconditional basis, so by {prf:ref}`thm-gowers-dichotomy` some subspace is
hereditarily indecomposable; by homogeneity $X$ is hereditarily indecomposable,
and then it is not isomorphic to its proper subspaces
({prf:ref}`thm-gowers-maurey`), contradicting homogeneity
(Section 1 of {cite}`Gowers2002`).
:::
