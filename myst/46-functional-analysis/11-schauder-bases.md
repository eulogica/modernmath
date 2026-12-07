(sec-schauder-bases)=
# Schauder bases and basic sequences

A Schauder basis gives every vector a unique expansion as a norm-convergent
series. Bases need not exist even in separable spaces, but basic sequences, the
bases of closed subspaces, exist in every infinite-dimensional Banach space and
are the basic tool for studying subspaces. Spaces with a Schauder basis also
provide the coefficient spaces used in the entries on Borel complexity
({prf:ref}`def-cc-coefficient-space`).

:::{prf:definition} Schauder basis
:label: def-schauder-basis

A sequence $(e_n)$ in an infinite-dimensional Banach space $X$ is a *basis*
of $X$ if every $x\in X$ has a unique expansion $x=\sum_{n=1}^\infty a_ne_n$,
the series converging in norm. It is a *Schauder basis* if there are
$e_n^*\in X^*$ with $e_k^*(e_j)=\delta_{jk}$ and $x=\sum_ne_n^*(x)e_n$ for all
$x$; the $e_n^*$ are the *biorthogonal functionals*. Every basis of a
Banach space is a Schauder basis, a fact proved with the closed graph
theorem (Definitions 1.1.1 and 1.1.2 and
Theorem 1.1.3 of {cite}`AlbiacKalton2006`). A space with a basis is separable, and the
order of a basis matters (discussion following
Definition 1.1.1 of {cite}`AlbiacKalton2006`).
:::

A basis in this sense is unrelated to a Hamel basis: by the Baire category
theorem ({prf:ref}`thm-baire-category`), a Hamel basis of an
infinite-dimensional Banach space is uncountable (discussion following
Definition 1.1.1 of {cite}`AlbiacKalton2006`).

:::{prf:proposition} Basis constant
:label: prop-basis-constant

Let $(e_n)$ be a basis of $X$ with partial sum projections
$S_nx=\sum_{k\leq n}e_k^*(x)e_k$. Then $K=\sup_n\|S_n\|<\infty$; $K$ is the
*basis constant*, and the basis is *monotone* if $K=1$. The norm
$|||x|||=\sup_n\|S_nx\|$ is equivalent to the original norm and makes the basis
monotone (Proposition 1.1.4, Definition 1.1.5 and
Remark 1.1.6 of {cite}`AlbiacKalton2006`).
:::

:::{prf:definition} Basic sequences
:label: def-basic-sequence

A sequence $(e_k)$ in a Banach space is *basic* if it is a basis of its
closed linear span $[e_k]$. A sequence of non-zero vectors is basic if and only
if there is $K$ with $\|\sum_{k\leq m}a_ke_k\|\leq K\|\sum_{k\leq n}a_ke_k\|$
for all scalars $a_k$ and all $m\leq n$ (Definition 1.1.8 and
Proposition 1.1.9 of {cite}`AlbiacKalton2006`). Two bases or basic sequences $(x_n)$ and
$(y_n)$ are *equivalent* if $\sum a_nx_n$ converges exactly when $\sum
a_ny_n$ does; this holds if and only if $x_n\mapsto y_n$ extends to an
isomorphism $[x_n]\to[y_n]$ (Definition 1.3.1 and
Theorem 1.3.2 of {cite}`AlbiacKalton2006`). A *block basic sequence* of $(e_n)$ is a
sequence of non-zero vectors $u_n=\sum_{j=p_{n-1}+1}^{p_n}a_je_j$ with
$p_0<p_1<\cdots$; it is basic with basis constant at most that of $(e_n)$
(Definition 1.3.4 and Lemma 1.3.5 of {cite}`AlbiacKalton2006`).
:::

:::{prf:example}
:label: ex-schauder-bases

1. The unit vectors $e_n$ form a basis of $\ell^p$, $1\leq p<\infty$, and of
   $c_0$ (Section 1.2 of {cite}`AlbiacKalton2006`).
1. $C[0,1]$ has a monotone basis, constructed by Schauder; the exponential
   system is not a basis of $C(\mathbb{T})$ (Section 1.2 and
   Theorem 1.2.1 of {cite}`AlbiacKalton2006`).
1. The Haar system is a monotone basis of $L^p[0,1]$ for $1\leq p<\infty$
   (Definition 6.1.2 and Proposition 6.1.3 of {cite}`AlbiacKalton2006`).
1. $\ell^\infty$ and $L^\infty[0,1]$ have no basis, since they are not
   separable ({prf:ref}`prop-separability-classical`).

:::

:::{prf:theorem} Small perturbations
:label: thm-small-perturbations

Let $(x_n)$ be a basic sequence with basis constant $K$ and $(y_n)$ a sequence
with $2K\sum_n\|x_n-y_n\|/\|x_n\|=\theta<1$. Then there is an invertible
operator $T$ of the ambient space with $Tx_n=y_n$; in particular $(y_n)$ is a
basic sequence equivalent to $(x_n)$, and it is a basis if $(x_n)$ is
(Theorem 1.3.9 of {cite}`AlbiacKalton2006`).
:::

:::{prf:theorem} Bessaga–Pełczyński selection principle
:label: thm-bessaga-pelczynski-selection

Let $(e_n)$ be a basis of $X$ with basis constant $K$ and $(x_n)$ a sequence in
$X$ with $\inf_n\|x_n\|>0$ and $\lim_ne_k^*(x_n)=0$ for every $k$. Then a
subsequence of $(x_n)$ is the image of a block basic sequence of $(e_n)$ under an
invertible operator on $X$, and for $\varepsilon>0$ it can be chosen with basis
constant at most $K+\varepsilon$ (Proposition 1.3.10 of {cite}`AlbiacKalton2006`).
The condition $\inf_n\|x_n\|>0$ may be weakened to the condition that $(x_n)$
does not converge to $0$ in norm, since such a sequence has a subsequence
bounded away from $0$; in particular the principle applies to every sequence
converging weakly but not in norm to $0$ (Proposition 1.3.10 of {cite}`AlbiacKalton2006`; 4.3.19 of {cite}`Megginson1998`). Bessaga and Pełczyński proved, for real
Banach spaces, that a subsequence of $(x_n)$ is a basic sequence equivalent to a block basic sequence of $(e_n)$
(Theorem 3 of {cite}`BessagaPelczynski1958`).
:::

:::{prf:theorem} Existence of basic sequences
:label: thm-basic-sequences-exist

For every $\varepsilon>0$, every infinite-dimensional Banach space contains a
basic sequence with basis constant less than $1+\varepsilon$. Every weakly null
sequence $(x_n)$ with $\inf_n\|x_n\|>0$ has a basic subsequence with basis
constant less than $1+\varepsilon$ (Theorem 1.4.4, Corollary 1.5.3 and
Proposition 1.5.4 of {cite}`AlbiacKalton2006`).
:::

Banach stated without proof that every infinite-dimensional Banach space has an
infinite-dimensional subspace with a basis. Bessaga and Pełczyński deduced
this from their selection principle, by embedding a separable subspace in
$C[0,1]$, which has a basis, and showed that every weakly null sequence $(x_n)$
with $\inf_n\|x_n\|>0$ has a basic subsequence (introduction and
Corollaries C.1 and C.3 of {cite}`BessagaPelczynski1958`). Pełczyński proves a more
general selection, first proved by Bessaga in his thesis, with both proofs
based on an idea of Mazur: if $G\subseteq Y^*$ is a norming set, that is,
$\|y\|=\sup\{|g(y)|:g\in G,\ \|g\|=1\}$ for every $y\in Y$, and $(y_n)$ is a
sequence in $Y$ with $0<\inf_n\|y_n\|\leq\sup_n\|y_n\|<\infty$ and
$\lim_ng(y_n)=0$ for every $g\in G$, then a subsequence of $(y_n)$ is a basic
sequence (introduction and Proposition of {cite}`Pelczynski1962`).

:::{prf:definition} Approximation property
:label: def-approximation-property

A Banach space $B$ has the *approximation property* if every compact
operator from a Banach space into $B$ is a norm limit of finite-rank operators
(introduction of {cite}`Enflo1973`).
:::

:::{prf:theorem} Enflo
:label: thm-enflo-basis

There is a separable reflexive Banach space that does not have the
approximation property and has no Schauder basis (Theorem 1 of {cite}`Enflo1973`).
:::

Enflo's theorem answers the basis problem, whether every separable Banach space
has a basis, in the negative (introduction of {cite}`Enflo1973`; Section 1.4 of {cite}`AlbiacKalton2006`). A Banach space with a basis has the
approximation property, through the partial sum projections
(introduction of {cite}`Enflo1973`).

:::{prf:theorem} Pełczyński's universal basis
:label: thm-pelczynski-universal

There is a Banach space $U$ with a normalized bimonotone Schauder basis $(u_n)$
such that every seminormalized basic sequence in a Banach space is equivalent to a
subsequence $(u_{l_n})$ for which the natural projection onto
$[u_{l_n}]$ has norm one; $U$ is unique up to isomorphism with this property
(Theorem 1.9 of {cite}`Dodos2010`), where the theorem is attributed to
Pełczyński. Since every infinite-dimensional Banach space contains a
normalized basic sequence ({prf:ref}`thm-basic-sequences-exist`), it
follows that every infinite-dimensional Banach space contains a subspace
isomorphic to a complemented subspace of $U$.
:::
