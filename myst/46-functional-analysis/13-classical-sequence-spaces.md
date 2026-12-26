---
description: "Classical sequence spaces c₀, ℓᵖ, and ℓ∞: definitions and examples, complemented subspaces, Pitt's theorem, and the Schur property of ℓ¹."
---

(sec-sequence-spaces-structure)=
# The classical sequence spaces

A classical sequence space is a normed space whose elements are scalar
sequences. In $c_0$ the terms tend to zero, in $\ell^p$ ($1\leq p<\infty$)
the sum of their absolute $p$th powers is finite, and in $\ell^\infty$ the
terms are bounded ({prf:ref}`ex-sequence-spaces`). These are examples of Banach
spaces ([](#sec-normed-spaces)).

For example, the sequence $(1,0,0,\dots)$ belongs to all these spaces, but
$(1,1,1,\dots)$ belongs to $\ell^\infty$, not to $c_0$ or any $\ell^p$
with $p<\infty$. The different conditions on the sequences lead to different
structures of the spaces.

The spaces $c_0$ and $\ell^p$, $1\leq p<\infty$, are basic infinite-dimensional
Banach spaces, and the techniques of [](#sec-schauder-bases) determine their
subspaces and complemented subspaces quite precisely.

This page contains:

- {prf:ref}`prop-sequence-space-subspaces`, {prf:ref}`thm-pitt`: subspaces and Pitt's theorem;
- {prf:ref}`def-prime-space`, {prf:ref}`thm-pelczynski-decomposition`, {prf:ref}`thm-pelczynski-prime`: prime spaces and the decomposition method;
- {prf:ref}`prop-ell1`, {prf:ref}`prop-ell-infinity-injective`: special properties of $\ell^1$ and $\ell^\infty$;
- {prf:ref}`thm-phillips-sobczyk`, {prf:ref}`thm-sobczyk`: complementation of $c_0$;
- {prf:ref}`rem-complemented-subspace-problem`: the complemented subspace problem.

:::{prf:proposition}
:label: prop-sequence-space-subspaces

Let $X$ be $c_0$ or $\ell^p$ with $1\leq p<\infty$. A normalized block basic
sequence of the unit vector basis is isometrically equivalent to the unit
vector basis and spans the range of a contractive projection. Consequently,
every infinite-dimensional closed subspace of $X$ contains a closed subspace
isomorphic to $X$ and complemented in $X$.
Every infinite-dimensional closed subspace of $c_0$ or $\ell^1$ is non-reflexive.
:::

:::{prf:theorem} Pitt's theorem
:label: thm-pitt

If $1\leq p<r<\infty$, every bounded operator from a closed subspace of $\ell^r$
to $\ell^p$, and every bounded operator from a closed subspace of $c_0$ to
$\ell^p$, is compact. Consequently no infinite-dimensional subspace
of one of the spaces $c_0$, $\ell^p$ ($1\leq p<\infty$) is isomorphic to a
subspace of another; in particular these spaces are mutually non-isomorphic.
:::

:::{prf:definition} Prime space
:label: def-prime-space

A Banach space is *prime* if each of its infinite-dimensional complemented
subspaces is isomorphic to it.
:::

:::{prf:theorem} Pełczyński decomposition method
:label: thm-pelczynski-decomposition

Let $X$ and $Y$ be Banach spaces, each isomorphic to a complemented subspace of
the other. If $X\cong X\oplus X$ and $Y\cong Y\oplus Y$, or if $X$ is isomorphic
to the $c_0$-sum or to the $\ell^p$-sum of countably many copies of itself for
some $1\leq p<\infty$, then $X\cong Y$.
The method also applies when $X$ is one of the spaces $c_0$, $\ell^p$
($1\leq p<\infty$), and $\ell^\infty$, each of which is isomorphic to the sum of
countably many copies of itself in its own norm: a complemented subspace $Y$ of
such an $X$ that has a complemented subspace isomorphic to $X$ is isomorphic to
$X$.
:::

:::{prf:proof}
*Proof in the first case.*
Write $X\cong Y\oplus E$ and $Y\cong X\oplus F$. Then
$X\cong Y\oplus Y\oplus E\cong Y\oplus X$ and
$Y\cong X\oplus X\oplus F\cong X\oplus Y$, so $X\cong Y$.
:::

:::{prf:theorem} Classical prime spaces
:label: thm-pelczynski-prime

The spaces $c_0$ and $\ell^p$, $1\leq p<\infty$, are prime: every
infinite-dimensional complemented subspace of one of them is isomorphic to the
whole space. The space
$\ell^\infty$ is also prime.
:::

:::{prf:proposition} $\ell^1$
:label: prop-ell1

A Banach space has the *Schur property* if weakly convergent sequences
converge in norm. The space $\ell^1$ has the Schur property, so its weakly
compact subsets are norm compact; a reflexive space with the Schur property is
finite-dimensional, and the spaces $\ell^p$, $1<p<\infty$, and $c_0$ fail the
Schur property. Spaces with the Schur property
are *weakly sequentially complete*: weakly Cauchy sequences converge
weakly; $c_0$ is not.
:::

:::{prf:proposition} $\ell^\infty$ is injective
:label: prop-ell-infinity-injective

Every bounded operator from a closed subspace $E$ of a Banach space $X$ to
$\ell^\infty$ extends to an operator on $X$ with the same norm. Hence a subspace
of a Banach space that is isomorphic to $\ell^\infty$ is complemented.
:::

:::{prf:proof}
An operator $T\colon E\to\ell^\infty$ has the form $Te=(e_n^*(e))_n$ with
$\sup_n\|e_n^*\|=\|T\|$; extend each $e_n^*$ by {prf:ref}`thm-hahn-banach`
with the same norm.
:::

:::{prf:theorem} Phillips–Sobczyk theorem
:label: thm-phillips-sobczyk

There is no bounded projection of $\ell^\infty$ onto $c_0$.
There is no
bounded projection of $\ell^\infty$ onto
the space $c$ of convergent sequences either;
since $c_0$ has codimension one in $c$, a projection of $\ell^\infty$ onto $c_0$
would give one onto $c$, so
that the first statement follows from the second.
:::

:::{prf:proof}
There is an uncountable family $(A_i)$ of infinite subsets of $\mathbb{N}$ with
pairwise finite intersections. If $T\colon\ell^\infty\to\ell^\infty$ is bounded
and vanishes on $c_0$, then for each $n$ and $k$ only finitely many $i$ admit
$\xi_i$ in the unit ball of $\ell^\infty(A_i)$ with $|(T\xi_i)(n)|\geq1/k$,
so $T$ vanishes on $\ell^\infty(A_i)$ for some $i$. For a projection $P$ onto
$c_0$, apply this to $T=I-P$: then $P$ is the identity on $\ell^\infty(A_i)$,
which is absurd.
:::

:::{prf:theorem} Sobczyk's theorem
:label: thm-sobczyk

Let $X$ be a separable Banach space and $E$ a closed subspace. Every bounded
operator $T\colon E\to c_0$ extends to an operator $\widetilde T\colon X\to c_0$
with $\|\widetilde T\|\leq2\|T\|$. Consequently every subspace of a separable
Banach space that is isomorphic to $c_0$ is complemented, by a projection of norm
at most $2$ if the subspace is isometric to $c_0$.
:::

:::{prf:remark}
:label: rem-complemented-subspace-problem

By the Lindenstrauss–Tzafriri theorem, a Banach space in which every
closed subspace is complemented is isomorphic to a Hilbert space; compare
{prf:ref}`ex-complemented-subspaces` and
{prf:ref}`rem-hilbert-characterisations`. In $\ell^1$ there are
uncomplemented subspaces ({prf:ref}`thm-quotient-ell1`), and in a separable
space every copy of $c_0$ is complemented ({prf:ref}`thm-sobczyk`), while
$c_0$ is not complemented in $\ell^\infty$ ({prf:ref}`thm-phillips-sobczyk`).
:::

% history

Two of the results are older than the theory of basic sequences. The Schur property of $\ell^1$
was found, in an equivalent form, by Schur in a paper of 1920 on the summation of series by
infinite matrices {cite:p}`Schur1920`; see Section 2.3 of {cite}`AlbiacKalton2006`.
{prf:ref}`thm-pitt` is due to Pitt, who proved it in 1936 in the language of bilinear forms in
infinitely many variables {cite:p}`Pitt1936`; the proof by weak convergence in $\ell^r$ is that
of Theorem 2.1.4 of {cite}`AlbiacKalton2006`.

A closed subspace without a complement was first given by Banach and Mazur, in the space
$C[0,1]$ {cite:p}`BanachMazur1933`, and in 1937 Murray found such subspaces in $\ell^p$ and
$L^p$ for $1<p\neq2$ {cite:p}`Murray1937`; Pełczyński tells this in the introduction of
{cite}`Pelczynski1960`. In 1940 Phillips proved that there is no bounded projection of the space
of bounded real sequences onto the space of convergent sequences (7.5, pp. 539–540 of
{cite}`Phillips1940`). A year later Sobczyk observed, in answer to a question of Taylor (p. 938
of {cite}`Sobczyk1941`), that {prf:ref}`thm-phillips-sobczyk` follows, and showed that the
position of $c_0$ in separable spaces is different ({prf:ref}`thm-sobczyk`). The proof of
{prf:ref}`thm-phillips-sobczyk` by an uncountable family of almost disjoint sets is due to
Whitley {cite:p}`Whitley1966`. Albiac and Kalton name the theorem after Phillips and Sobczyk
(Theorem 2.5.5 of {cite}`AlbiacKalton2006`); see also Theorem 2.7.4 of {cite}`Davidson2025`.

Pełczyński determined the complemented subspaces of these spaces in 1960. The paper proves
{prf:ref}`prop-sequence-space-subspaces` for $\ell^p$, $1\leq p<\infty$, with the remark that
the proofs for $c_0$ are analogous (Section 2, Lemmas 1 and 2 of {cite}`Pelczynski1960`),
introduces the decomposition method for the spaces $c_0$, $\ell^p$, and $\ell^\infty$
(Propositions 3 and 4 of {cite}`Pelczynski1960`), and deduces that $c_0$ and $\ell^p$ are prime
(Theorem 1 of {cite}`Pelczynski1960`). It leaves the case of $\ell^\infty$ open, which
Lindenstrauss settled in 1967 {cite:p}`Lindenstrauss1967`. Gowers and Maurey constructed a prime
space of another kind in 1997 {cite:p}`GowersMaurey1997`. In 1971 Lindenstrauss and Tzafriri
proved that the Banach spaces all of whose closed subspaces are complemented are those
isomorphic to Hilbert spaces (Theorem 1 of {cite}`LindenstraussTzafriri1971`).

The text follows Chapter 2 of the book of Albiac and Kalton {cite:p}`AlbiacKalton2006`.

% formalisation-note

The formalisation links on this page point to Tau Ceti, to the files
`TauCeti/Analysis/Normed/Lp/Schur.lean` and
`TauCeti/Topology/ContinuousMap/ZeroAtInfty/Reflexive.lean`. The results on complemented
subspaces and on the extension of operators, and {prf:ref}`thm-pitt`, were not found in
either library.
