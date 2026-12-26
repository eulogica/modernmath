(sec-unconditional-bases)=
# Unconditional bases and the James space

A basis is unconditional when the expansions converge in every order. A space with such a basis
is reflexive exactly when it contains neither $c_0$ nor $\ell^1$. Without unconditionality the
picture changes, as the James space shows: it is not reflexive, contains neither $c_0$ nor
$\ell^1$, and is isomorphic to its bidual.

:::{prf:definition} Unconditional convergence
:label: def-unconditional-convergence

A series $\sum_nx_n$ in a Banach space is *unconditionally convergent* if
$\sum_nx_{\pi(n)}$ converges for every permutation $\pi$ of $\mathbb{N}$;
equivalently, every subseries converges, or $\sum_n\varepsilon_nx_n$
converges for all signs $\varepsilon_n$. It is *weakly unconditionally
Cauchy* (WUC) if $\sum_n|f(x_n)|<\infty$ for every $f\in X^*$. Unconditionally
convergent series are WUC, and their rearrangements have the same sum.
:::

:::{prf:theorem} Bessaga–Pełczyński theorem
:label: thm-bessaga-pelczynski-c0

In a Banach space $X$ every WUC series converges unconditionally if and only if
$X$ contains no subspace isomorphic to $c_0$; that is, $X$ contains a subspace isomorphic to
$c_0$ if and only if some WUC series in $X$ does
not converge unconditionally. Elsewhere the WUC series are called
weakly unconditionally convergent, and are defined by the condition of
{prf:ref}`def-unconditional-convergence`
or as the series all of whose rearrangements are weakly Cauchy.
A WUC series is the same as the image of the
unit vector basis of $c_0$ under a bounded operator $c_0\to X$.
:::

:::{prf:theorem} Orlicz–Pettis theorem
:label: thm-orlicz-pettis

If every subseries of a series in a Banach space converges weakly, then the
series converges unconditionally in norm.
:::

:::{prf:definition} Unconditional basis
:label: def-unconditional-basis

A basis $(e_n)$ of a Banach space is *unconditional* if
$\sum_ne_n^*(x)e_n$ converges unconditionally for every $x$; equivalently,
every permutation of $(e_n)$ is a basis, or there is $K$ with
$\|\sum_{n\leq N}a_ne_n\|\leq K\|\sum_{n\leq N}b_ne_n\|$ whenever
$|a_n|\leq|b_n|$. The least such $K$ is the *unconditional basis constant*.
The unit vector bases of $c_0$ and $\ell^p$, $1\leq p<\infty$, are
unconditional, while the summing basis $f_n=e_1+\dots+e_n$ of $c_0$ is not.
:::

:::{prf:definition} Shrinking and boundedly complete bases
:label: def-shrinking-basis

A basis $(e_n)$ of $X$ is *shrinking* if its biorthogonal functionals form a
basis of $X^*$; equivalently, every $f\in X^*$ has norm tending to $0$ on the
tail spaces $[e_n]_{n>N}$, or every bounded block basic sequence of $(e_n)$ is
weakly null. It is *boundedly complete* if $\sum_na_ne_n$ converges
whenever its partial sums are bounded. The unit vector basis of
$\ell^p$, $1<p<\infty$, is both; that of $\ell^1$ is boundedly complete but
$\ell^1$ has no shrinking basis, since $\ell^\infty$ is not separable. If $X$ has a boundedly complete
basis, then $X$ is isomorphic to a dual space, so $c_0$ has no boundedly complete
basis.
:::

A Banach space whose dual has a basis has a shrinking basis, so that its dual has a boundedly
complete basis. This is given here without proof.

:::{prf:theorem} Bases and reflexivity
:label: thm-james-bases

A Banach space with a basis is reflexive if and only if the basis is boundedly
complete and shrinking.
:::

:::{prf:proof}
*Proof that the conditions are necessary.*
Let $X$ be reflexive. If $\sup_N\|\sum_{n\leq N}a_ne_n\|<\infty$, a subsequence
of the partial sums converges weakly to some $u$, and $e_n^*(u)=a_n$, so
$\sum_na_ne_n=u$ converges. If some $f\in X^*$ had norm at least $\varepsilon$
on all tail spaces, then, since finitely supported vectors are dense in them,
there would be $p_0<p_1<\cdots$ and unit vectors $v_n$ in the span of
$e_{p_{n-1}+1},\dots,e_{p_n}$ with $|f(v_n)|\geq\varepsilon/2$; a weakly
convergent subsequence must have limit $0$ since its coordinates are eventually
$0$, a contradiction. Both steps use
{prf:ref}`thm-eberlein-smulian`.
:::

The reflexivity of a Banach space with a basis can also be read off its basic sequences: such a
space is reflexive if and only if every basic sequence in it is boundedly complete, if and only
if every basic sequence in it is shrinking. This extends to all Banach spaces: a Banach space
$X$ is reflexive if and only if every subspace of $X$ with a basis is reflexive, if and only if
every bounded basic sequence in $X$ converges weakly to $0$, if and only if every basic sequence
in $X$ is shrinking, if and only if every basic sequence in $X$ is boundedly complete. These
characterisations are given here without proof.

:::{prf:theorem} Unconditional bases and reflexivity
:label: thm-james-unconditional

Let $X$ be a Banach space with an unconditional basis.

1. If $X$ contains no subspace isomorphic to $c_0$ or $\ell^1$, then $X$ is
   reflexive.
1. If $X^{**}$ is separable, then $X$ is reflexive.
1. The basis fails to be shrinking if and only if $X$ contains a complemented
   subspace isomorphic to $\ell^1$, and fails to be boundedly complete if and only
   if $X$ contains a complemented subspace isomorphic to $c_0$. Hence a
   non-reflexive space with an unconditional basis contains a complemented copy
   of $c_0$ or of $\ell^1$, and its bidual is not separable.

:::

:::{prf:example} The James space
:label: ex-james-space

Let $J$ be the real Banach space of sequences $\xi$ with $\lim_n\xi(n)=0$ and
$$
\|\xi\|_J=\frac{1}{\sqrt2}\sup\Bigl((\xi(p_n)-\xi(p_0))^2+\sum_{k=1}^n
(\xi(p_k)-\xi(p_{k-1}))^2\Bigr)^{1/2}<\infty,
$$
the supremum being over all $n$ and $1\leq p_0<p_1<\dots<p_n$. The unit vectors form a monotone
shrinking basis of $J$ that is not boundedly complete, so $J$ is not reflexive;
$J$ has codimension one in $J^{**}$, and $J^{**}$ is isometric to $J$. Consequently $J$ has no unconditional basis, and in fact it embeds in no Banach
space with an unconditional basis. The dual of $J$ has no unconditional
basis either.
:::

:::{prf:proposition}
:label: prop-no-unconditional-basis

The spaces $C[0,1]$ and $L^1[0,1]$ do not embed in any Banach space with an
unconditional basis; in particular they have no unconditional basis. The Haar system is not an unconditional basis of $L^1$, but it is an
unconditional basis of $L^p$ for $1<p<\infty$.
:::

% history

Orlicz proved {prf:ref}`thm-orlicz-pettis` in 1929, in a study of orthogonal expansions
{cite:p}`Orlicz1929`. Banach's book quotes the result only for weakly sequentially complete
spaces. Pettis found it independently in 1938, for the integration of functions and the study of
measures with values in a Banach space {cite:p}`Pettis1938`; see Section 2.4 of
{cite}`AlbiacKalton2006` and Section 4.3 of {cite}`Megginson1998`. The unconditionality of the
Haar system in $L^p$, $1<p<\infty$, goes back to an inequality that Paley proved in 1932 for the
Walsh series of the functions in these spaces {cite:p}`Paley1932`, and that Marcinkiewicz
carried over to the Haar system in 1938 {cite:p}`Marcinkiewicz1938`; see also Section 6.1 of
{cite}`AlbiacKalton2006`.

Unconditional bases seem to appear for the first time in a paper of Karlin of 1948, under the
name of absolute bases {cite:p}`Karlin1948`. Karlin showed that $C[0,1]$ has none, and that a
space with an unconditional basis is reflexive when its bidual is separable; see Section 3.1 and
Proposition 3.5.4 of {cite}`AlbiacKalton2006` and p. 518 of {cite}`James1950`. The present name
is that of James, whose paper of 1950 contains most of the results of this page. It proves
{prf:ref}`thm-james-bases` (Theorem 1 of {cite}`James1950`) and the criterion of
{prf:ref}`thm-james-unconditional` by the subspaces $c_0$ and $\ell^1$ (Theorem 2 of
{cite}`James1950`), from which it obtains Karlin's theorem again (Corollary 1 of
{cite}`James1950`). Its principal aim was to refute the conjecture that a Banach space is
reflexive when it is isomorphic to its bidual, or when its bidual is separable. The space
constructed for this purpose is $J$ with an equivalent norm: it is separable, not reflexive,
isomorphic to its bidual, and isometric to a hyperplane of its bidual, and neither it nor its
dual has an unconditional basis (Example of {cite}`James1950`). In 1951 James changed the norm
and obtained a non-reflexive space that is isometrically isomorphic to its bidual
{cite:p}`James1951`; see also Section 3.5, Remark 14 of {cite}`Brezis2011` and Theorem 4.5.9 and
the discussion following it of {cite}`Megginson1998`.

{prf:ref}`thm-bessaga-pelczynski-c0` was proved by Bessaga and Pełczyński in 1958 for real
Banach spaces (Theorem 5 of {cite}`BessagaPelczynski1958`), as one of the first applications of
basic sequences. Their weakly unconditionally convergent series are those all of whose
rearrangements are weakly Cauchy (Definition 3 of {cite}`BessagaPelczynski1958`), while
Pełczyński later used the condition of {prf:ref}`def-unconditional-convergence` (p. 220 of
{cite}`Pelczynski1960`). In 1961 Pełczyński showed that $L^1[0,1]$ embeds in no space with an
unconditional basis {cite:p}`Pelczynski1961`. The description of reflexivity by basic sequences
was found by Singer in 1962 for the spaces with a basis (Theorem 2 and Corollary 1 of
{cite}`Singer1962`); in the same volume Pełczyński extended it to all Banach spaces, in answer
to a question of Singer (introduction and Theorem 2 of {cite}`Pelczynski1962`). Johnson,
Rosenthal, and Zippin proved in 1971 that a space whose dual has a basis has a shrinking basis;
this answered a question of Karlin (Theorem 1.4 and Section 1 of
{cite}`JohnsonRosenthalZippin1971`).

The text follows Chapters 2, 3, and 6 of the book of Albiac and Kalton {cite:p}`AlbiacKalton2006`
and, for {prf:ref}`thm-james-bases` and the James space, also Megginson's book
{cite:p}`Megginson1998`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files
`Mathlib/Topology/Algebra/InfiniteSum/Defs.lean` (by Johannes Hölzl),
`Mathlib/Analysis/Normed/Group/InfiniteSum.lean` (by Sébastien Gouëzel, Heather Macbeth,
Johannes Hölzl, and Yury Kudryashov), and `Mathlib/Analysis/Normed/Module/Bases.lean` (by
Michał Świętek). The other links point to Tau Ceti, to the files
`WeaklyUnconditionallyCauchy.lean`, `BoundedCoefficients.lean`, and `OrliczPettis.lean` of
the directory `TauCeti/Analysis/Normed/Module`; `LinearCombination.lean`, `Basis.lean`, and
`Reflexive.lean` of the directory `TauCeti/Topology/ContinuousMap/ZeroAtInfty`;
`Unconditional.lean` and `Reflexive.lean` of the directory
`TauCeti/Analysis/Normed/Module/Bases`; `Basis.lean` and `Reflexive.lean` of the directory
`TauCeti/Analysis/Normed/Lp`; and `TauCeti/Analysis/Normed/Module/Bases/Dual/Basic.lean`.
{prf:ref}`thm-james-unconditional`, {prf:ref}`ex-james-space`, and
{prf:ref}`prop-no-unconditional-basis` were not found in either library.
