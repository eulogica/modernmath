(sec-sigma-compact-spaces)=
# $\sigma$-compact spaces

A space is $\sigma$-compact if it is the union of a sequence of compact sets
({prf:ref}`def-sigma-compact`). A weakly locally compact space is $\sigma$-compact if and only if it has
an exhaustion by compact sets, that is, a sequence of compact sets, each contained in the interior of the
next, whose union is the space ({prf:ref}`thm-locally-compact-sigma-compact`). Every compact set is then
contained in some set of the sequence ({prf:ref}`prop-compact-exhaustions`).

No separation axiom and no local compactness is part of the definition, as in
Chapter 5, Problem Y of {cite}`Kelley1975`. In Chapter I, §9, no. 9 of {cite}`Bourbaki1989` a $\sigma$-compact space is
moreover a locally compact Hausdorff space, and in Section 3.8 of {cite}`Engelking1989` a Hausdorff space. Locally
compact spaces are in [](#sec-locally-compact-spaces) and Lindelöf spaces in
[](#sec-lindelof-spaces).

:::{prf:definition} $\sigma$-compact set, $\sigma$-compact space
:label: def-sigma-compact

Let $X$ be a topological space. A set $A\subseteq X$ is *$\sigma$-compact* if there is a sequence
$(K_n)_{n\in\mathbb{N}}$ of compact subsets of $X$ with $A=\bigcup_{n\in\mathbb{N}}K_n$. The space $X$ is a
*$\sigma$-compact space* if the set $X$ is $\sigma$-compact (Chapter 5, Problem Y(b) of {cite}`Kelley1975`; Problem 17I of {cite}`Willard1970`).
:::

:::{prf:proposition} $\sigma$-compact sets
:label: prop-sigma-compact-sets

Let $X$ and $Y$ be topological spaces.

1. Every compact subset of $X$ is $\sigma$-compact, and the union of a countable family of $\sigma$-compact
   subsets of $X$ is $\sigma$-compact.
1. If $A\subseteq X$ is $\sigma$-compact, every closed subset of $X$ contained in $A$ is $\sigma$-compact. In
   particular closed subspaces of $\sigma$-compact spaces are $\sigma$-compact spaces.
1. If $A\subseteq X$ is $\sigma$-compact and $f\colon X\to Y$ is continuous, or only continuous on $A$, then
   $f(A)$ is $\sigma$-compact.
1. A set $A\subseteq X$ is $\sigma$-compact if and only if the subspace $A$ is a $\sigma$-compact space. If
   $f\colon X\to Y$ is inducing, a set $A\subseteq X$ is $\sigma$-compact if and only if $f(A)$ is $\sigma$-compact.
1. Every $\sigma$-compact set is Lindelöf; in particular every $\sigma$-compact space is a Lindelöf space
   (Chapter 5, Problem Y(b) of {cite}`Kelley1975`).

:::

:::{prf:proof}
(1) A compact set is the union of a constant sequence. If $I$ is countable and $A_i=\bigcup_{n}K_{i,n}$ with
$K_{i,n}$ compact, then $\bigcup_{i\in I}A_i$ is the union of the countable family of the sets $K_{i,n}$, which can
be written as a sequence; if $I=\emptyset$, take $K_n=\emptyset$ for every $n$.

(2) and (3) Let $A=\bigcup_nK_n$ with $K_n$ compact. If $F\subseteq A$ is closed, then $F=\bigcup_n(K_n\cap F)$, and
$f(A)=\bigcup_nf(K_n)$. The sets $K_n\cap F$ and $f(K_n)$ are compact by {prf:ref}`prop-compact-sets`.

(4) Let $f$ be inducing. If $f(A)=\bigcup_nL_n$ with $L_n$ compact, let $K_n=A\cap f^{-1}(L_n)$. Then $f(K_n)=L_n$,
so $K_n$ is compact ({prf:ref}`prop-compact-sets`), and $A=\bigcup_nK_n$. The converse is (3), and the first
assertion is the case of the inclusion of the subspace $A$.

(5) Compact sets are Lindelöf, and the union of a countable family of Lindelöf sets is Lindelöf
({prf:ref}`prop-lindelof-sets`).
:::

:::{prf:proposition} Products and sums of $\sigma$-compact spaces
:label: prop-sigma-compact-products

The product of a finite family of $\sigma$-compact spaces is a $\sigma$-compact space
(Problem 17I of {cite}`Willard1970`), and so is the sum of a countable family of $\sigma$-compact spaces.
:::

:::{prf:proof}
Let $X_i=\bigcup_{n}K_{i,n}$ with $K_{i,n}$ compact, for every $i\in I$. If $I$ is finite, $\prod_{i\in I}X_i$ is the
union of the sets $\prod_{i\in I}K_{i,n_i}$ with $(n_i)_{i\in I}\in\mathbb{N}^I$. These sets are compact by
{prf:ref}`thm-tychonoff`, and $\mathbb{N}^I$ is countable. If $I$ is countable, the sum of the $X_i$ is the union of
the countable family of the compact sets $\mathrm{in}_i(K_{i,n})$.
:::

:::{prf:definition} Exhaustion by compact sets
:label: def-compact-exhaustion

Let $X$ be a topological space. An *exhaustion of $X$ by compact sets* is a sequence $(K_n)_{n\in\mathbb{N}}$ of
compact subsets of $X$ such that $K_n$ is contained in the interior of $K_{n+1}$ for every $n$ and
$\bigcup_{n\in\mathbb{N}}K_n=X$.
:::

:::{prf:proposition} Properties of exhaustions
:label: prop-compact-exhaustions

Let $(K_n)_{n\in\mathbb{N}}$ be an exhaustion of a topological space $X$ by compact sets.

1. If $m<n$, then $K_m$ is contained in the interior of $K_n$.
1. For every $x\in X$ there is $n$ such that $K_n$ is a neighbourhood of $x$. In particular $X$ is weakly locally
   compact.
1. Every compact subset of $X$ is contained in $K_n$ for some $n$. For locally compact Hausdorff spaces see
   Chapter I, §9, no. 9, Corollary 1 to Proposition 15 of {cite}`Bourbaki1989`.

:::

:::{prf:proof}
(1) This follows by induction on $n$. (2) If $x\in K_m$, then $K_{m+1}$ is a neighbourhood of $x$. (3) The interiors of
the sets $K_n$ form an increasing sequence of open sets, and by (2) they cover $X$. So a compact set is contained in
one of them ({prf:ref}`prop-compact-intersections`).
:::

:::{prf:theorem} Exhaustions of locally compact spaces
:label: thm-locally-compact-sigma-compact

1. A weakly locally compact space has an exhaustion by compact sets if and only if it is $\sigma$-compact. For
   Hausdorff spaces this is contained in Chapter I, §9, no. 9, Proposition 15 of {cite}`Bourbaki1989`.
1. Every locally compact second countable space is $\sigma$-compact. For Hausdorff spaces this is proved in
   no. 5 of {cite}`Dieudonne1944`.

:::

:::{prf:proof}
(1) Let $X$ be weakly locally compact and $X=\bigcup_nC_n$ with $C_n$ compact. Put $K_0=\emptyset$. If the compact set
$K_n$ is defined, then $K_n\cup C_n$ is compact, and by {prf:ref}`prop-compact-neighbourhoods` there is a compact
set $K_{n+1}$ whose interior contains $K_n\cup C_n$. The sequence $(K_n)$ is an exhaustion of $X$ by compact sets. The
converse is clear.

(2) Choose a compact neighbourhood of every point. By {prf:ref}`thm-second-countable-lindelof` countably many of
them cover the space.
:::

:::{prf:proposition} Locally compact Lindelöf spaces
:label: prop-locally-compact-lindelof

A weakly locally compact space is $\sigma$-compact if and only if it is a Lindelöf space. For Hausdorff spaces this is
contained in Exercise 3.8.C(b) of {cite}`Engelking1989`.
:::

:::{prf:proof}
A $\sigma$-compact space is a Lindelöf space by {prf:ref}`prop-sigma-compact-sets`. Conversely, let $X$ be a
weakly locally compact Lindelöf space. The interiors of the compact subsets of $X$ cover $X$, so countably many
compact sets cover $X$.
:::

% formalisation-note

The statements are formalised in Mathlib, in the files
`Topology/Compactness/SigmaCompact.lean`, by Johannes Hölzl, Mario Carneiro and Yury Kudryashov, and
`Topology/Compactness/Lindelof.lean`, by Josha Dekker.
