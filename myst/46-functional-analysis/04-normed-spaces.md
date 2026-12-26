---
description: "A Banach space is a complete normed space. Learn about completeness, examples, bounded and compact operators, equivalent norms, quotients, and direct sums."
---

(sec-normed-spaces)=
# Normed spaces, Banach spaces, and operators

A normed space is a vector space with a norm, which measures lengths and
defines the distance between two vectors. A Banach space is a normed space
in which every Cauchy sequence converges to a vector in the space ({prf:ref}`def-normed-space`).
For example, the space $c_0$ of scalar sequences tending to zero, with
the supremum norm, is a Banach space, but its proper dense subspace of
finitely supported sequences is not complete ({prf:ref}`ex-continuous-function-spaces`).

The continuous linear maps between normed spaces are the bounded ones; with
the operator norm they form a normed space, complete when the target is
complete. Closed subspaces, quotients by closed subspaces, and finite direct
sums of Banach spaces are Banach spaces. Two norms are equivalent when
the identity map is an isomorphism between them.

This page contains:

- {prf:ref}`def-normed-space`: normed and Banach spaces;
- {prf:ref}`prop-bounded-operators`, {prf:ref}`def-operator-norm`, {prf:ref}`prop-operator-space-complete`: bounded linear maps, operator norms, and dual spaces;
- {prf:ref}`def-compact-operator`, {prf:ref}`prop-compact-operators`: compact operators;
- {prf:ref}`def-equivalent-norms`: equivalent norms, isomorphisms, and isometries;
- {prf:ref}`prop-quotient-space`, {prf:ref}`prop-direct-sums-banach`: quotients and direct sums.

:::{prf:definition} Normed and Banach spaces
:label: def-normed-space

A *norm* on a vector space $V$ over $\mathbb{F}\in\{\mathbb{R},\mathbb{C}\}$
is a function $\|\cdot\|\colon V\to[0,\infty)$ such that $\|x\|=0$ only for
$x=0$, $\|\lambda x\|=|\lambda|\,\|x\|$, and $\|x+y\|\leq\|x\|+\|y\|$ for all
$x,y\in V$ and $\lambda\in\mathbb{F}$. A *normed space* is a vector space
with a norm, a metric space for $d(x,y)=\|x-y\|$, and a *Banach space* is
a normed space that is complete for this metric. A closed subspace of a Banach space is a
Banach space. The closed and the open unit
balls of $X$ are $B_X=\{x:\|x\|\leq1\}$ and $\{x:\|x\|<1\}$.
:::

:::{prf:proposition}
:label: prop-bounded-operators

For a linear map $T\colon X\to Y$ between normed spaces the following are
equivalent: $\|T\|=\sup_{\|x\|\leq1}\|Tx\|$ is finite ($T$ is
*bounded*); $T$ is Lipschitz; $T$ is continuous; $T$ is continuous at
$0$.
:::

:::{prf:proof}
If $T$ is bounded, then $\|Tx_1-Tx_2\|\leq\|T\|\,\|x_1-x_2\|$. If $T$ is not
bounded, there are $x_n$ with $\|x_n\|\leq1$ and $\|Tx_n\|>n^2$; then
$x_n/n\to0$ while $\|T(x_n/n)\|\to\infty$, so $T$ is not continuous at $0$.
:::

:::{prf:definition} Operators and dual spaces
:label: def-operator-norm

For normed spaces $X$ and $Y$, $B(X,Y)$ is the space of bounded linear maps,
or *operators*, from $X$ to $Y$, with the norm
$\|T\|=\sup_{\|x\|\leq1}\|Tx\|$, and $B(X)=B(X,X)$. The *dual space* of
$X$ is $X^*=B(X,\mathbb{F})$; its elements are the continuous linear
functionals on $X$. We write $f(x)$ or
$\langle f,x\rangle$ for the value of $f\in X^*$ at $x\in X$.
:::

:::{prf:proposition}
:label: prop-operator-space-complete

If $X$ is a normed space and $Y$ a Banach space, then $B(X,Y)$ is a Banach
space. In particular the dual space $X^*$ of every normed space is a Banach
space.
:::

:::{prf:proof}
If $(T_n)$ is Cauchy in $B(X,Y)$, then $(T_nx)$ is Cauchy in $Y$ for every
$x$, and $Tx=\lim_nT_nx$ defines a linear map. Given $\varepsilon>0$ choose
$N$ with $\|T_m-T_n\|<\varepsilon$ for $m>n\geq N$; letting $m\to\infty$ gives
$\|Tx-T_nx\|\leq\varepsilon$ for $\|x\|\leq1$ and $n\geq N$, so $T$ is bounded
and $\|T-T_n\|\to0$.
:::

:::{prf:definition} Compact operators
:label: def-compact-operator

An operator $T\colon X\to Y$ between Banach spaces is *compact* if the closure of
$T(B_X)$ is compact, and has *finite rank* if $T(X)$ is finite-dimensional.
:::

:::{prf:proposition}
:label: prop-compact-operators

For Banach spaces $X$ and $Y$, the compact operators from $X$ to $Y$ form a norm-closed subspace
of $B(X,Y)$ that contains the operators of finite rank.
:::

:::{prf:definition} Equivalent norms, isomorphisms, and isometries
:label: def-equivalent-norms

Two norms $\|\cdot\|_1$ and $\|\cdot\|_2$ on a vector space are
*equivalent* if $C_1\|x\|_2\leq\|x\|_1\leq C_2\|x\|_2$ for some constants
$0<C_1\leq C_2$; equivalently, the identity map is continuous in both
directions. Equivalent norms define the same topology and the same Cauchy
sequences. An
*isomorphism* of normed spaces is a linear bijection $T$ such that $T$
and $T^{-1}$ are bounded, and $X$ and $Y$ are *isomorphic*, $X\cong Y$,
if there is one; a linear map $T$ is an *isometry* if $\|Tx\|=\|x\|$ for
all $x$.
An *embedding* is an isomorphism onto a closed subspace, and $X$
*contains* $Y$ if $X$ has a closed subspace isomorphic to $Y$.
:::

:::{prf:proposition} Quotient spaces
:label: prop-quotient-space

Let $M$ be a closed subspace of a Banach space $X$. Then
$\|x+M\|=\inf\{\|x-m\|:m\in M\}$ is a norm on $X/M$, and $X/M$ is a Banach
space. The *quotient map* $Q\colon X\to X/M$, $Qx=x+M$, is a bounded
surjection with kernel $M$, and $\|Q\|=1$ if $M\neq X$.
:::

:::{prf:proposition} Direct sums
:label: prop-direct-sums-banach

For Banach spaces $X$ and $Y$ and $1\leq p\leq\infty$, the direct sum
$X\oplus_pY$, with $\|(x,y)\|_p=(\|x\|^p+\|y\|^p)^{1/p}$ for $p<\infty$ and
$\|(x,y)\|_\infty=\max\{\|x\|,\|y\|\}$, is a Banach space, and
$\|(x,y)\|_\infty\leq\|(x,y)\|_p\leq\|(x,y)\|_1\leq2\|(x,y)\|_\infty$; so all
these norms are equivalent.
:::

Sums of arbitrary families of normed spaces are treated on [the page on sums](#sec-sums-normed-spaces).

% history

Function spaces were studied with a distance before there was a general definition. Fréchet
developed the notion of a metric space in 1906 and studied the continuous functions on an
interval with the distance given by the maximum; the completeness of such a metric already had
an important role there {cite:p}`Frechet1906`. Schmidt wrote $\|x\|$ for the norm of a sequence
in $\ell^2$ by 1908 {cite:p}`Schmidt1908`. In a paper printed in 1916, Riesz worked with the
space of continuous functions on an interval and used only the properties that now define a
complete normed space, with the remark that the method is more generally applicable
{cite:p}`Riesz1916`. Helly used norms on spaces of sequences in 1921 {cite:p}`Helly1921`. The
general theory began in 1922 with a paper of Hahn and, independently, with the thesis of Banach;
both treat complete normed spaces ({cite}`Hahn1922`; {cite}`Banach1922`). See the preface of
{cite}`Megginson1998` for this account.

Banach took the real numbers as scalars, in the thesis and in the book of 1932
{cite:p}`Banach1932`. Wiener, who had found a similar system of axioms, pointed out the interest
of complex scalars in 1923 {cite:p}`Wiener1923Banach`. The name of Banach spaces follows a
proposal of Fréchet of 1928 {cite:p}`Frechet1928`; Banach called them spaces of type (B). In
Banach's book, equivalent spaces are those that are related by an isometric linear bijection,
and isomorphic spaces are those of {prf:ref}`def-equivalent-norms`.

Compact operators go back to Hilbert, who used completely continuous forms in infinitely many
variables in 1906 {cite:p}`Hilbert1906`. The definition by means of bounded sequences and their
images is due to Riesz, who built on it the theory of equations of the second kind
{cite:p}`Riesz1916`.

The text follows the book of Davidson {cite:p}`Davidson2025`; see also the books of Brezis
{cite:p}`Brezis2011` and of Albiac and Kalton {cite:p}`AlbiacKalton2006`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files `Defs.lean` (by Patrick
Massot, Johannes Hölzl, and Yaël Dillies) and `Quotient.lean` (by Patrick Massot and
Riccardo Brasca) of the directory `Mathlib/Analysis/Normed/Group`;
`Mathlib/Analysis/Normed/Module/Basic.lean` (by Patrick Massot and Johannes Hölzl);
`Basic.lean` and `NNNorm.lean` (by Jan-David Salchow, Sébastien Gouëzel, and Jean Lo),
`BoundedLinearMaps.lean` (by Patrick Massot and Johannes Hölzl), and `LinearIsometry.lean`
(by Yury Kudryashov, Frédéric Dupuis, and Heather Macbeth) of the directory
`Mathlib/Analysis/Normed/Operator`; `Mathlib/Topology/Algebra/Group/Neighborhood.lean` (by
Johannes Hölzl, Mario Carneiro, and Patrick Massot);
`Mathlib/Topology/Algebra/Module/Spaces/ContinuousLinearMap.lean` (by Anatole Dedecker and
Yury Kudryashov); `Mathlib/Analysis/Normed/Operator/Compact/Basic.lean` (by Anatole
Dedecker); `Mathlib/Topology/Algebra/Module/Equiv/Basic.lean` (by Jan-David Salchow,
Sébastien Gouëzel, Jean Lo, Yury Kudryashov, and Frédéric Dupuis);
`Mathlib/Topology/Algebra/Module/ContinuousLinearMap/Quotient.lean` (by Anatole Dedecker and
Sharvil Kesarwani); and `Mathlib/Analysis/Normed/Lp/ProdLp.lean` (by Moritz Doll, Sébastien
Gouëzel, and Jireh Loreaux). The other links point to Tau Ceti, to the files
`TauCeti/Analysis/Normed/Operator/Compact/Finite/Rank.lean` and
`TauCeti/Analysis/Normed/Module/Quotient.lean`.
