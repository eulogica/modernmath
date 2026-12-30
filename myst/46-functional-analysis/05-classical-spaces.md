---
description: "The classical sequence and function spaces in Banach space theory, including ℓᵖ, c₀, Lᵖ, and C(K), with their norms and separability."
---

(sec-classical-spaces)=
# The classical spaces

The sequence spaces $\ell^p$ and $c_0$, the spaces $L^p(\mu)$ of integrable
functions, and the spaces $C(K)$ of continuous functions are the basic examples
of Banach spaces; most of the theory was developed to understand them. This
page defines them and records which of them are separable. Their duals are
described in [](#sec-duality), and their isomorphic structure in
[](#sec-unconditional-bases) and [](#sec-sequence-spaces-structure).

:::{prf:example} Sequence spaces
:label: ex-sequence-spaces

For $1\leq p<\infty$, $\ell^p$ is the space of scalar sequences $(a_i)_{i\geq1}$
with $\|(a_i)\|_p=(\sum_i|a_i|^p)^{1/p}<\infty$, and $\ell^\infty$ the space of
bounded sequences with $\|(a_i)\|_\infty=\sup_i|a_i|$; the spaces
$c=\{(a_i):\lim_ia_i\text{ exists}\}$ and $c_0=\{(a_i):\lim_ia_i=0\}$ carry the
norm of $\ell^\infty$. These are
Banach spaces, $c_0\subseteq c\subseteq\ell^\infty$ with $c_0$ closed in $c$ and
$c$ closed in $\ell^\infty$, $\ell^2$ is a Hilbert space
([](#sec-hilbert-spaces)), and for $1\leq p\leq q\leq\infty$ one has
$\ell^p\subseteq\ell^q$ with $\|x\|_q\leq\|x\|_p$; in particular
$\ell^p\subseteq c_0$ for $p<\infty$. The
*unit vectors* $e_n=(0,\dots,0,1,0,\dots)$, with $1$ in the $n$-th
place, lie in all these spaces. More generally, for a set $\Gamma$ one defines
$\ell^p(\Gamma)$ and $c_0(\Gamma)$ in the same way, as the $\ell^p$ and $c_0$
products of copies of the scalar field indexed by $\Gamma$.
:::

:::{prf:theorem} $L^p$ spaces
:label: thm-lp-spaces

Let $(\Omega,\mathcal{M},\mu)$ be a measure space and $1\leq p\leq\infty$. The
space $L^p(\mu)$ consists of the classes, modulo equality almost everywhere, of
measurable functions $f$ with $\|f\|_p=(\int|f|^p\,d\mu)^{1/p}<\infty$ for
$p<\infty$, and of essentially bounded measurable functions, with
$\|f\|_\infty=\operatorname{ess\,sup}|f|$, for $p=\infty$. Let $p'$ be the conjugate exponent,
$1/p+1/p'=1$.

1. (Hölder's inequality) If $f\in L^p$ and $g\in L^{p'}$, then $fg\in L^1$
   and $\int|fg|\leq\|f\|_p\|g\|_{p'}$.
1. (Minkowski's inequality) $\|\cdot\|_p$ is a norm on $L^p$.
1. (Fischer–Riesz) $L^p(\mu)$ is a Banach space.

Taking $\mu$ the counting
measure on $\mathbb{N}$ gives the spaces $\ell^p$.
:::

:::{prf:proof}
The three items are {prf:ref}`thm-hoelder-inequality-integrals`, {prf:ref}`thm-minkowski-inequality-integrals`, and
{prf:ref}`thm-completeness-lebesgue-spaces` for exponents that are at least $1$.
:::

:::{prf:example} Spaces of continuous functions
:label: ex-continuous-function-spaces

For a compact Hausdorff space $K$, $C(K)$ is the space of continuous scalar
functions on $K$ with $\|f\|_\infty=\sup_{x\in K}|f(x)|$; it is a Banach space,
since uniform limits of continuous functions are continuous. For a locally
compact Hausdorff space $X$, $C_0(X)$ is the space of continuous functions $f$
such that $\{x:|f(x)|\geq\varepsilon\}$ is compact for every $\varepsilon>0$,
again a Banach space for the supremum norm, in which the space $C_c(X)$ of
continuous functions with compact support is dense; with $X=\mathbb{N}$
discrete, $C_0(\mathbb{N})=c_0$.
Here $C_c(\mathbb{N})$ is the space of finitely supported sequences, a proper
dense subspace of $c_0$, so $C_c(X)$ need not be complete.
:::

:::{prf:example} Restriction of continuous functions
:label: ex-quotient-continuous-functions

Let $E$ be a closed subset of a compact Hausdorff space $X$, and
$I(E)=\{f\in C(X):f|_E=0\}$. Then $I(E)$ is a closed subspace of $C(X)$, and
$C(X)/I(E)$ is isometrically isomorphic to $C(E)$ via $h+I(E)\mapsto h|_E$;
that this map is onto is Tietze's extension theorem.
:::

:::{prf:proposition} Separability
:label: prop-separability-classical

1. The spaces $c_0$, $c$, and $\ell^p$, $1\leq p<\infty$, are separable, and
   $\ell^\infty$ is not.
1. If $\mu$ is $\sigma$-finite and the $\sigma$-algebra of $(\Omega,\mathcal{M},\mu)$ is
   countably generated, then $L^p(\mu)$ is separable for $1\leq p<\infty$; for example
   $L^p(\Omega)$ for Borel sets $\Omega\subseteq\mathbb{R}^N$ with Lebesgue measure. The
   assumption that $\mu$ is $\sigma$-finite cannot be dropped: counting measure on the Borel
   sets of $[0,1]$, a countably generated $\sigma$-algebra, gives the non-separable space
   $\ell^p([0,1])$. $L^\infty(\Omega)$ is not separable unless $\Omega$ consists of finitely
   many atoms.
1. For a compact Hausdorff space $K$, $C(K)$ is separable if and only if $K$
   is metrizable.

A Banach space with an uncountable family of pairwise disjoint non-empty open
sets is not separable; this is how
non-separability of $\ell^\infty$ and $L^\infty$ is usually seen.
:::

:::{prf:theorem} Classification of spaces of continuous functions
:label: thm-ck-classification

1. (Banach–Stone theorem) If $K$ and $L$ are compact Hausdorff spaces and $C(K)$ and
   $C(L)$ are isometrically isomorphic, then $K$ and $L$ are homeomorphic.
1. If $K$ is an infinite compact metric space, then $C(K)$ is isomorphic to
   $C(K)\oplus\mathbb{R}$, hence to its hyperplanes.
1. (Miljutin's theorem) If $K$ is an uncountable compact metric space, then $C(K)$ is
   isomorphic to $C[0,1]$.

So the isomorphism type of $C(K)$ does not determine $K$: for
$K=[0,1]\cup\{2\}$ one has $C(K)\cong C[0,1]$. Also $L^\infty[0,1]$ is isomorphic to
$\ell^\infty$. These results are for real scalars.
:::

% history

The first classical spaces came from the theory of integral equations. The space $\ell^2$
appears, in the form of the sequences of variables with convergent sum of squares, in Hilbert's
work of 1906 {cite:p}`Hilbert1906`. That the square integrable functions form a complete space
was proved in 1907 by Fischer and, in an equivalent form, by Riesz ({cite}`Fischer1907`;
{cite}`Riesz1907Orthogonal`). Riesz introduced the spaces $L^p$ on an interval in 1910
{cite:p}`Riesz1910` and treated the spaces $\ell^p$ in a book of 1913 {cite:p}`Riesz1913`. The
space of the continuous functions on an interval, with the distance given by the maximum, was
studied by Fréchet in 1906 {cite:p}`Frechet1906`.

Part (1) of {prf:ref}`thm-ck-classification` is in Banach's book of 1932 for metrizable spaces
{cite:p}`Banach1932`, and Stone proved it in general in 1937 (Theorem 83 of {cite}`Stone1937`).
Banach also asked in the book whether the spaces of continuous functions on an interval and on
a square are isomorphic. Miljutin's theorem answers this question. Miljutin proved it in a
thesis of 1952, but it was published only in 1966, at the suggestion of Pełczyński
{cite:p}`Miljutin1966`. The spaces $C(K)$ for countable compact spaces $K$ had been classified
by Bessaga and Pełczyński in 1960 {cite:p}`BessagaPelczynski1960`. That $L^\infty[0,1]$ is
isomorphic to $\ell^\infty$ was shown by Pełczyński in 1958 {cite:p}`Pelczynski1958`. See
Chapter 4 of the book of Albiac and Kalton for these credits {cite:p}`AlbiacKalton2006`.

The definitions follow the book of Davidson {cite:p}`Davidson2025`, and the results on
separability the books of Brezis {cite:p}`Brezis2011` and of Albiac and Kalton. Brezis proves
the facts on $L^p$ spaces for $\sigma$-finite measures and notes that this assumption is not
essential. The notation for the products of copies of the scalars indexed by a set is that of
Namioka and Phelps {cite:p}`NamiokaPhelps1975`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files
`Mathlib/Analysis/Normed/Lp/lpSpace.lean` (by Heather Macbeth and Jireh Loreaux);
`Basic.lean` and `Complete.lean` (by Rémy Degenne and Sébastien Gouëzel) of the directory
`Mathlib/MeasureTheory/Function/LpSpace`; `Defs.lean` (by Rémy Degenne and Sébastien
Gouëzel), `CompareExp.lean` (by Rémy Degenne and Eric Wieser), and `TriangleInequality.lean`
(by Rémy Degenne) of the directory `Mathlib/MeasureTheory/Function/LpSeminorm`;
`Compact.lean` (by Kim Morrison), `ZeroAtInfty.lean` and `Ideals.lean` (by Jireh Loreaux),
and `SecondCountableSpace.lean` (by Yury Kudryashov) of the directory
`Mathlib/Topology/ContinuousMap`; `Mathlib/Topology/UniformSpace/CompactConvergence.lean`
(by Oliver Nash and Yury Kudryashov); `Mathlib/Topology/TietzeExtension.lean` (by Yury
Kudryashov); and `Mathlib/MeasureTheory/Measure/SeparableMeasure.lean` (by Etienne Marion).
The other links point to Tau Ceti, to the files `Basic.lean` and `C0Ideal.lean` of the
directory `TauCeti/Analysis/Normed/Lp`, and `CompactlySupported.lean` and `Discrete.lean` of
the directory `TauCeti/Topology/ContinuousMap/ZeroAtInfty`. The space of the convergent
sequences, the isometry of {prf:ref}`ex-quotient-continuous-functions`, the parts of
{prf:ref}`prop-separability-classical` on $L^\infty$ and on compact spaces with a separable
space $C(K)$, and {prf:ref}`thm-ck-classification` were not found in either library. That
$\ell^\infty$ is not separable is linked to the file
`TauCeti/Topology/ContinuousMap/Bounded/Nonseparable.lean` of Tau Ceti.
