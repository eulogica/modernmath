(sec-paracompact-spaces)=
# Paracompact spaces

A family of subsets of a topological space is locally finite if every point has a neighbourhood that meets
only finitely many of its sets ({prf:ref}`def-locally-finite-family`). For such families, closures commute
with unions ({prf:ref}`prop-locally-finite-families`), and functions that are continuous on every set of
a locally finite closed cover are continuous ({prf:ref}`prop-locally-finite-pasting`). A space is
paracompact if every open cover has a locally finite open refinement
({prf:ref}`def-paracompact-space`). Compact spaces are paracompact
({prf:ref}`prop-paracompact-permanence`), and so are $\sigma$-compact weakly locally compact Hausdorff
spaces ({prf:ref}`thm-locally-compact-paracompact`); paracompact Hausdorff spaces are normal
({prf:ref}`thm-paracompact-normal`).

No separation axiom is part of the definition of a paracompact space here. Elsewhere paracompact
spaces are often required to be Hausdorff spaces, or regular spaces. Compact spaces are those of
[](#sec-compact-spaces). Partitions of unity are in [](#sec-partitions-of-unity).

:::{prf:definition} Locally finite family
:label: def-locally-finite-family

Let $X$ be a topological space. A family $(A_i)_{i\in I}$ of subsets of $X$ is *locally finite* if every
$x\in X$ has a neighbourhood $V$ such that $V\cap A_i\neq\emptyset$ for only finitely many $i\in I$.
:::

:::{prf:proposition} Locally finite families
:label: prop-locally-finite-families

Let $X$ and $Y$ be topological spaces and $(A_i)_{i\in I}$ a locally finite family of subsets of $X$.

1. Every point of $X$ belongs to $A_i$ for only finitely many $i\in I$. Every finite family of subsets of $X$ is
   locally finite.
1. If $B_i\subseteq A_i$ for every $i\in I$, the family $(B_i)_{i\in I}$ is locally finite. If
   $g\colon J\to I$ is an injective map, the family $(A_{g(j)})_{j\in J}$ is locally finite.
1. The family $(\overline{A_i})_{i\in I}$ is locally finite, and
   $\overline{\bigcup_{i\in I}A_i}=\bigcup_{i\in I}\overline{A_i}$. In
   particular, if every $A_i$ is closed, then $\bigcup_{i\in I}A_i$ is closed.
1. If $f\colon Y\to X$ is continuous, the family $(f^{-1}(A_i))_{i\in I}$ is locally finite. For every family
   $(C_i)_{i\in I}$ of subsets of $Y$, the family $(A_i\times C_i)_{i\in I}$ of subsets of $X\times Y$ is locally
   finite.

:::

:::{prf:proof}
(1) and (2) are clear from the definition.

(3) An open set that meets $\overline{A_i}$ meets $A_i$ ({prf:ref}`prop-closure`), and every
neighbourhood contains an open one, so the family of the closures is locally finite. The set
$\bigcup_i\overline{A_i}$ is contained in the closure of $\bigcup_iA_i$. Conversely, let $x$ belong to the closure
of $\bigcup_iA_i$, and let $V$ be a neighbourhood of $x$ that meets $A_i$ only for $i$ in a finite set
$J\subseteq I$. Every neighbourhood $W$ of $x$ meets $\bigcup_iA_i$ in a point of $V$ because $V\cap W$ is a
neighbourhood of $x$, so it meets $\bigcup_{i\in J}A_i$. Hence $x$ belongs to the closure of
$\bigcup_{i\in J}A_i$, which is $\bigcup_{i\in J}\overline{A_i}$ because $J$ is finite.

(4) If $V$ is a neighbourhood of $f(y)$ that meets only finitely many sets $A_i$, then $f^{-1}(V)$ is a
neighbourhood of $y$ that meets $f^{-1}(A_i)$ only for these $i$. The sets $A_i\times C_i$ are contained in the
inverse images of the $A_i$ under the projection of $X\times Y$ to $X$, which is continuous, so (2) applies.
:::

:::{prf:proposition} Pasting along locally finite closed covers
:label: prop-locally-finite-pasting

Let $X$ and $Y$ be topological spaces, $(A_i)_{i\in I}$ a locally finite family of closed subsets of $X$, and
$f\colon X\to Y$ a map that is continuous on $A_i$ for every $i\in I$. Then $f$ is continuous on
$\bigcup_{i\in I}A_i$. In particular $f$ is continuous if $\bigcup_{i\in I}A_i=X$.
:::

:::{prf:proof}
Let $F\subseteq Y$ be closed. By {prf:ref}`prop-relative-continuity` there is for every $i$ a closed set
$C_i\subseteq X$ with $f^{-1}(F)\cap A_i=C_i\cap A_i$. The sets $C_i\cap A_i$ form a locally finite family of closed
sets, so their union $C$ is closed ({prf:ref}`prop-locally-finite-families`). Since
$C=f^{-1}(F)\cap\bigcup_iA_i$, the map $f$ is continuous on $\bigcup_iA_i$
({prf:ref}`prop-relative-continuity`).
:::

:::{prf:proposition} Locally finite families and compact sets
:label: prop-locally-finite-compact

Let $X$ be a topological space and $(A_i)_{i\in I}$ a locally finite family of subsets of $X$.

1. If $K\subseteq X$ is compact, then $A_i\cap K\neq\emptyset$ for only finitely many $i\in I$. In particular, if
   $X$ is a compact space, only finitely many of the sets $A_i$ are nonempty.
1. If $X$ is a Lindelöf space, for example a $\sigma$-compact space, only countably many of the sets $A_i$ are
   nonempty.

:::

:::{prf:proof}
Every point of $X$ has an open neighbourhood that meets only finitely many of the sets $A_i$. In (1) finitely many
of these neighbourhoods cover $K$. In (2) countably many of them cover $X$; every $\sigma$-compact space is a Lindelöf
space by {prf:ref}`prop-sigma-compact-sets`.
:::

:::{prf:definition} Paracompact space
:label: def-paracompact-space

A topological space $X$ is *paracompact* if for every family $(U_i)_{i\in I}$ of open sets with
$\bigcup_{i\in I}U_i=X$ there is a locally finite family $(V_j)_{j\in J}$ of open sets with
$\bigcup_{j\in J}V_j=X$ such that every $V_j$ is contained in some $U_i$. The family $(V_j)$ is a *locally finite
open refinement* of $(U_i)$.
:::

:::{prf:proposition} Precise refinements
:label: prop-paracompact-refinements

Let $X$ be a paracompact space, $F\subseteq X$ a closed set, and $(U_i)_{i\in I}$ a family of open sets with
$F\subseteq\bigcup_{i\in I}U_i$. Then there is a locally finite family $(V_i)_{i\in I}$ of open sets, with the same
index set, such that $V_i\subseteq U_i$ for every $i\in I$ and $F\subseteq\bigcup_{i\in I}V_i$.
:::

:::{prf:proof}
The sets $U_i$ and $X\setminus F$ form an open cover of $X$. Let $(W_j)_{j\in J}$ be a locally finite open refinement
of it, and let $J'$ be the set of the $j\in J$ with $W_j\cap F\neq\emptyset$. For every $j\in J'$ choose $i(j)\in I$ with
$W_j\subseteq U_{i(j)}$. For $i\in I$ let $V_i$ be the union of the $W_j$ with $j\in J'$ and $i(j)=i$. The sets $V_i$ are
open, $V_i\subseteq U_i$, and every point of $F$ belongs to some $W_j$ with $j\in J'$, hence to $V_{i(j)}$. If a set
meets $W_j$ only for $j$ in a finite set $E\subseteq J$, it meets $V_i$ only for $i\in\{i(j):j\in E\cap J'\}$. So the
family $(V_i)_{i\in I}$ is locally finite.
:::

:::{prf:proposition} Permanence of paracompactness
:label: prop-paracompact-permanence

1. Every compact space is paracompact.
1. If $Y$ is a paracompact space and $e\colon X\to Y$ is a closed embedding, then $X$ is paracompact. In particular
   every closed subspace of a paracompact space is paracompact, and every space homeomorphic to a paracompact space is
   paracompact.
1. The product of a compact space and a paracompact space is paracompact.

:::

:::{prf:proof}
(1) A finite family is locally finite, so a finite subcover of an open cover is a locally finite open refinement of
it.

(2) Let $(U_i)_{i\in I}$ be an open cover of $X$. Since $e$ is inducing, there are open sets $W_i\subseteq Y$ with
$U_i=e^{-1}(W_i)$. The set $e(X)$ is closed and contained in $\bigcup_iW_i$. By
{prf:ref}`prop-paracompact-refinements` there is a locally finite family $(V_i)_{i\in I}$ of open sets of $Y$ with
$V_i\subseteq W_i$ and $e(X)\subseteq\bigcup_iV_i$. The sets $e^{-1}(V_i)$ form an open cover of $X$ with
$e^{-1}(V_i)\subseteq U_i$, which is locally finite by {prf:ref}`prop-locally-finite-families`.

(3) Let $X$ be compact and $Y$ paracompact, and let $\mathcal{U}$ be an open cover of $X\times Y$. Let $y\in Y$. For every
$x\in X$ there are open sets $A\ni x$ and $B\ni y$ such that $A\times B$ is contained in a set of $\mathcal{U}$
({prf:ref}`prop-product-topology`). As $X$ is compact, there are finitely many pairs
$(A_{y,1},B_{y,1}),\dots,(A_{y,n_y},B_{y,n_y})$ of this kind with $X=\bigcup_kA_{y,k}$. The set
$W_y=\bigcap_kB_{y,k}$ is an open neighbourhood of $y$. By {prf:ref}`prop-paracompact-refinements` there is a
locally finite open cover $(E_y)_{y\in Y}$ of $Y$ with $E_y\subseteq W_y$ for every $y$. The open sets
$A_{y,k}\times E_y$, with $y\in Y$ and $1\leq k\leq n_y$, are contained in sets of $\mathcal{U}$. They cover $X\times Y$:
if $(x,z)\in X\times Y$, then $z\in E_y$ for some $y$ and $x\in A_{y,k}$ for some $k$. If a neighbourhood $N$ of $z$ meets
only finitely many sets $E_y$, then $X\times N$ meets only finitely many sets $A_{y,k}\times E_y$. So the family of these
sets is a locally finite open refinement of $\mathcal{U}$.
:::

:::{prf:theorem} Paracompact Hausdorff spaces are normal
:label: thm-paracompact-normal

Every paracompact Hausdorff space is normal, and
therefore a $T_4$ space. More generally, every paracompact $R_1$ space is normal.
:::

:::{prf:proof}
Let $X$ be a paracompact $R_1$ space. We first show the following assertion.

(S) Let $B\subseteq X$ be closed and $A\subseteq X$ such that $A$ and $\{x\}$ are separated by neighbourhoods for every
$x\in B$. Then $A$ and $B$ are separated by neighbourhoods.

For every $x\in B$ let $U_x\supseteq A$ and $V_x\ni x$ be disjoint open sets. By
{prf:ref}`prop-paracompact-refinements` there is a locally finite family $(W_x)_{x\in B}$ of open sets with
$W_x\subseteq V_x$ and $B\subseteq W=\bigcup_{x\in B}W_x$. By {prf:ref}`prop-locally-finite-families`,
$\overline{W}=\bigcup_{x\in B}\overline{W_x}$. Since $U_x$ is open and does not meet $W_x$, it does not meet
$\overline{W_x}$, so $A\cap\overline{W_x}=\emptyset$. Hence $A\subseteq X\setminus\overline{W}$, and $X\setminus\overline{W}$
and $W$ are disjoint open sets that contain $A$ and $B$.

Now let $F\subseteq X$ be closed and $x\in X\setminus F$. A point $y\in F$ is not inseparable from $x$, because
$X\setminus F$ is a neighbourhood of $x$ that does not contain $y$. Since $X$ is an $R_1$ space, $\{x\}$ and $\{y\}$ are
separated by neighbourhoods for every $y\in F$, and by (S) so are $\{x\}$ and $F$. Finally let $F$ and $G$ be disjoint
closed subsets of $X$. By what we have shown, $F$ and $\{x\}$ are separated by neighbourhoods for every $x\in G$, and by (S)
so are $F$ and $G$. So $X$ is normal. A Hausdorff space is an $R_1$ space and a $T_1$ space
({prf:ref}`prop-hausdorff-hierarchy`).
:::

:::{prf:theorem} $\sigma$-compact locally compact spaces
:label: thm-locally-compact-paracompact

Let $X$ be a weakly locally compact $\sigma$-compact Hausdorff space.

1. Let $F\subseteq X$ be a closed set, and for every $x\in F$ let $\mathcal{B}_x$ be a fundamental system of
   neighbourhoods of $x$. Then there are a family $(x_j)_{j\in J}$ of points of $F$ and sets $B_j\in\mathcal{B}_{x_j}$ such
   that the family $(B_j)_{j\in J}$ is locally finite and $F\subseteq\bigcup_{j\in J}B_j$.
1. The space $X$ is paracompact. In particular every locally compact Hausdorff space
   that is second countable is paracompact.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-locally-compact-sigma-compact` the space $X$ has an exhaustion $(K_n)_{n\in\mathbb{N}}$ by compact
sets. Adding the empty set at the beginning of the sequence, we may suppose that $K_0=\emptyset$, and we put
$K_{-1}=\emptyset$. For $n\in\mathbb{N}$ let
$$
C_n=F\cap K_{n+1}\setminus\operatorname{int}(K_n),\qquad O_n=\operatorname{int}(K_{n+2})\setminus K_{n-1}.
$$
The set $C_n$ is compact ({prf:ref}`prop-compact-sets`). The set $O_n$ is open, because $K_{n-1}$ is closed
({prf:ref}`thm-compact-sets-hausdorff`), and $C_n\subseteq O_n$, because $K_{n+1}\subseteq\operatorname{int}(K_{n+2})$ and
$K_{n-1}\subseteq\operatorname{int}(K_n)$. The sets $C_n$ cover $F$: if $x\in F$ and $n$ is the least number with
$x\in K_{n+1}$, then $x\notin K_n$, so $x\in C_n$.

For every $n$ and $x\in C_n$ choose $B_{n,x}\in\mathcal{B}_x$ with $B_{n,x}\subseteq O_n$. Since $C_n$ is compact, there is a
finite set $E_n\subseteq C_n$ such that the sets $B_{n,x}$ with $x\in E_n$ cover $C_n$. The family of the sets $B_{n,x}$ with
$n\in\mathbb{N}$ and $x\in E_n$ covers $F$. It is locally finite: every point of $X$ has the neighbourhood
$\operatorname{int}(K_m)$ for some $m$ ({prf:ref}`prop-compact-exhaustions`), and if $\operatorname{int}(K_m)$ meets
$B_{n,x}\subseteq X\setminus K_{n-1}$, then $n-1<m$. There are finitely many such $n$, and the sets $E_n$ are finite.

(2) Let $(U_i)_{i\in I}$ be an open cover of $X$, and for $x\in X$ let $\mathcal{B}_x$ be the set of the open neighbourhoods of
$x$ that are contained in some $U_i$. This is a fundamental system of neighbourhoods of $x$. The family $(B_j)$ of (1) for
$F=X$ is a locally finite open refinement of $(U_i)$. The last assertion follows from
{prf:ref}`thm-locally-compact-sigma-compact`.
:::

% history

Dieudonné introduced paracompact spaces in 1944, as a generalisation of compact spaces that
contains most spaces in use {cite:p}`Dieudonne1944`. A paracompact space was there a Hausdorff
space in which every open cover has a locally finite open refinement. Locally finite covers had
been used by Weil in 1937, for locally compact spaces and with a more restrictive definition (p.
34 of {cite}`Weil1937`; no. 1 of {cite}`Dieudonne1944`). The paper contains the main results of
this page: paracompact spaces are normal, closed subspaces of paracompact spaces are
paracompact, and so are products of a compact and a paracompact space and locally compact spaces
that are countable unions of compact sets. It also shows that metrisable spaces with a countable
base are paracompact, and it ends with a list of questions.

Two of these questions were answered soon. Sorgenfrey showed in 1947 that the product of two
paracompact spaces need not be paracompact {cite:p}`Sorgenfrey1947`. A. H. Stone proved in 1948
that every metrisable space is paracompact, and that for Hausdorff spaces paracompactness agrees
with full normality, which Tukey had defined in 1940 by means of open covers and had proved for
metrisable spaces (Theorems 1 and 2, and Corollary 1 to Theorem 1, of {cite}`StoneAH1948`;
Chapter V, Theorem 8.12, pp. 52–53 of {cite}`Tukey1940`). In 1953 Michael characterised paracompact spaces among the regular spaces by
conditions that look weaker, such as the existence of locally finite refinements by arbitrary
sets {cite:p}`Michael1953Paracompact`. For these results see also p. 313 of
{cite}`Engelking1989`.

The text follows Dieudonné's paper, and Bourbaki (Chapter I, §9, no. 10 of {cite}`Bourbaki1989`)
and Engelking (Section 5.1 of {cite}`Engelking1989`) for locally finite families and precise
refinements. In these three works paracompact spaces are Hausdorff spaces, and in Kelley's book
they are regular spaces (Chapter 5 of {cite}`Kelley1975`). {prf:ref}`thm-paracompact-normal` is
proved here for all paracompact $R_1$ spaces; for Hausdorff spaces it is Dieudonné's first
theorem.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/LocallyFinite.lean` and
`Topology/Compactness/LocallyFinite.lean`, by Yury Kudryashov,
`Topology/Compactness/Paracompact.lean`, by Reid Barton and Yury Kudryashov, and
`Topology/Compactness/SigmaCompact.lean`, by Johannes Hölzl, Mario Carneiro, and Yury Kudryashov.
