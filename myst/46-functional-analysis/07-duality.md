---
description: "The duals of the classical Banach spaces, the adjoint of a bounded operator, and the closed range theorem."
---

(sec-duality)=
# Dual spaces and adjoint operators

This section identifies the duals of the classical spaces of
[](#sec-classical-spaces) and introduces the adjoint of a bounded
operator. Duality turns questions about ranges of operators into questions
about kernels of their adjoints, and the closed range theorem says when this is
exact.

:::{prf:theorem} Duals of sequence spaces
:label: thm-sequence-space-duals

Let $1\leq p<\infty$ and $1/p+1/q=1$, with $q=\infty$ if $p=1$. For
$y=(y_j)$ in $\ell^q$ the functional $x\mapsto\sum_jx_jy_j$ on $\ell^p$ has norm
$\|y\|_q$, and every element of $(\ell^p)^*$ is of this form for a unique $y$;
so $(\ell^p)^*\cong\ell^q$ isometrically. In the same way $(c_0)^*\cong\ell^1$
isometrically, and $(c)^*\cong\ell^1\oplus\mathbb{F}$, where the pair $(u,\lambda)$
corresponds to $x\mapsto\sum_ku_kx_k+\lambda\lim_kx_k$ and has norm
$\|u\|_1+|\lambda|$ (Theorem 2.2.4 and Example 2.2.6 of {cite}`Davidson2025`; Propositions 11.18, 11.19 and 11.20 of {cite}`Brezis2011`).
:::

:::{prf:proof}
For $p>1$ and $\varphi\in(\ell^p)^*$, put $y_j=\varphi(e_j)$; testing $\varphi$
on $x=\sum_{j\leq N}|y_j|^{q-2}\overline{y_j}e_j$ gives
$\sum_{j\leq N}|y_j|^q\leq\|\varphi\|(\sum_{j\leq N}|y_j|^q)^{1/p}$, so
$\|y\|_q\leq\|\varphi\|$. The reverse inequality is Hölder's inequality, and
$\varphi$ agrees with the functional defined by $y$ on the dense subspace of
finitely supported sequences (proof of Theorem 2.2.4 of {cite}`Davidson2025`; proof of Proposition 11.18 of {cite}`Brezis2011`). For $p=1$ and $c_0$ the same
argument works with $|y_j|\leq\|\varphi\|$, respectively with the test vectors
$\sum_{j\leq n}(\overline{y_j}/|y_j|)e_j$ (Example 2.2.6 of {cite}`Davidson2025`).
:::

:::{prf:theorem} Duals of $L^p$-spaces
:label: thm-lp-duals

Let $(\Omega,\mu)$ be a measure space, $1\leq p<\infty$ and $1/p+1/q=1$. If
$p>1$, or if $p=1$ and $\mu$ is $\sigma$-finite, then every $\varphi\in(L^p)^*$
is of the form $f\mapsto\int uf\,d\mu$ for a unique $u\in L^q$, and
$\|u\|_q=\|\varphi\|$; so $(L^p)^*\cong L^q$
(Theorems 4.11 and 4.14 of {cite}`Brezis2011`; Remarks 2.2.5 of {cite}`Davidson2025`).
Brezis proves these statements for $\sigma$-finite measures
(Chapter 4, introduction of {cite}`Brezis2011`); Davidson states the case $p>1$ for
arbitrary measures (Remarks 2.2.5 of {cite}`Davidson2025`).
:::

:::{prf:remark}
:label: rem-linfty-dual

The dual of $L^\infty$ is in general larger than $L^1$. For Lebesgue measure on
$\mathbb{R}^N$, a Hahn–Banach extension to $L^\infty$ of the evaluation
functional $f\mapsto f(0)$ on $C_c(\mathbb{R}^N)$ is not given by any function in
$L^1$ (Section 4.3, part C of {cite}`Brezis2011`). Brezis notes that, since
$L^\infty(\Omega;\mathbb{C})$ is a commutative C\*-algebra, Gelfand's theorem
identifies it with $C(K;\mathbb{C})$ for a compact space $K$, and hence its dual
with a space of Radon measures on $K$ (Section 4.3, Remark 7 of {cite}`Brezis2011`);
compare [](#sec-commutative).
:::

:::{prf:theorem} Riesz representation theorem
:label: thm-riesz-representation

Let $K$ be a compact Hausdorff space. Then $C(K)^*$ is isometrically isomorphic
to the space $M(K)$ of regular Borel measures on $K$ (signed measures for real
scalars, complex measures for complex scalars) with the total variation norm
$\|\mu\|=|\mu|(K)$, the duality being $\langle f,\mu\rangle=\int_Kf\,d\mu$. If
$K$ is metrizable, every finite Borel measure on $K$ is regular
(Theorem 4.1.1 of {cite}`AlbiacKalton2006`; Remarks 2.2.5 of {cite}`Davidson2025`).
For a locally compact Hausdorff space $X$, $C_0(X)^*$ is the space of complex
Radon measures on $X$ (Remarks 2.2.5 of {cite}`Davidson2025`).
:::

:::{prf:definition} Adjoint operator
:label: def-adjoint

The *adjoint* of $T\in B(X,Y)$ is $T^*\in B(Y^*,X^*)$, $T^*g=g\circ T$
(Definition 4.1.1 and Example 2.6.21 of {cite}`Davidson2025`). For operators on a
Hilbert space this is the Banach space adjoint, which differs from the Hilbert
space adjoint by conjugate-linear identifications (compare
{prf:ref}`thm-riesz-frechet`) (Section 4.2 of {cite}`Davidson2025`).
:::

:::{prf:proposition}
:label: prop-adjoint-properties

Let $X$, $Y$ and $Z$ be Banach spaces, $T\in B(X,Y)$ and $S\in B(Y,Z)$. The map
$T\mapsto T^*$ is linear, $I_X^*=I_{X^*}$, $(ST)^*=T^*S^*$, $T^{**}$ restricts
to $T$ on $X\subseteq X^{**}$, and $\|T^*\|=\|T\|$. Moreover
$\ker T^*=(\operatorname{ran}T)^\perp$ and
$\ker T=(\operatorname{ran}T^*)_\perp$ (Theorem 4.1.2 and
Lemma 4.1.7 of {cite}`Davidson2025`; Section 2.6, Remark 16, and
Corollary 2.18 of {cite}`Brezis2011`).
:::

:::{prf:proof}
The algebraic identities are direct. Clearly $\|T^*\|\leq\|T\|$, and applying
this to $T^*$ and using $T^{**}|_X=T$ and the isometry $X\subseteq X^{**}$ gives
$\|T\|\leq\|T^{**}\|\leq\|T^*\|$. A functional $g$ annihilates
$\operatorname{ran}T$ if and only if $T^*g=0$; and $x$ is annihilated by
$\operatorname{ran}T^*$ if and only if $g(Tx)=0$ for all $g\in Y^*$, that is,
$Tx=0$ by {prf:ref}`cor-norming-functionals` (proofs of
Theorem 4.1.2 and Lemma 4.1.7 of {cite}`Davidson2025`).
:::

:::{prf:theorem} Closed range theorem
:label: thm-closed-range

Let $X$ and $Y$ be Banach spaces and $T\in B(X,Y)$. The following are
equivalent: $\operatorname{ran}T$ is closed; $\operatorname{ran}T^*$ is
closed; $\operatorname{ran}T=(\ker T^*)_\perp$;
$\operatorname{ran}T^*=(\ker T)^\perp$. Moreover $T$ is surjective if and only if
there is $C$ with $\|g\|\leq C\|T^*g\|$ for all $g\in Y^*$, if and only if $T^*$
is injective with closed range (Theorems 2.19 and 2.20 of {cite}`Brezis2011`).
Brezis proves these statements for closed densely defined unbounded operators,
of which bounded operators are a special case (Section 2.6 of {cite}`Brezis2011`).
:::
