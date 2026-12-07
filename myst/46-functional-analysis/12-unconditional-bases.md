(sec-unconditional-bases)=
# Unconditional bases and the James space

A basis is unconditional when the expansions converge in every order. For such
bases James's theorems describe reflexivity completely in terms of the
subspaces $c_0$ and $\ell^1$. Without unconditionality the picture changes, as
James's space shows: it is not reflexive, contains neither $c_0$ nor $\ell^1$, and
is isomorphic to its bidual.

:::{prf:definition} Unconditional convergence
:label: def-unconditional-convergence

A series $\sum_nx_n$ in a Banach space is *unconditionally convergent* if
$\sum_nx_{\pi(n)}$ converges for every permutation $\pi$ of $\mathbb{N}$;
equivalently, every subseries converges, or $\sum_n\varepsilon_nx_n$
converges for all signs $\varepsilon_n$. It is *weakly unconditionally
Cauchy* (WUC) if $\sum_n|f(x_n)|<\infty$ for every $f\in X^*$. Unconditionally
convergent series are WUC, and their rearrangements have the same sum
(Definitions 2.4.1 and 2.4.3, Lemma 2.4.2 and
Proposition 2.4.4 of {cite}`AlbiacKalton2006`).
:::

:::{prf:theorem} Bessaga–Pełczyński
:label: thm-bessaga-pelczynski-c0

In a Banach space $X$ every WUC series converges unconditionally if and only if
$X$ contains no subspace isomorphic to $c_0$
(Theorem 2.4.11 of {cite}`AlbiacKalton2006`). Bessaga and Pełczyński proved it
for real Banach spaces, in the form that $X$ contains a subspace isomorphic to
$c_0$ if and only if some weakly unconditionally convergent series in $X$ does
not converge unconditionally (Theorem 5 of {cite}`BessagaPelczynski1958`). Their
weakly unconditionally convergent series are those all of whose rearrangements
are weakly Cauchy (Definition 3 of {cite}`BessagaPelczynski1958`), and Pełczyński
defines weakly unconditionally convergent series by the condition of
{prf:ref}`def-unconditional-convergence` (p. 220 of {cite}`Pelczynski1960`).
A WUC series is the same as the image of the
unit vector basis of $c_0$ under a bounded operator $c_0\to X$
(Proposition 2.4.7 of {cite}`AlbiacKalton2006`).
:::

:::{prf:theorem} Orlicz–Pettis
:label: thm-orlicz-pettis

If every subseries of a series in a Banach space converges weakly, then the
series converges unconditionally in norm (Theorem 2.4.14 of {cite}`AlbiacKalton2006`).
:::

:::{prf:definition} Unconditional basis
:label: def-unconditional-basis

A basis $(e_n)$ of a Banach space is *unconditional* if
$\sum_ne_n^*(x)e_n$ converges unconditionally for every $x$; equivalently,
every permutation of $(e_n)$ is a basis, or there is $K$ with
$\|\sum_{n\leq N}a_ne_n\|\leq K\|\sum_{n\leq N}b_ne_n\|$ whenever
$|a_n|\leq|b_n|$. The least such $K$ is the *unconditional basis constant*
(Definitions 3.1.1 and 3.1.4 and Proposition 3.1.3 of {cite}`AlbiacKalton2006`).
The unit vector bases of $c_0$ and $\ell^p$, $1\leq p<\infty$, are
unconditional, while the summing basis $f_n=e_1+\dots+e_n$ of $c_0$ is not
(Example 3.1.2 of {cite}`AlbiacKalton2006`).
:::

:::{prf:definition} Shrinking and boundedly complete bases
:label: def-shrinking-basis

A basis $(e_n)$ of $X$ is *shrinking* if its biorthogonal functionals form a
basis of $X^*$; equivalently, every $f\in X^*$ has norm tending to $0$ on the
tail spaces $[e_n]_{n>N}$, or every bounded block basic sequence of $(e_n)$ is
weakly null. It is *boundedly complete* if $\sum_na_ne_n$ converges
whenever its partial sums are bounded (Definitions 3.2.5 and 3.2.8 and
Propositions 3.2.6 and 3.2.7 of {cite}`AlbiacKalton2006`). The unit vector basis of
$\ell^p$, $1<p<\infty$, is both; that of $\ell^1$ is boundedly complete but
$\ell^1$ has no shrinking basis, since $\ell^\infty$ is not separable
(Example 3.2.9 of {cite}`AlbiacKalton2006`). If $X$ has a boundedly complete
basis, then $X$ is isomorphic to a dual space, so $c_0$ has no boundedly complete
basis (Theorem 3.2.10 and Corollary 3.2.11 of {cite}`AlbiacKalton2006`).
:::

Johnson, Rosenthal and Zippin proved that a Banach space whose dual has a basis
has a shrinking basis, so that its dual has a boundedly complete basis; this
answers a question of Karlin (Theorem 1.4 and
Section 1 of {cite}`JohnsonRosenthalZippin1971`).

:::{prf:theorem} James
:label: thm-james-bases

A Banach space with a basis is reflexive if and only if the basis is boundedly
complete and shrinking (Theorem 1 of {cite}`James1950`; Theorem 3.2.13 of {cite}`AlbiacKalton2006`; Theorem 4.4.15 of {cite}`Megginson1998`).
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
$0$, a contradiction
(proof of Theorem 1 of {cite}`James1950`). Both steps use
{prf:ref}`thm-eberlein-smulian`.
:::

Singer characterizes the reflexivity of a Banach space with a basis by its
basic sequences: such a space is reflexive if and only if every basic sequence
in it is boundedly complete, if and only if every basic sequence in it is
shrinking (Theorem 2 and Corollary 1 of {cite}`Singer1962`). Answering a question of
Singer, Pełczyński extends this to all Banach spaces: a Banach space $X$ is reflexive if and only if every subspace of
$X$ with a basis is reflexive, if and only if every bounded basic sequence in
$X$ converges weakly to $0$, if and only if every basic sequence in $X$ is
shrinking, if and only if every basic sequence in $X$ is boundedly complete
(introduction and
Theorem 2 of {cite}`Pelczynski1962`).

:::{prf:theorem} James
:label: thm-james-unconditional

Let $X$ be a Banach space with an unconditional basis.

1. If $X$ contains no subspace isomorphic to $c_0$ or $\ell^1$, then $X$ is
   reflexive (Theorem 2 of {cite}`James1950`).
1. If $X^{**}$ is separable, then $X$ is reflexive
   (Corollary 1 of {cite}`James1950`), where it is cited as a known theorem of
   Karlin.
1. The basis fails to be shrinking if and only if $X$ contains a complemented
   subspace isomorphic to $\ell^1$, and fails to be boundedly complete if and only
   if $X$ contains a complemented subspace isomorphic to $c_0$. Hence a
   non-reflexive space with an unconditional basis contains a complemented copy
   of $c_0$ or of $\ell^1$, and its bidual is not separable
   (Theorems 3.3.1, 3.3.2 and 3.3.3 of {cite}`AlbiacKalton2006`).

:::

:::{prf:example} The James space
:label: ex-james-space

Let $J$ be the real Banach space of sequences $\xi$ with $\lim_n\xi(n)=0$ and
$$
\|\xi\|_J=\frac{1}{\sqrt2}\sup\Bigl((\xi(p_n)-\xi(p_0))^2+\sum_{k=1}^n
(\xi(p_k)-\xi(p_{k-1}))^2\Bigr)^{1/2}<\infty,
$$
the supremum being over all $n$ and $1\leq p_0<p_1<\dots<p_n$
(Definition 3.4.1 of {cite}`AlbiacKalton2006`). The unit vectors form a monotone
shrinking basis of $J$ that is not boundedly complete, so $J$ is not reflexive;
$J$ has codimension one in $J^{**}$, and $J^{**}$ is isometric to $J$
(Propositions 3.4.2 and 3.4.4, Remark 3.4.5 and
Theorem 3.4.6 of {cite}`AlbiacKalton2006`). Consequently $J$ has no unconditional basis
(Corollary 3.4.7 of {cite}`AlbiacKalton2006`), and in fact it embeds in no Banach
space with an unconditional basis (Proposition 3.5.4(i) of {cite}`AlbiacKalton2006`).
James introduced this space, with an equivalent norm, and proved that it is
separable, not reflexive, isomorphic to its bidual and isometric to a
hyperplane of its bidual, and that neither it nor its dual has an unconditional
basis (Example of {cite}`James1950`). The isometric version, a non-reflexive space
isometrically isomorphic to its bidual, is due to James, in a paper of 1951, as
attributed in (Section 3.5, Remark 14 of {cite}`Brezis2011`) and
(Theorem 4.5.9 and the discussion following it of {cite}`Megginson1998`).
:::

:::{prf:proposition}
:label: prop-no-unconditional-basis

The spaces $C[0,1]$ and $L^1[0,1]$ do not embed in any Banach space with an
unconditional basis; in particular they have no unconditional basis
(Proposition 3.5.4(ii) and Theorem 6.3.3 of {cite}`AlbiacKalton2006`). The result
for $C[0,1]$ is attributed to Karlin in (Proposition 3.5.4 of {cite}`AlbiacKalton2006`).
The Haar system is not an unconditional basis of $L^1$, but it is an
unconditional basis of $L^p$ for $1<p<\infty$
(Proposition 6.3.1 and Theorem 6.1.6 of {cite}`AlbiacKalton2006`).
:::
