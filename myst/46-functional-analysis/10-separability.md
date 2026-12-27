---
description: "Separable Banach spaces: how separability interacts with duality and weak topologies, and the universal spaces that contain every separable Banach space isometrically."
---

(sec-separability)=
# Separable Banach spaces

Separable Banach spaces are the Banach spaces that are Polish spaces in their
norm topology, and they are the setting of most of the structure theory below
and of the descriptive set theory of [](#sec-banach-descriptive).
Separability interacts with duality and weak topologies, and every separable
Banach space sits isometrically inside a few universal spaces.

:::{prf:theorem}
:label: thm-dual-separable

If the dual $X^*$ of a Banach space $X$ is separable, then $X$ is separable.
The converse fails: $\ell^1$ and $L^1$ are separable, while their duals
$\ell^\infty$ and $L^\infty$ are not. A Banach space is reflexive and separable
if and only if its dual is reflexive and separable. Every subset of
a separable metric space is separable.
:::

:::{prf:proof}
Let $(f_n)$ be dense in $X^*$ and choose unit vectors $x_n$ with
$|f_n(x_n)|\geq\|f_n\|/2$. If $f\in X^*$ vanishes on all $x_n$ and
$\|f-f_N\|<\varepsilon$, then $\|f_N\|/2\leq|(f_N-f)(x_N)|<\varepsilon$, so
$\|f\|<3\varepsilon$. By {prf:ref}`cor-density-criterion` the span of the
$x_n$ is dense, and its rational span is countable.
:::

:::{prf:theorem} Metrizability of balls
:label: thm-ball-metrizable

Let $X$ be a Banach space.

1. The closed unit ball of $X^*$ is metrizable for the weak\* topology if and
   only if $X$ is separable; in that case it is a compact metrizable space, and
   every bounded sequence in $X^*$ has a weak\* convergent subsequence.
1. The closed unit ball of $X$ is metrizable for the weak topology if and only
   if $X^*$ is separable.
1. If some sequence in $X^*$ separates the points of $X$, in particular if $X$
   is separable or $X=\ell^\infty$, then every weakly compact subset of $X$ is
   metrizable for the weak topology.
:::

:::{prf:proof}
*Proof of the metrizability in (1).*
If $(x_n)$ is dense in the unit ball of $X$, then
$d(f,g)=\sum_n2^{-n}|f(x_n)-g(x_n)|$ is a metric on $B_{X^*}$, and on this
bounded set it defines the weak\* topology.
:::

:::{prf:theorem} Universal separable spaces
:label: thm-banach-mazur-universal

Every separable Banach space $X$ is isometrically isomorphic to a closed
subspace of $C(2^{\mathbb{N}})$, of $C[0,1]$, and of $\ell^\infty$. The *Banach–Mazur theorem* is the embedding into $C[0,1]$.
:::

:::{prf:proof}
Let $E$ be the closed unit ball of $X^*$ with the weak\* topology, a non-empty
compact metrizable space by {prf:ref}`thm-ball-metrizable`, and let
$f\colon2^{\mathbb{N}}\to E$ be a continuous surjection. Then $x\mapsto
(\sigma\mapsto f(\sigma)(x))$ is a linear isometry of $X$ into $C(2^{\mathbb{N}})$
by {prf:ref}`cor-norming-functionals`. For $\ell^\infty$, if $(x_n)$ is dense in $X$ and
$f_n\in X^*$ satisfy $\|f_n\|\leq1$ and $f_n(x_n)=\|x_n\|$
({prf:ref}`cor-norming-functionals`), then
$x\mapsto(f_n(x))_n$ is an isometry.
:::

:::{prf:theorem}
:label: thm-quotient-ell1

For every separable Banach space $X$ there is a bounded operator from $\ell^1$
onto $X$, which can be chosen to map the open unit ball of $\ell^1$ onto the open
unit ball of $X$; hence $X$ is isometrically isomorphic to a quotient of
$\ell^1$.
Consequently $\ell^1$ has a closed subspace that is not complemented.
:::

:::{prf:proof}
If $(x_n)$ is dense in the closed unit ball of $X$, then
$Q\xi=\sum_n\xi(n)x_n$ defines an operator of norm at most one from $\ell^1$ to
$X$, and $Q(B_{\ell^1})$ is dense in $B_X$. Given $x\in B_X$ and
$0<\varepsilon<1$, choose inductively $\xi_k$ with $\|\xi_k\|_1\leq
\varepsilon^{k-1}$ and $\|x-Q(\xi_1+\dots+\xi_k)\|<\varepsilon^k$; then
$\xi=\sum_k\xi_k$ satisfies $\|\xi\|_1\leq(1-\varepsilon)^{-1}$ and $Q\xi=x$,
and rescaling shows that $Q$ maps the open unit ball onto the open unit ball. For the last statement take a
separable $X$ not isomorphic to $\ell^1$, for instance $\ell^2$: if $\ker Q$ had a
complement $M$, then $X\cong\ell^1/\ker Q\cong M$ would be an
infinite-dimensional complemented subspace of $\ell^1$, hence isomorphic to
$\ell^1$ ({prf:ref}`thm-pelczynski-prime`).
:::

:::{prf:remark}
:label: rem-separable-polish

A separable Banach space is a Polish space, and its additive group is a Polish
group ({prf:ref}`ex-polish-groups`). By
{prf:ref}`thm-banach-mazur-universal`, the closed subspaces of $C(2^\mathbb{N})$
represent all separable Banach spaces up to isometry; this is the starting point
of the standard Borel space of separable Banach spaces in
[](#sec-banach-descriptive).
:::

% history

Most of this page goes back to Banach's book of 1932. Chapter XI proves that a Banach space
is separable when its dual is, and that every separable Banach space is isometrically isomorphic
to a closed subspace of $C[0,1]$ (Chapter XI, Theorems 9 and 12 of {cite}`Banach1932`). The
proof of the second theorem uses a metric on the unit ball of the dual, as in
{prf:ref}`thm-ball-metrizable`. Banach mentions the earlier work of Urysohn on a separable
metric space that contains copies of all others. The theorem is now called after Banach and
Mazur; Dodos traces the embedding into the continuous functions on the Cantor set back to
Banach's book as well (Section 1.4, item 2 of {cite}`Dodos2010`). An isometric embedding of
separable metric spaces into $\ell^\infty$ is due to Fréchet, in a paper of 1910 that Banach
cites {cite:p}`Frechet1910`; the embedding of Banach spaces in
{prf:ref}`thm-banach-mazur-universal` is linear.

That every separable Banach space is a quotient of $\ell^1$ was proved by Banach and Mazur in a
paper of 1933 on the linear dimension of Banach spaces {cite:p}`BanachMazur1933`; see Section
2.3 of {cite}`AlbiacKalton2006` and Theorem 1.12.14 of {cite}`Megginson1998` for this credit.

The results on separable duals and on metrizable balls follow the books of Brezis
{cite:p}`Brezis2011` and Davidson {cite:p}`Davidson2025`. The universal spaces and the quotients
of $\ell^1$ are treated as in the books of Dodos and of Albiac and Kalton.

% formalisation-note

The formalisation links on this page point to Mathlib, to the file
`Mathlib/Analysis/Normed/Module/WeakDual.lean` (by Kalle Kytölä, Yury Kudryashov, and Michał
Świętek). The other links point to Tau Ceti, to the files
`TauCeti/Analysis/Normed/Module/Dual/Separable.lean`; `Basic.lean` and `Summation.lean` of
the directory `TauCeti/Analysis/Normed/Lp`;
`TauCeti/Analysis/Normed/Module/Dual/Reflexive/Basic.lean`; and
`TauCeti/Analysis/Normed/Module/WeakSpace/SeqCompact.lean`. Mathlib has the embedding of a
separable metric space in $\ell^\infty$ of Kuratowski, which is isometric and not linear. A
linear isometric embedding, as in {prf:ref}`thm-banach-mazur-universal`, was not found in
either library. That $\ell^\infty$ is not separable is linked to the file
`TauCeti/Topology/ContinuousMap/Bounded/Nonseparable.lean` of Tau Ceti.
