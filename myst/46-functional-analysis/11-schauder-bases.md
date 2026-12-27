(sec-schauder-bases)=
# Schauder bases and basic sequences

A Schauder basis gives every vector a unique expansion as a norm-convergent
series. Bases need not exist even in separable spaces, but basic sequences, the
bases of closed subspaces, exist in every infinite-dimensional Banach space and
are the basic tool for studying subspaces. Spaces with a Schauder basis also
provide the coefficient spaces used on the pages about Borel complexity
({prf:ref}`def-cc-coefficient-space`).

:::{prf:definition} Schauder basis
:label: def-schauder-basis

A sequence $(e_n)$ in an infinite-dimensional Banach space $X$ is a *basis*
of $X$ if every $x\in X$ has a unique expansion $x=\sum_{n=1}^\infty a_ne_n$,
the series converging in norm. It is a *Schauder basis* if there are
$e_n^*\in X^*$ with $e_k^*(e_j)=\delta_{jk}$ and $x=\sum_ne_n^*(x)e_n$ for all
$x$; the $e_n^*$ are the *biorthogonal functionals*. Every basis of a
Banach space is a Schauder basis, a fact proved with the closed graph
theorem. A space with a basis is separable, and the
order of a basis matters.
:::

A basis in this sense is unrelated to a Hamel basis: by the Baire category
theorem ({prf:ref}`thm-baire-category`), a Hamel basis of an
infinite-dimensional Banach space is uncountable.

:::{prf:proposition} Basis constant
:label: prop-basis-constant

Let $(e_n)$ be a basis of $X$ with partial sum projections
$S_nx=\sum_{k\leq n}e_k^*(x)e_k$. Then $K=\sup_n\|S_n\|<\infty$; $K$ is the
*basis constant*, and the basis is *monotone* if $K=1$. The norm
$|||x|||=\sup_n\|S_nx\|$ is equivalent to the original norm and makes the basis
monotone.
:::

:::{prf:definition} Basic sequences
:label: def-basic-sequence

A sequence $(e_k)$ in a Banach space is *basic* if it is a basis of its
closed linear span $[e_k]$. A sequence of non-zero vectors is basic if and only
if there is $K$ with $\|\sum_{k\leq m}a_ke_k\|\leq K\|\sum_{k\leq n}a_ke_k\|$
for all scalars $a_k$ and all $m\leq n$. Two bases or basic sequences $(x_n)$ and
$(y_n)$ are *equivalent* if $\sum a_nx_n$ converges exactly when $\sum
a_ny_n$ does; this holds if and only if $x_n\mapsto y_n$ extends to an
isomorphism $[x_n]\to[y_n]$. A *block basic sequence* of $(e_n)$ is a
sequence of non-zero vectors $u_n=\sum_{j=p_{n-1}+1}^{p_n}a_je_j$ with
$p_0<p_1<\cdots$; it is basic with basis constant at most that of $(e_n)$.
:::

:::{prf:example}
:label: ex-schauder-bases

1. The unit vectors $e_n$ form a basis of $\ell^p$, $1\leq p<\infty$, and of
   $c_0$.
1. $C[0,1]$ has a monotone basis; the exponential system is not a basis of $C(\mathbb{T})$.
1. The Haar system is a monotone basis of $L^p[0,1]$ for $1\leq p<\infty$.
1. $\ell^\infty$ and $L^\infty[0,1]$ have no basis, since they are not
   separable ({prf:ref}`prop-separability-classical`).

:::

:::{prf:theorem} Small perturbations
:label: thm-small-perturbations

Let $(x_n)$ be a basic sequence with basis constant $K$ and $(y_n)$ a sequence
with $2K\sum_n\|x_n-y_n\|/\|x_n\|=\theta<1$. Then there is an invertible
operator $T$ of the ambient space with $Tx_n=y_n$; in particular $(y_n)$ is a
basic sequence equivalent to $(x_n)$, and it is a basis if $(x_n)$ is.
:::

:::{prf:theorem} Bessaga–Pełczyński selection principle
:label: thm-bessaga-pelczynski-selection

Let $(e_n)$ be a basis of $X$ with basis constant $K$ and $(x_n)$ a sequence in
$X$ with $\inf_n\|x_n\|>0$ and $\lim_ne_k^*(x_n)=0$ for every $k$. Then a
subsequence of $(x_n)$ is the image of a block basic sequence of $(e_n)$ under an
invertible operator on $X$, and for $\varepsilon>0$ it can be chosen with basis
constant at most $K+\varepsilon$.
The condition $\inf_n\|x_n\|>0$ may be weakened to the condition that $(x_n)$
does not converge to $0$ in norm, since such a sequence has a subsequence
bounded away from $0$; in particular the principle applies to every sequence
converging weakly but not in norm to $0$. In each case a subsequence of $(x_n)$ is a basic sequence equivalent to a block basic sequence of $(e_n)$.
:::

:::{prf:theorem} Existence of basic sequences
:label: thm-basic-sequences-exist

For every $\varepsilon>0$, every infinite-dimensional Banach space contains a
basic sequence with basis constant less than $1+\varepsilon$. Every weakly null
sequence $(x_n)$ with $\inf_n\|x_n\|>0$ has a basic subsequence with basis
constant less than $1+\varepsilon$.
:::

That every infinite-dimensional Banach space has an infinite-dimensional subspace with a basis
also follows from the selection principle ({prf:ref}`thm-bessaga-pelczynski-selection`), by
embedding a separable subspace in $C[0,1]$, which has a basis. A more general selection is given
here without proof: if $G\subseteq Y^*$ is a norming set, that is,
$\|y\|=\sup\{|g(y)|:g\in G,\ \|g\|=1\}$ for every $y\in Y$, and $(y_n)$ is a sequence in $Y$
with $0<\inf_n\|y_n\|\leq\sup_n\|y_n\|<\infty$ and $\lim_ng(y_n)=0$ for every $g\in G$, then a
subsequence of $(y_n)$ is a basic sequence.

:::{prf:definition} Approximation property
:label: def-approximation-property

A Banach space $B$ has the *approximation property* if every compact
operator from a Banach space into $B$ is a norm limit of finite-rank operators.
:::

:::{prf:theorem} A separable space without a basis
:label: thm-enflo-basis

There is a separable reflexive Banach space that does not have the
approximation property and has no Schauder basis.
:::

This answers the basis problem, whether every separable Banach space
has a basis, in the negative. A Banach space with a basis has the
approximation property, through the partial sum projections.

:::{prf:theorem} Pełczyński's universal basis
:label: thm-pelczynski-universal

There is a Banach space $U$ with a normalized bimonotone Schauder basis $(u_n)$
such that every seminormalized basic sequence in a Banach space is equivalent to a
subsequence $(u_{l_n})$ for which the natural projection onto
$[u_{l_n}]$ has norm one; $U$ is unique up to isomorphism with this property. Since every infinite-dimensional Banach space contains a
normalized basic sequence ({prf:ref}`thm-basic-sequences-exist`), it
follows that every infinite-dimensional Banach space contains a subspace
isomorphic to a complemented subspace of $U$.
:::

% history

Schauder introduced bases in 1927, in the paper that proves the fixed point theorem for compact
convex sets. The axioms for the function spaces of that paper ask for a sequence of unit vectors
in which every element has a unique expansion, and for the continuity of the coefficients
{cite:p}`Schauder1927`. In the following year Schauder showed that the orthogonal system which
Haar had defined in the dissertation {cite:p}`Haar1910` is a basis of $L^p[0,1]$ for every
$p\geq1$ {cite:p}`Schauder1928`. The basis of $C[0,1]$ in {prf:ref}`ex-schauder-bases` is also
due to Schauder (Section 1.2 of {cite}`AlbiacKalton2006`).

Banach's book of 1932 treats bases by the methods of the new theory, and asks whether every
separable Banach space has one (p. 111 of {cite}`Banach1932`). It states without proof that
every infinite-dimensional Banach space has an infinite-dimensional subspace with a basis (p.
238 of {cite}`Banach1932`). In 1940 Krein, Milman, and Rutman showed that a space with a basis
also has a basis of finite linear combinations of the terms of any given dense sequence
{cite:p}`KreinMilmanRutman1940`. The theory of basic sequences took its present form in the
paper of Bessaga and Pełczyński of 1958, on real Banach spaces. It contains a theorem on small
perturbations (Theorem 1 of {cite}`BessagaPelczynski1958`) and the selection principle (Theorem
3 of {cite}`BessagaPelczynski1958`), and deduces from them the statement of Banach, with the
existence of basic subsequences of the weakly null sequences that are bounded away from zero
(introduction and Corollaries C.1 and C.3 of {cite}`BessagaPelczynski1958`). The selection from
a sequence that tends to zero on a norming set, stated after
{prf:ref}`thm-basic-sequences-exist`, was first proved by Bessaga in the thesis; Pełczyński
published a proof in 1962. Both proofs rest on an idea of Mazur (introduction and Proposition of
{cite}`Pelczynski1962`).

The approximation problem, whether every compact operator into a Banach space is a limit of
operators of finite rank, is closely related to a question of real analysis that Mazur entered
in the Scottish Book in 1936 (Section 3.4 of {cite}`Megginson1998`). Grothendieck found many
equivalent forms of the approximation property in the memoir of 1955 {cite:p}`Grothendieck1955`.
Enflo solved the problem in the negative in 1973, and with it the basis problem
{cite:p}`Enflo1973`; see also Section 1.4 of {cite}`AlbiacKalton2006`. A few years before,
Pełczyński had constructed the universal space of {prf:ref}`thm-pelczynski-universal`
{cite:p}`Pelczynski1969`, at a time when it was not known whether every separable Banach space
is isomorphic to a complemented subspace of it (Section 13.3 of {cite}`AlbiacKalton2006`).

The text follows Chapter 1 of the book of Albiac and Kalton {cite:p}`AlbiacKalton2006`, with the
selection principle also as in Megginson's book (4.3.19 of {cite}`Megginson1998`), and takes the
approximation property and {prf:ref}`thm-enflo-basis` from Enflo's paper. The form of
{prf:ref}`thm-pelczynski-universal` is that of Dodos, who attributes it to Pełczyński (Theorem
1.9 of {cite}`Dodos2010`). The definition used here, by compact operators, is the original one;
many authors ask instead that the identity be approximated by operators of finite rank uniformly
on compact sets, which is equivalent by a theorem of Grothendieck (Theorem 3.4.32 of
{cite}`Megginson1998`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the file
`Mathlib/Analysis/Normed/Module/Bases.lean` (by Michał Świętek). The other links point to
Tau Ceti, to the files `Monotone.lean`, `Basic.lean`, and `WeaklyNull.lean` of the directory
`TauCeti/Analysis/Normed/Module/Bases`; `TauCeti/Analysis/Normed/Lp/Basis.lean`;
`TauCeti/Topology/ContinuousMap/ZeroAtInfty/Basis.lean`; `Basic.lean` and `Ambient.lean` of
the directory `TauCeti/Analysis/Normed/Module/Bases/Perturbation`; and `Basic.lean` and
`CompactOperator.lean` of the directory
`TauCeti/Analysis/Normed/Module/ApproximationProperty`. In both libraries a basis is a
family of vectors with its biorthogonal functionals, as in the definition of a Schauder
basis in {prf:ref}`def-schauder-basis`, and the index set and the way of summation are
arbitrary. {prf:ref}`thm-bessaga-pelczynski-selection`, {prf:ref}`thm-enflo-basis`, and
{prf:ref}`thm-pelczynski-universal` were not found in either library.
