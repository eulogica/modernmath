---
description: "The classical sequence and function spaces in Banach space theory, including ℓᵖ, c₀, Lᵖ and C(K), with their norms and separability."
---

(sec-classical-spaces)=
# The classical spaces

The sequence spaces $\ell^p$ and $c_0$, the spaces $L^p(\mu)$ of integrable
functions and the spaces $C(K)$ of continuous functions are the basic examples
of Banach spaces; most of the theory was developed to understand them. This
entry defines them and records which of them are separable. Their duals are
described in [](#sec-duality), and their isomorphic structure in
[](#sec-unconditional-bases) and [](#sec-sequence-spaces-structure).

:::{prf:example} Sequence spaces
:label: ex-sequence-spaces

For $1\leq p<\infty$, $\ell^p$ is the space of scalar sequences $(a_i)_{i\geq1}$
with $\|(a_i)\|_p=(\sum_i|a_i|^p)^{1/p}<\infty$, and $\ell^\infty$ the space of
bounded sequences with $\|(a_i)\|_\infty=\sup_i|a_i|$; the spaces
$c=\{(a_i):\lim_ia_i\text{ exists}\}$ and $c_0=\{(a_i):\lim_ia_i=0\}$ carry the
norm of $\ell^\infty$ (Examples 2.1.2 and 2.1.3 of {cite}`Davidson2025`). These are
Banach spaces, $c_0\subseteq c\subseteq\ell^\infty$ with $c_0$ closed in $c$ and
$c$ closed in $\ell^\infty$, $\ell^2$ is a Hilbert space
([](#sec-hilbert-spaces)), and for $1\leq p\leq q\leq\infty$ one has
$\ell^p\subseteq\ell^q$ with $\|x\|_q\leq\|x\|_p$; in particular
$\ell^p\subseteq c_0$ for $p<\infty$ (Section 11.3 of {cite}`Brezis2011`). The
*unit vectors* $e_n=(0,\dots,0,1,0,\dots)$, with $1$ in the $n$-th
place, lie in all these spaces. More generally, for a set $\Gamma$ one defines
$\ell^p(\Gamma)$ and $c_0(\Gamma)$ in the same way, as the $\ell^p$ and $c_0$
products of copies of the scalar field indexed by $\Gamma$
(p. 743 of {cite}`NamiokaPhelps1975`).
:::

:::{prf:theorem} $L^p$ spaces
:label: thm-lp-spaces

Let $(\Omega,\mathcal{M},\mu)$ be a measure space and $1\leq p\leq\infty$. The
space $L^p(\mu)$ consists of the classes, modulo equality almost everywhere, of
measurable functions $f$ with $\|f\|_p=(\int|f|^p\,d\mu)^{1/p}<\infty$ for
$p<\infty$, and of essentially bounded measurable functions, with
$\|f\|_\infty=\operatorname{ess\,sup}|f|$, for $p=\infty$
(Example 2.1.3 of {cite}`Davidson2025`). Let $p'$ be the conjugate exponent,
$1/p+1/p'=1$.

1. (Hölder's inequality) If $f\in L^p$ and $g\in L^{p'}$, then $fg\in L^1$
   and $\int|fg|\leq\|f\|_p\|g\|_{p'}$ (Theorem 4.6 of {cite}`Brezis2011`).
1. (Minkowski's inequality) $\|\cdot\|_p$ is a norm on $L^p$
   (Theorem 4.7 of {cite}`Brezis2011`).
1. (Fischer–Riesz) $L^p(\mu)$ is a Banach space
   (Theorem 4.8 of {cite}`Brezis2011`).

Brezis proves these for $\sigma$-finite measures, an assumption he notes is not
essential (Chapter 4, introduction of {cite}`Brezis2011`). Taking $\mu$ the counting
measure on $\mathbb{N}$ gives the spaces $\ell^p$ (Section 11.3 of {cite}`Brezis2011`).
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
discrete, $C_0(\mathbb{N})=c_0$ (Examples 2.1.2 and 2.1.3 of {cite}`Davidson2025`).
Here $C_c(\mathbb{N})$ is the space of finitely supported sequences, a proper
dense subspace of $c_0$, so $C_c(X)$ need not be complete.
:::

:::{prf:example} Restriction of continuous functions
:label: ex-quotient-continuous-functions

Let $E$ be a closed subset of a compact Hausdorff space $X$, and
$I(E)=\{f\in C(X):f|_E=0\}$. Then $I(E)$ is a closed subspace of $C(X)$, and
$C(X)/I(E)$ is isometrically isomorphic to $C(E)$ via $h+I(E)\mapsto h|_E$;
that this map is onto is Tietze's extension theorem
(Example 2.2.11 of {cite}`Davidson2025`).
:::

:::{prf:proposition} Separability
:label: prop-separability-classical

1. The spaces $c_0$, $c$ and $\ell^p$, $1\leq p<\infty$, are separable, and
   $\ell^\infty$ is not (Propositions 11.16 and 11.17 of {cite}`Brezis2011`).
1. If $\mu$ is $\sigma$-finite and the $\sigma$-algebra of
   $(\Omega,\mathcal{M},\mu)$ is countably generated, then $L^p(\mu)$ is
   separable for $1\leq p<\infty$; for example
   $L^p(\Omega)$ for Borel sets $\Omega\subseteq\mathbb{R}^N$ with Lebesgue
   measure (Theorem 4.13 and the definition before it of {cite}`Brezis2011`).
   Brezis assumes throughout that $\mu$ is $\sigma$-finite
   (Chapter 4, introduction of {cite}`Brezis2011`), and here the assumption cannot be
   dropped: counting measure on the Borel sets of $[0,1]$, a countably generated
   $\sigma$-algebra, gives the non-separable space $\ell^p([0,1])$.
   $L^\infty(\Omega)$ is not separable unless $\Omega$ consists of finitely many
   atoms (Section 4.3, Remark 8 of {cite}`Brezis2011`).
1. For a compact Hausdorff space $K$, $C(K)$ is separable if and only if $K$
   is metrizable (Theorem 4.1.3 of {cite}`AlbiacKalton2006`).

A Banach space with an uncountable family of pairwise disjoint non-empty open
sets is not separable (Lemma 4.2 of {cite}`Brezis2011`); this is how
non-separability of $\ell^\infty$ and $L^\infty$ is usually seen.
:::

:::{prf:theorem} Classification of spaces of continuous functions
:label: thm-ck-classification

1. (Banach–Stone) If $K$ and $L$ are compact Hausdorff spaces and $C(K)$ and
   $C(L)$ are isometrically isomorphic, then $K$ and $L$ are homeomorphic. Albiac
   and Kalton record that the theorem appears for metrizable $K$ and $L$ in
   Banach's book of 1932 and was proved in general by Stone in 1937
   (Theorem 4.1.5 and the comment after it of {cite}`AlbiacKalton2006`).
1. If $K$ is an infinite compact metric space, then $C(K)$ is isomorphic to
   $C(K)\oplus\mathbb{R}$, hence to its hyperplanes
   (Proposition 4.4.1 of {cite}`AlbiacKalton2006`).
1. (Miljutin) If $K$ is an uncountable compact metric space, then $C(K)$ is
   isomorphic to $C[0,1]$ (Theorem 4.4.8 of {cite}`AlbiacKalton2006`).

So the isomorphism type of $C(K)$ does not determine $K$: for
$K=[0,1]\cup\{2\}$ one has $C(K)\cong C[0,1]$
(Remark 4.4.2 of {cite}`AlbiacKalton2006`). Also $L^\infty[0,1]$ is isomorphic to
$\ell^\infty$ (Theorem 4.3.10 of {cite}`AlbiacKalton2006`). These results are stated
in {cite}`AlbiacKalton2006` for real scalars.
:::
