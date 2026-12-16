---
description: "Reflexive Banach spaces, examples and counterexamples, weak compactness of the unit ball, and the Eberlein–Šmulian and James theorems."
---

(sec-reflexivity)=
# Reflexivity and weak compactness

A Banach space is reflexive when it is its own bidual through the canonical
embedding. Reflexivity is the same as weak compactness of the closed unit ball,
and the theorems of Eberlein–Šmulian and James describe weak compactness
by sequences and by norm-attaining functionals.

:::{prf:definition} Reflexive space
:label: def-reflexive

A Banach space $X$ is *reflexive* if the canonical embedding
$J\colon X\to X^{**}$ is surjective (Section 3.5,
Definition of {cite}`Brezis2011`; Definition 2.6.10 of {cite}`Davidson2025`). It is
essential to use $J$ here: R. C. James constructed a non-reflexive Banach space
that is isometrically isomorphic to its bidual, as attributed in
(Section 3.5, Remark 14 of {cite}`Brezis2011`); see also
{prf:ref}`ex-james-space`.
:::

:::{prf:example}
:label: ex-reflexive-spaces

Finite-dimensional spaces and Hilbert spaces are reflexive, and so are $L^p$
and $\ell^p$ for $1<p<\infty$ (Remark 2.6.11 of {cite}`Davidson2025`; Section 3.5, Remark 13, Theorem 4.10 and
Proposition 11.15 of {cite}`Brezis2011`). The spaces $\ell^1$, $\ell^\infty$, $c$ and
$c_0$ are not reflexive (Proposition 11.21 of {cite}`Brezis2011`); neither are
$L^1$ and $L^\infty$, except for measure spaces consisting of finitely many
atoms (Section 4.3, Remark 6 and part C of {cite}`Brezis2011`), nor $C(K)$ for an
infinite compact metric space $K$ (Section 3.5, Remark 13 of {cite}`Brezis2011`).
:::

:::{prf:theorem} Kakutani
:label: thm-kakutani

A Banach space is reflexive if and only if its closed unit ball is weakly
compact. Consequently, in a reflexive space every bounded, closed and convex
set is weakly compact (Theorem 3.17 and Corollary 3.22 of {cite}`Brezis2011`; Corollaries 3.4.2 and 3.4.3 of {cite}`Davidson2025`).
:::

:::{prf:proof}
If $X$ is reflexive, $J$ maps $B_X$ homeomorphically, for the weak topology and
the weak\* topology of $X^{**}$, onto $B_{X^{**}}$, which is weak\* compact by
{prf:ref}`thm-banach-alaoglu`. Conversely, if $B_X$ is weakly compact, then
$J(B_X)$ is weak\* compact, hence weak\* closed, and weak\* dense in $B_{X^{**}}$
by {prf:ref}`thm-goldstine` (proof of Theorem 3.17 of {cite}`Brezis2011`; proof of Corollary 3.4.3 of {cite}`Davidson2025`). For the last statement use
{prf:ref}`thm-mazur`.
:::

:::{prf:proposition}
:label: prop-reflexive-permanence

Closed subspaces and quotients of a reflexive space are reflexive, a Banach
space is reflexive if and only if its dual is, and reflexivity is preserved
under passing to an equivalent norm, so it is invariant under isomorphism
(Propositions 2.6.18 and 2.6.19 of {cite}`Davidson2025`; Proposition 3.20, Corollary 3.21, Proposition 11.11 and
Section 3.7, Remark 21 of {cite}`Brezis2011`).
:::

:::{prf:theorem} Eberlein–Šmulian
:label: thm-eberlein-smulian

For a subset $A$ of a Banach space $X$ the following are equivalent: the weak
closure of $A$ is weakly compact; every sequence in $A$ has a subsequence
converging weakly in $X$; every countably infinite subset of $A$ has a weak
cluster point in $X$ (Theorem 3.7.3 of {cite}`Davidson2025`), which Davidson names
after Eberlein, Šmulian and Grothendieck. In particular, $X$ is reflexive
if and only if every bounded sequence in $X$ has a weakly convergent
subsequence (Theorems 3.18 and 3.19 of {cite}`Brezis2011`).
:::

Eberlein proved that a weakly closed subset of a Banach space is weakly compact
if and only if every infinite subset has a weak limit point, and deduced that a
Banach space is reflexive if and only if every infinite subset of its unit ball
has a weak limit point (Section 2, Theorem and Corollary of {cite}`Eberlein1947`);
he notes that the latter property implies weak sequential compactness, citing
Šmulian (Section 2 of {cite}`Eberlein1947`).

:::{prf:theorem} Krein–Šmulian
:label: thm-krein-smulian-weak

The closed convex hull of a weakly compact subset of a Banach space is weakly
compact (Theorem 3.7.5 of {cite}`Davidson2025`).
:::

:::{prf:theorem} James
:label: thm-james

Let $X$ be a real Banach space. A weakly closed subset $S$ of $X$ is weakly
compact if and only if every continuous linear functional on $X$ attains its
supremum on $S$ (Theorems 4 and 5 of {cite}`James1964WeaklyCompact`). In
particular, $X$ is reflexive if and only if every $f\in X^*$ attains its norm on
the closed unit ball (Section 1.1, Remark 3 of {cite}`Brezis2011`).
:::

The second statement follows from the first applied to the unit ball, by
{prf:ref}`thm-kakutani`; James notes that it had been proved earlier for
separable and then for arbitrary Banach spaces, in papers cited in
(introduction of {cite}`James1964WeaklyCompact`) that are not used here. For
complex scalars one applies the theorem to the underlying real space, whose
dual is described in (Proposition 11.22 of {cite}`Brezis2011`).
