---
description: "Normed spaces and Banach spaces, with the definition of completeness, bounded linear operators, operator norms, closed subspaces, quotients and direct sums."
---

(sec-normed-spaces)=
# Normed spaces, Banach spaces and operators

A Banach space is a vector space with a complete norm. The continuous linear
maps between normed spaces are the bounded ones; with the operator norm they
form a normed space, complete when the target is complete. Closed subspaces,
quotients by closed subspaces and finite direct sums of Banach spaces are
Banach spaces, and two norms are equivalent when the identity map is an
isomorphism between them.

:::{prf:definition} Normed and Banach spaces
:label: def-normed-space

A *norm* on a vector space $V$ over $\mathbb{F}\in\{\mathbb{R},\mathbb{C}\}$
is a function $\|\cdot\|\colon V\to[0,\infty)$ such that $\|x\|=0$ only for
$x=0$, $\|\lambda x\|=|\lambda|\,\|x\|$ and $\|x+y\|\leq\|x\|+\|y\|$ for all
$x,y\in V$ and $\lambda\in\mathbb{F}$. A *normed space* is a vector space
with a norm, a metric space for $d(x,y)=\|x-y\|$, and a *Banach space* is
a normed space that is complete for this metric
(Definition 2.1.1 of {cite}`Davidson2025`). A closed subspace of a Banach space is a
Banach space (Section 2.2 of {cite}`Davidson2025`). The closed and the open unit
balls of $X$ are $B_X=\{x:\|x\|\leq1\}$ and $\{x:\|x\|<1\}$.
:::

:::{prf:proposition}
:label: prop-bounded-operators

For a linear map $T\colon X\to Y$ between normed spaces the following are
equivalent: $\|T\|=\sup_{\|x\|\leq1}\|Tx\|$ is finite ($T$ is
*bounded*); $T$ is Lipschitz; $T$ is continuous; $T$ is continuous at
$0$ (Proposition 2.2.1 of {cite}`Davidson2025`).
:::

:::{prf:proof}
If $T$ is bounded, then $\|Tx_1-Tx_2\|\leq\|T\|\,\|x_1-x_2\|$. If $T$ is not
bounded, there are $x_n$ with $\|x_n\|\leq1$ and $\|Tx_n\|>n^2$; then
$x_n/n\to0$ while $\|T(x_n/n)\|\to\infty$, so $T$ is not continuous at $0$
(proof of Proposition 2.2.1 of {cite}`Davidson2025`).
:::

:::{prf:definition} Operators and dual spaces
:label: def-operator-norm

For normed spaces $X$ and $Y$, $B(X,Y)$ is the space of bounded linear maps,
or *operators*, from $X$ to $Y$, with the norm
$\|T\|=\sup_{\|x\|\leq1}\|Tx\|$, and $B(X)=B(X,X)$. The *dual space* of
$X$ is $X^*=B(X,\mathbb{F})$; its elements are the continuous linear
functionals on $X$ (Definition 2.2.2 of {cite}`Davidson2025`). We write $f(x)$ or
$\langle f,x\rangle$ for the value of $f\in X^*$ at $x\in X$
(Section 1.1 of {cite}`Brezis2011`).
:::

:::{prf:proposition}
:label: prop-operator-space-complete

If $X$ is a normed space and $Y$ a Banach space, then $B(X,Y)$ is a Banach
space. In particular the dual space $X^*$ of every normed space is a Banach
space (Proposition 2.2.3 of {cite}`Davidson2025`; Section 1.1 of {cite}`Brezis2011`).
:::

:::{prf:proof}
If $(T_n)$ is Cauchy in $B(X,Y)$, then $(T_nx)$ is Cauchy in $Y$ for every
$x$, and $Tx=\lim_nT_nx$ defines a linear map. Given $\varepsilon>0$ choose
$N$ with $\|T_m-T_n\|<\varepsilon$ for $m>n\geq N$; letting $m\to\infty$ gives
$\|Tx-T_nx\|\leq\varepsilon$ for $\|x\|\leq1$ and $n\geq N$, so $T$ is bounded
and $\|T-T_n\|\to0$ (proof of Proposition 2.2.3 of {cite}`Davidson2025`).
:::

:::{prf:definition} Compact operators
:label: def-compact-operator

An operator $T\colon X\to Y$ between Banach spaces is *compact* if the closure of
$T(B_X)$ is compact, and has *finite rank* if $T(X)$ is finite-dimensional
(Definition 5.1.1 and Example 5.1.3 of {cite}`Davidson2025`).
:::

:::{prf:proposition}
:label: prop-compact-operators

For Banach spaces $X$ and $Y$, the compact operators from $X$ to $Y$ form a norm-closed subspace
of $B(X,Y)$ that contains the operators of finite rank
(Theorem 5.1.2 and Example 5.1.3 of {cite}`Davidson2025`).
:::

:::{prf:definition} Equivalent norms, isomorphisms and isometries
:label: def-equivalent-norms

Two norms $\|\cdot\|_1$ and $\|\cdot\|_2$ on a vector space are
*equivalent* if $C_1\|x\|_2\leq\|x\|_1\leq C_2\|x\|_2$ for some constants
$0<C_1\leq C_2$; equivalently, the identity map is continuous in both
directions. Equivalent norms define the same topology and the same Cauchy
sequences (Definition 2.2.14 and Remark 2.2.15 of {cite}`Davidson2025`). An
*isomorphism* of normed spaces is a linear bijection $T$ such that $T$
and $T^{-1}$ are bounded, and $X$ and $Y$ are *isomorphic*, $X\cong Y$,
if there is one; a linear map $T$ is an *isometry* if $\|Tx\|=\|x\|$ for
all $x$ (Sections 1.3 and 3.5 of {cite}`Brezis2011`; Section 2.4 of {cite}`Davidson2025`; Section 1.3 of {cite}`AlbiacKalton2006`).
An *embedding* is an isomorphism onto a closed subspace, and $X$
*contains* $Y$ if $X$ has a closed subspace isomorphic to $Y$.
:::

:::{prf:proposition} Quotient spaces
:label: prop-quotient-space

Let $M$ be a closed subspace of a Banach space $X$. Then
$\|x+M\|=\inf\{\|x-m\|:m\in M\}$ is a norm on $X/M$, and $X/M$ is a Banach
space. The *quotient map* $Q\colon X\to X/M$, $Qx=x+M$, is a bounded
surjection with kernel $M$, and $\|Q\|=1$ if $M\neq X$
(Definition 2.2.8, Propositions 2.2.9 and 2.2.10 of {cite}`Davidson2025`).
:::

:::{prf:proposition} Direct sums
:label: prop-direct-sums-banach

For Banach spaces $X$ and $Y$ and $1\leq p\leq\infty$, the direct sum
$X\oplus_pY$, with $\|(x,y)\|_p=(\|x\|^p+\|y\|^p)^{1/p}$ for $p<\infty$ and
$\|(x,y)\|_\infty=\max\{\|x\|,\|y\|\}$, is a Banach space, and
$\|(x,y)\|_\infty\leq\|(x,y)\|_p\leq\|(x,y)\|_1\leq2\|(x,y)\|_\infty$; so all
these norms are equivalent
(Definition 2.2.12 and Proposition 2.2.13 of {cite}`Davidson2025`).
:::
