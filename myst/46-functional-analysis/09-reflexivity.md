---
description: "Reflexive Banach spaces, with examples and counterexamples, weak compactness of the unit ball and of convex hulls, sequential compactness, and functionals that attain their norm."
---

(sec-reflexivity)=
# Reflexivity and weak compactness

A Banach space is reflexive when it is its own bidual through the canonical
embedding. Reflexivity is the same as weak compactness of the closed unit ball,
and the Eberlein–Šmulian theorem and James's theorem describe weak compactness
by sequences and by norm-attaining functionals.

:::{prf:definition} Reflexive space
:label: def-reflexive

A Banach space $X$ is *reflexive* if the canonical embedding
$J\colon X\to X^{**}$ is surjective. It is
essential to use $J$ here: there is a non-reflexive Banach space
that is isometrically isomorphic to its bidual; see also
{prf:ref}`ex-james-space`.
:::

:::{prf:example}
:label: ex-reflexive-spaces

Finite-dimensional spaces and Hilbert spaces are reflexive, and so are $L^p$
and $\ell^p$ for $1<p<\infty$. The spaces $\ell^1$, $\ell^\infty$, $c$, and
$c_0$ are not reflexive; neither are
$L^1$ and $L^\infty$, except for measure spaces consisting of finitely many
atoms, nor $C(K)$ for an
infinite compact metric space $K$.
:::

:::{prf:theorem} Kakutani's theorem
:label: thm-kakutani

A Banach space is reflexive if and only if its closed unit ball is weakly
compact. Consequently, in a reflexive space every bounded, closed, and convex
set is weakly compact.
:::

:::{prf:proof}
If $X$ is reflexive, $J$ maps $B_X$ homeomorphically, for the weak topology and
the weak\* topology of $X^{**}$, onto $B_{X^{**}}$, which is weak\* compact by
{prf:ref}`thm-banach-alaoglu`. Conversely, if $B_X$ is weakly compact, then
$J(B_X)$ is weak\* compact, hence weak\* closed, and weak\* dense in $B_{X^{**}}$
by {prf:ref}`thm-goldstine`. For the last statement use
{prf:ref}`thm-mazur`.
:::

:::{prf:proposition}
:label: prop-reflexive-permanence

Closed subspaces and quotients of a reflexive space are reflexive, a Banach
space is reflexive if and only if its dual is, and reflexivity is preserved
under passing to an equivalent norm, so it is invariant under isomorphism.
:::

:::{prf:theorem} Eberlein–Šmulian theorem
:label: thm-eberlein-smulian

For a subset $A$ of a Banach space $X$ the following are equivalent: the weak
closure of $A$ is weakly compact; every sequence in $A$ has a subsequence
converging weakly in $X$; every countably infinite subset of $A$ has a weak
cluster point in $X$. In particular, $X$ is reflexive
if and only if every bounded sequence in $X$ has a weakly convergent
subsequence.
:::

:::{prf:theorem} Krein–Šmulian weak compactness theorem
:label: thm-krein-smulian-weak

The closed convex hull of a weakly compact subset of a Banach space is weakly
compact.
:::

:::{prf:theorem} James's theorem
:label: thm-james

Let $X$ be a real Banach space. A weakly closed subset $S$ of $X$ is weakly
compact if and only if every continuous linear functional on $X$ attains its
supremum on $S$. In
particular, $X$ is reflexive if and only if every $f\in X^*$ attains its norm on
the closed unit ball.
:::

The second statement follows from the first applied to the unit ball, by
{prf:ref}`thm-kakutani`. For complex scalars one applies the theorem to the underlying real
space, whose continuous linear functionals are the real parts of the elements of $X^*$.

% history

Hahn introduced the spaces that are equal to their bidual in 1927, under the name of regular
spaces {cite:p}`Hahn1927`. The name reflexive is due to Lorch and dates from 1939
{cite:p}`Lorch1939`. Pettis proved in 1938 that a Banach space is reflexive if and only if its
dual is {cite:p}`Pettis1938Regular`. James showed in 1951 that a Banach space may be isometric
with its bidual without being reflexive {cite:p}`James1951`; see also Section 3.5, Remark 14 of
{cite}`Brezis2011`.

For separable spaces a characterisation of reflexivity by weakly convergent sequences is in
Banach's book of 1932 {cite:p}`Banach1932`. Kakutani studied reflexivity by means of the weak
topology in 1939 {cite:p}`Kakutani1939Weak`, and stated in 1940 that reflexivity is the same as
weak compactness of the unit ball {cite:p}`Kakutani1940`. Brezis attaches Kakutani's name to
this theorem.

Šmulian proved in 1940 that weak compactness gives weakly convergent subsequences
{cite:p}`Smulian1940Linear`. Eberlein proved the converse in 1947: a weakly closed subset of a
Banach space is weakly compact if and only if each of its infinite subsets has a weak limit
point, and a Banach space is reflexive if and only if each infinite subset of its unit ball has
a weak limit point (Section 2, Theorem and Corollary of {cite}`Eberlein1947`). Eberlein notes
that the latter property implies weak sequential compactness, and refers to Šmulian for this
(Section 2 of {cite}`Eberlein1947`). Grothendieck extended the theorem to function spaces and
locally convex spaces in 1952 {cite:p}`Grothendieck1952`, and Davidson names it after all three
{cite:p}`Davidson2025`. The theorem on the closed convex hull was proved by Krein in 1937 for
separable spaces {cite:p}`Krein1937`, and by Krein and Šmulian in general in 1940
{cite:p}`KreinSmulian1940`; see Sections 2.8 and 2.9 of {cite}`Megginson1998` for these credits.

James proved in 1957 that a separable Banach space is reflexive when every continuous linear
functional attains its norm on the unit ball {cite:p}`James1957`, and in 1964 removed the
separability {cite:p}`James1964Reflexivity`. Klee had conjectured in 1962 that the same
criterion holds for weakly closed sets {cite:p}`Klee1962`. James proved this in another paper of
1964, the source of {prf:ref}`thm-james`, and describes the earlier steps there (introduction of
{cite}`James1964WeaklyCompact`). The other results follow the books of Brezis
{cite:p}`Brezis2011` and Davidson.

% formalisation-note

The formalisation links on this page point to Mathlib, to the file
`Mathlib/Analysis/Normed/Module/DoubleDual.lean` (by Heather Macbeth and Michał Świętek).
The other links point to Tau Ceti, to the files `Basic.lean`, `WeakCompact.lean`,
`Submodule.lean`, and `NormAttaining.lean` of the directory
`TauCeti/Analysis/Normed/Module/Dual/Reflexive`;
`TauCeti/Analysis/Convex/Uniform/Basic.lean`;
`TauCeti/MeasureTheory/Function/Lp/UniformConvex.lean`;
`TauCeti/Analysis/Normed/Lp/Reflexive.lean`;
`TauCeti/Topology/ContinuousMap/ZeroAtInfty/Reflexive.lean`; and
`TauCeti/Analysis/Normed/Module/WeakSpace/EberleinSmulian.lean`. Neither library has a name
for reflexive spaces; the declarations of Tau Ceti state that the map
`NormedSpace.inclusionInDoubleDual` is surjective. James's theorem is there for separable
spaces only, and {prf:ref}`thm-krein-smulian-weak` was not found in either library.
