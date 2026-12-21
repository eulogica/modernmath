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
if and only if its dual is reflexive and separable
(Theorem 3.26, Remark 19 and Corollary 3.27 of {cite}`Brezis2011`). Every subset of
a separable metric space is separable (Proposition 3.25 of {cite}`Brezis2011`).
:::

:::{prf:proof}
Let $(f_n)$ be dense in $X^*$ and choose unit vectors $x_n$ with
$|f_n(x_n)|\geq\|f_n\|/2$. If $f\in X^*$ vanishes on all $x_n$ and
$\|f-f_N\|<\varepsilon$, then $\|f_N\|/2\leq|(f_N-f)(x_N)|<\varepsilon$, so
$\|f\|<3\varepsilon$. By {prf:ref}`cor-density-criterion` the span of the
$x_n$ is dense, and its rational span is countable (proof of
Theorem 3.26 of {cite}`Brezis2011`).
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

(Theorems 3.28 and 3.29 and Corollary 3.30 of {cite}`Brezis2011`; Lemma 1.4.1 and Remark 1.4.2(a) of {cite}`AlbiacKalton2006`; Lemma 3.6.6 of {cite}`Davidson2025`).
:::

:::{prf:proof}
*Proof of the metrizability in (1).*
If $(x_n)$ is dense in the unit ball of $X$, then
$d(f,g)=\sum_n2^{-n}|f(x_n)-g(x_n)|$ is a metric on $B_{X^*}$, and on this
bounded set it defines the weak\* topology (proof of
Theorem 3.28 of {cite}`Brezis2011`; proof of Lemma 3.6.6 of {cite}`Davidson2025`).
:::

:::{prf:theorem} Universal separable spaces
:label: thm-banach-mazur-universal

Every separable Banach space $X$ is isometrically isomorphic to a closed
subspace of $C(2^{\mathbb{N}})$, of $C[0,1]$ and of $\ell^\infty$
(Theorem 1.8 of {cite}`Dodos2010`; Theorems 1.4.3
and 2.5.7 of {cite}`AlbiacKalton2006`). The embedding into $C[0,1]$ is the
*Banach–Mazur theorem* (Theorem 1.4.3 of {cite}`AlbiacKalton2006`); Dodos traces
the embedding into $C(2^{\mathbb{N}})$ back to Banach's monograph
(Section 1.4, item 2 of {cite}`Dodos2010`).
:::

:::{prf:proof}
Let $E$ be the closed unit ball of $X^*$ with the weak\* topology, a non-empty
compact metrizable space by {prf:ref}`thm-ball-metrizable`, and let
$f\colon2^{\mathbb{N}}\to E$ be a continuous surjection. Then $x\mapsto
(\sigma\mapsto f(\sigma)(x))$ is a linear isometry of $X$ into $C(2^{\mathbb{N}})$
by {prf:ref}`cor-norming-functionals` (proof of
Theorem 1.8 of {cite}`Dodos2010`). For $\ell^\infty$, if $(x_n)$ is dense in $X$ and
$f_n\in X^*$ satisfy $\|f_n\|\leq1$ and $f_n(x_n)=\|x_n\|$
({prf:ref}`cor-norming-functionals`), then
$x\mapsto(f_n(x))_n$ is an isometry (proof of
Theorem 2.5.7 of {cite}`AlbiacKalton2006`).
:::

:::{prf:theorem}
:label: thm-quotient-ell1

For every separable Banach space $X$ there is a bounded operator from $\ell^1$
onto $X$, which can be chosen to map the open unit ball of $\ell^1$ onto the open
unit ball of $X$; hence $X$ is isometrically isomorphic to a quotient of
$\ell^1$ (Theorem 2.3.1 and Corollary 2.3.2 of {cite}`AlbiacKalton2006`).
Consequently $\ell^1$ has a closed subspace that is not complemented
(Corollary 2.3.3 of {cite}`AlbiacKalton2006`).
:::

:::{prf:proof}
If $(x_n)$ is dense in the closed unit ball of $X$, then
$Q\xi=\sum_n\xi(n)x_n$ defines an operator of norm at most one from $\ell^1$ to
$X$, and $Q(B_{\ell^1})$ is dense in $B_X$. Given $x\in B_X$ and
$0<\varepsilon<1$, choose inductively $\xi_k$ with $\|\xi_k\|_1\leq
\varepsilon^{k-1}$ and $\|x-Q(\xi_1+\dots+\xi_k)\|<\varepsilon^k$; then
$\xi=\sum_k\xi_k$ satisfies $\|\xi\|_1\leq(1-\varepsilon)^{-1}$ and $Q\xi=x$,
and rescaling shows that $Q$ maps the open unit ball onto the open unit ball
(proof of Theorem 2.3.1 of {cite}`AlbiacKalton2006`). For the last statement take a
separable $X$ not isomorphic to $\ell^1$, for instance $\ell^2$: if $\ker Q$ had a
complement $M$, then $X\cong\ell^1/\ker Q\cong M$ would be an
infinite-dimensional complemented subspace of $\ell^1$, hence isomorphic to
$\ell^1$ ({prf:ref}`thm-pelczynski-prime`) (proof of
Corollary 2.3.3 of {cite}`AlbiacKalton2006`).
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
