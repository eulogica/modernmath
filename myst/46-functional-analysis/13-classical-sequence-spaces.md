---
description: "Classical Banach sequence spaces c₀ and ℓᵖ: their subspaces, complemented subspaces, Pitt's theorem, and the theorems of Phillips and Sobczyk."
---

(sec-sequence-spaces-structure)=
# The classical sequence spaces

A classical sequence space is a normed space whose elements are scalar
sequences. In $c_0$ the terms tend to zero, in $\ell^p$ ($1\leq p<\infty$)
their absolute
$p$th powers have a finite sum, and in $\ell^\infty$ the terms are bounded
({prf:ref}`ex-sequence-spaces`). These are examples of Banach spaces ([](#sec-normed-spaces)).

The spaces $c_0$ and $\ell^p$, $1\leq p<\infty$, are the simplest
infinite-dimensional Banach spaces, and the techniques of
[](#sec-schauder-bases) determine their subspaces and complemented
subspaces quite precisely. This section collects these results, together with
the special properties of $\ell^1$ and $\ell^\infty$ and the theorems of
Phillips and Sobczyk on complementation of $c_0$.

:::{prf:proposition}
:label: prop-sequence-space-subspaces

Let $X$ be $c_0$ or $\ell^p$ with $1\leq p<\infty$. A normalized block basic
sequence of the unit vector basis is isometrically equivalent to the unit
vector basis and spans the range of a contractive projection. Consequently,
every infinite-dimensional closed subspace of $X$ contains a closed subspace
isomorphic to $X$ and complemented in $X$
(Lemma 2.1.1 and Propositions 2.1.3 and 2.2.1 of {cite}`AlbiacKalton2006`).
Pełczyński proves these two statements for $\ell^p$, $1\leq p<\infty$, and
notes that the proofs for $c_0$ are analogous (Section 2, Lemmas 1
and 2 of {cite}`Pelczynski1960`).
Every infinite-dimensional closed subspace of $c_0$ or $\ell^1$ is non-reflexive
(Proposition 2.2.2 of {cite}`AlbiacKalton2006`).
:::

:::{prf:theorem} Pitt
:label: thm-pitt

If $1\leq p<r<\infty$, every bounded operator from a closed subspace of $\ell^r$
to $\ell^p$, and every bounded operator from a closed subspace of $c_0$ to
$\ell^p$, is compact (Theorem 2.1.4 and
Remark 2.1.5 of {cite}`AlbiacKalton2006`). Consequently no infinite-dimensional subspace
of one of the spaces $c_0$, $\ell^p$ ($1\leq p<\infty$) is isomorphic to a
subspace of another; in particular these spaces are mutually non-isomorphic
(Corollary 2.1.6 of {cite}`AlbiacKalton2006`).
:::

:::{prf:definition} Prime space
:label: def-prime-space

A Banach space is *prime* if each of its infinite-dimensional complemented
subspaces is isomorphic to it (Definition 2.2.5 of {cite}`AlbiacKalton2006`).
:::

:::{prf:theorem} Pełczyński decomposition method
:label: thm-pelczynski-decomposition

Let $X$ and $Y$ be Banach spaces, each isomorphic to a complemented subspace of
the other. If $X\cong X\oplus X$ and $Y\cong Y\oplus Y$, or if $X$ is isomorphic
to the $c_0$-sum or to the $\ell^p$-sum of countably many copies of itself for
some $1\leq p<\infty$, then $X\cong Y$ (Theorem 2.2.3 of {cite}`AlbiacKalton2006`).
Pełczyński introduced the method for $X$ one of the spaces $c_0$, $\ell^p$
($1\leq p<\infty$) and $\ell^\infty$, each of which is isomorphic to the sum of
countably many copies of itself in its own norm: a complemented subspace $Y$ of
such an $X$ that has a complemented subspace isomorphic to $X$ is isomorphic to
$X$ (Propositions 3 and 4 of {cite}`Pelczynski1960`).
:::

:::{prf:proof}
*Proof in the first case.*
Write $X\cong Y\oplus E$ and $Y\cong X\oplus F$. Then
$X\cong Y\oplus Y\oplus E\cong Y\oplus X$ and
$Y\cong X\oplus X\oplus F\cong X\oplus Y$, so $X\cong Y$
(proof of Theorem 2.2.3 of {cite}`AlbiacKalton2006`).
:::

:::{prf:theorem} Pełczyński
:label: thm-pelczynski-prime

The spaces $c_0$ and $\ell^p$, $1\leq p<\infty$, are prime: every
infinite-dimensional complemented subspace of one of them is isomorphic to the
whole space (Theorem 2.2.4 of {cite}`AlbiacKalton2006`), a theorem of
Pełczyński (Theorem 1 of {cite}`Pelczynski1960`). The space
$\ell^\infty$ is also prime (Theorem 5.6.5 of {cite}`AlbiacKalton2006`), a theorem
of Lindenstrauss as attributed in (Section 2.2 of {cite}`AlbiacKalton2006`).
:::

:::{prf:proposition} $\ell^1$
:label: prop-ell1

A Banach space has the *Schur property* if weakly convergent sequences
converge in norm. The space $\ell^1$ has the Schur property, so its weakly
compact subsets are norm compact; a reflexive space with the Schur property is
finite-dimensional, and the spaces $\ell^p$, $1<p<\infty$, and $c_0$ fail the
Schur property (Definition 2.3.4, Example 2.3.5, Theorems 2.3.6
and 2.3.7 and Corollary 2.3.8 of {cite}`AlbiacKalton2006`). Spaces with the Schur property
are *weakly sequentially complete*: weakly Cauchy sequences converge
weakly; $c_0$ is not (Definitions 2.3.9 and 2.3.10, Example 2.3.11 and
Proposition 2.3.12 of {cite}`AlbiacKalton2006`).
:::

:::{prf:proposition} $\ell^\infty$ is injective
:label: prop-ell-infinity-injective

Every bounded operator from a closed subspace $E$ of a Banach space $X$ to
$\ell^\infty$ extends to an operator on $X$ with the same norm. Hence a subspace
of a Banach space that is isomorphic to $\ell^\infty$ is complemented
(Definition 2.5.1 and Proposition 2.5.2 of {cite}`AlbiacKalton2006`).
:::

:::{prf:proof}
An operator $T\colon E\to\ell^\infty$ has the form $Te=(e_n^*(e))_n$ with
$\sup_n\|e_n^*\|=\|T\|$; extend each $e_n^*$ by {prf:ref}`thm-hahn-banach`
with the same norm (proof of Proposition 2.5.2 of {cite}`AlbiacKalton2006`).
:::

:::{prf:theorem} Phillips
:label: thm-phillips-sobczyk

There is no bounded projection of $\ell^\infty$ onto $c_0$
(Theorem 2.5.5 of {cite}`AlbiacKalton2006`; Theorem 2.7.4 of {cite}`Davidson2025`).
Albiac and Kalton name the theorem after Phillips and Sobczyk
(Theorem 2.5.5 of {cite}`AlbiacKalton2006`). Phillips proved that there is no
bounded projection of the space $m=\ell^\infty$ of bounded real sequences onto
the space $c$ of convergent sequences (7.5, pp. 539–540 of {cite}`Phillips1940`);
since $c_0$ has codimension one in $c$, a projection of $\ell^\infty$ onto $c_0$
would give one onto $c$. Sobczyk, in answer to a question of Taylor, observed
that the theorem follows from this result of Phillips (p. 938 of {cite}`Sobczyk1941`).
:::

:::{prf:proof}
There is an uncountable family $(A_i)$ of infinite subsets of $\mathbb{N}$ with
pairwise finite intersections. If $T\colon\ell^\infty\to\ell^\infty$ is bounded
and vanishes on $c_0$, then for each $n$ and $k$ only finitely many $i$ admit
$\xi_i$ in the unit ball of $\ell^\infty(A_i)$ with $|(T\xi_i)(n)|\geq1/k$,
so $T$ vanishes on $\ell^\infty(A_i)$ for some $i$. For a projection $P$ onto
$c_0$, apply this to $T=I-P$: then $P$ is the identity on $\ell^\infty(A_i)$,
which is absurd (Lemma 2.5.3, Theorem 2.5.4 and proof of
Theorem 2.5.5 of {cite}`AlbiacKalton2006`).
:::

:::{prf:theorem} Sobczyk
:label: thm-sobczyk

Let $X$ be a separable Banach space and $E$ a closed subspace. Every bounded
operator $T\colon E\to c_0$ extends to an operator $\widetilde T\colon X\to c_0$
with $\|\widetilde T\|\leq2\|T\|$. Consequently every subspace of a separable
Banach space that is isomorphic to $c_0$ is complemented, by a projection of norm
at most $2$ if the subspace is isometric to $c_0$
(Theorem 2.5.8 and Corollary 2.5.9 of {cite}`AlbiacKalton2006`).
:::

:::{prf:remark}
:label: rem-complemented-subspace-problem

By the theorem of Lindenstrauss and Tzafriri, a Banach space in which every
closed subspace is complemented is isomorphic to a Hilbert space
(Theorem 1 of {cite}`LindenstraussTzafriri1971`; Theorem 12.4.4 of {cite}`AlbiacKalton2006`); compare
{prf:ref}`ex-complemented-subspaces` and
{prf:ref}`rem-hilbert-characterisations`. In $\ell^1$ there are
uncomplemented subspaces ({prf:ref}`thm-quotient-ell1`), and in a separable
space every copy of $c_0$ is complemented ({prf:ref}`thm-sobczyk`), while
$c_0$ is not complemented in $\ell^\infty$ ({prf:ref}`thm-phillips-sobczyk`).
:::
