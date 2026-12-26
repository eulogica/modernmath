---
description: "The duals of the classical Banach spaces, the adjoint of a bounded operator, and the closed range theorem."
---

(sec-duality)=
# Dual spaces and adjoint operators

This page identifies the duals of the classical spaces of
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
$\|u\|_1+|\lambda|$.
:::

:::{prf:proof}
For $p>1$ and $\varphi\in(\ell^p)^*$, put $y_j=\varphi(e_j)$; testing $\varphi$
on $x=\sum_{j\leq N}|y_j|^{q-2}\overline{y_j}e_j$ gives
$\sum_{j\leq N}|y_j|^q\leq\|\varphi\|(\sum_{j\leq N}|y_j|^q)^{1/p}$, so
$\|y\|_q\leq\|\varphi\|$. The reverse inequality is Hölder's inequality, and
$\varphi$ agrees with the functional defined by $y$ on the dense subspace of
finitely supported sequences. For $p=1$ and $c_0$ the same
argument works with $|y_j|\leq\|\varphi\|$, respectively with the test vectors
$\sum_{j\leq n}(\overline{y_j}/|y_j|)e_j$.
:::

:::{prf:theorem} Duals of $L^p$-spaces
:label: thm-lp-duals

Let $(\Omega,\mu)$ be a measure space, $1\leq p<\infty$, and $1/p+1/q=1$. If
$p>1$, or if $p=1$ and $\mu$ is $\sigma$-finite, then every $\varphi\in(L^p)^*$
is of the form $f\mapsto\int uf\,d\mu$ for a unique $u\in L^q$, and
$\|u\|_q=\|\varphi\|$; so $(L^p)^*\cong L^q$.
:::

:::{prf:remark}
:label: rem-linfty-dual

The dual of $L^\infty$ is in general larger than $L^1$. For Lebesgue measure on
$\mathbb{R}^N$, a Hahn–Banach extension to $L^\infty$ of the evaluation
functional $f\mapsto f(0)$ on $C_c(\mathbb{R}^N)$ is not given by any function in
$L^1$. Since
$L^\infty(\Omega;\mathbb{C})$ is a commutative C\*-algebra, Gelfand's theorem
identifies it with $C(K;\mathbb{C})$ for a compact space $K$, and hence its dual
with a space of Radon measures on $K$;
compare [](#sec-commutative).
:::

:::{prf:theorem} Riesz representation theorem
:label: thm-riesz-representation

Let $K$ be a compact Hausdorff space. Then $C(K)^*$ is isometrically isomorphic
to the space $M(K)$ of regular Borel measures on $K$ (signed measures for real
scalars, complex measures for complex scalars) with the total variation norm
$\|\mu\|=|\mu|(K)$, the duality being $\langle f,\mu\rangle=\int_Kf\,d\mu$. If
$K$ is metrizable, every finite Borel measure on $K$ is regular.
For a locally compact Hausdorff space $X$, $C_0(X)^*$ is in the same way the space of the regular
signed or complex Borel measures on $X$. Here $\mu$ is called regular if its variation $|\mu|$ is
regular ({prf:ref}`def-regular-measure`), and $\int f\,d\mu=\int fh\,d|\mu|$, where $h$ is a
measurable function with $|h|=1$ and $\mu=h|\mu|$ ({prf:ref}`thm-decomposition-of-complex-measures`(3)).
:::

:::{prf:proof}
The statement on metrizable spaces is {prf:ref}`thm-regularity-metrizable`(2). We prove the
statement for $X$. For a compact space it is the statement on $C(K)$.

*The norm.* Let $\mu=h|\mu|$ be regular, and let $\Phi_\mu(f)=\int f\,d\mu$ for $f\in C_0(X)$. Clearly
$|\Phi_\mu(f)|\leq\|f\|_\infty\,|\mu|(X)$. Let $\varepsilon>0$. By {prf:ref}`prop-regular-measures`(2) and
{prf:ref}`thm-density-continuous-functions`(2) the space $C_c(X)$ is dense in $L^1(|\mu|)$. So there is $g\in C_c(X)$ with
$\int|g-\overline h|\,d|\mu|<\varepsilon$. The map $z\mapsto z/\max(1,|z|)$ of the scalars to the unit disc does not increase
distances, and it fixes the values of $\overline h$. So we may replace $g$ by $g/\max(1,|g|)$ and assume that $|g|\leq1$. Then

$$
\big|\Phi_\mu(g)-|\mu|(X)\big|=\Big|\int(g-\overline h)h\,d|\mu|\Big|<\varepsilon .
$$

Hence $\|\Phi_\mu\|=|\mu|(X)$. If $\mu$ and $\nu$ are regular, then so are $\mu+\nu$ and $c\mu$ for every scalar $c$, because
$|\mu+\nu|\leq|\mu|+|\nu|$, and because a finite measure $\varrho$ is regular if and only if for every Borel set $A$ and every
$\varepsilon>0$ there are a compact set $L$ and an open set $U$ with $L\subseteq A\subseteq U$ and $\varrho(U\setminus L)<\varepsilon$. So
$\mu\mapsto\Phi_\mu$ is an isometric linear map from the space of the regular measures to $C_0(X)^*$.

*Every functional is given by a measure.* Let $\Phi\in C_0(X)^*$. For $f\in C_c(X)$ with $f\geq0$ let

$$
\Lambda(f)=\sup\{|\Phi(g)|:g\in C_c(X),\ |g|\leq f\}\leq\|\Phi\|\,\|f\|_\infty .
$$

Clearly $\Lambda(cf)=c\Lambda(f)$ for $c\geq0$. We show that $\Lambda(f_1+f_2)=\Lambda(f_1)+\Lambda(f_2)$. If $|g_1|\leq f_1$ and
$|g_2|\leq f_2$, then we can multiply $g_1$ and $g_2$ by scalars of absolute value $1$ such that $\Phi(g_1)\geq0$ and
$\Phi(g_2)\geq0$, and so $|\Phi(g_1)|+|\Phi(g_2)|=\Phi(g_1+g_2)\leq\Lambda(f_1+f_2)$. Conversely let $|g|\leq f_1+f_2$. For $j=1,2$ let
$g_j=gf_j/(f_1+f_2)$ where $f_1+f_2>0$, and $g_j=0$ elsewhere. These functions are continuous, since $|g_j|\leq f_j$. We have
$g=g_1+g_2$, and so $|\Phi(g)|\leq\Lambda(f_1)+\Lambda(f_2)$.

So there is a positive linear functional on the real functions in $C_c(X)$ that is equal to $\Lambda$ at the functions $f\geq0$; its
value at $f_1-f_2$ with $f_1,f_2\geq0$ is $\Lambda(f_1)-\Lambda(f_2)$. By {prf:ref}`thm-riesz-markov-kakutani` it is the integral with
respect to a regular Borel measure $\lambda$, and $\lambda(X)\leq\|\Phi\|$ by {prf:ref}`prop-bounded-positive-functionals`(2). For
every $f\in C_c(X)$ we have

$$
|\Phi(f)|\leq\Lambda(|f|)=\int|f|\,d\lambda .
$$

Since $C_c(X)$ is dense in $L^1(\lambda)$, there is a continuous linear functional on $L^1(\lambda)$ of norm at most $1$ that has the
value $\Phi(f)$ at every $f\in C_c(X)$. By {prf:ref}`thm-lp-duals` there is a measurable function $u$ with $|u|\leq1$ and
$\Phi(f)=\int fu\,d\lambda$ for every $f\in C_c(X)$. The measure $\mu=u\lambda$ satisfies $|\mu|=|u|\lambda\leq\lambda$ by
{prf:ref}`prop-complex-densities`(2). So it is regular, and $\Phi(f)=\int f\,d\mu=\Phi_\mu(f)$ for $f\in C_c(X)$. Since $C_c(X)$ is
dense in $C_0(X)$, we obtain $\Phi=\Phi_\mu$.
:::

:::{prf:definition} Adjoint operator
:label: def-adjoint

The *adjoint* of $T\in B(X,Y)$ is $T^*\in B(Y^*,X^*)$, $T^*g=g\circ T$. For operators on a
Hilbert space this is the Banach space adjoint, which differs from the Hilbert
space adjoint by conjugate-linear identifications (compare
{prf:ref}`thm-riesz-frechet`).
:::

:::{prf:proposition}
:label: prop-adjoint-properties

Let $X$, $Y$, and $Z$ be Banach spaces, $T\in B(X,Y)$, and $S\in B(Y,Z)$. The map
$T\mapsto T^*$ is linear, $I_X^*=I_{X^*}$, $(ST)^*=T^*S^*$, $T^{**}$ restricts
to $T$ on $X\subseteq X^{**}$, and $\|T^*\|=\|T\|$. Moreover
$\ker T^*=(\operatorname{ran}T)^\perp$ and
$\ker T=(\operatorname{ran}T^*)_\perp$.
:::

:::{prf:proof}
The algebraic identities are direct. Clearly $\|T^*\|\leq\|T\|$, and applying
this to $T^*$ and using $T^{**}|_X=T$ and the isometry $X\subseteq X^{**}$ gives
$\|T\|\leq\|T^{**}\|\leq\|T^*\|$. A functional $g$ annihilates
$\operatorname{ran}T$ if and only if $T^*g=0$; and $x$ is annihilated by
$\operatorname{ran}T^*$ if and only if $g(Tx)=0$ for all $g\in Y^*$, that is,
$Tx=0$ by {prf:ref}`cor-norming-functionals`.
:::

:::{prf:theorem} Closed range theorem
:label: thm-closed-range

Let $X$ and $Y$ be Banach spaces and $T\in B(X,Y)$. The following are
equivalent: $\operatorname{ran}T$ is closed; $\operatorname{ran}T^*$ is
closed; $\operatorname{ran}T=(\ker T^*)_\perp$;
$\operatorname{ran}T^*=(\ker T)^\perp$. Moreover $T$ is surjective if and only if
there is $C$ with $\|g\|\leq C\|T^*g\|$ for all $g\in Y^*$, if and only if $T^*$
is injective with closed range.
:::

% history

The first duals to be found were those of spaces of functions and sequences. Fréchet and Riesz
described in 1907 the continuous linear functionals on $L^2$ (p. 1415 of
{cite}`Frechet1907`; p. 1410 of {cite}`Riesz1907Geometry`). Landau proved in the same year that, for $p>1$, a series
$\sum_ja_jx_j$ which converges for every $x$ in $\ell^p$ has coefficients in $\ell^q$
{cite:p}`Landau1907`. Riesz determined the dual of $L^p$ for $p>1$ on an interval in 1910
{cite:p}`Riesz1910`, and Steinhaus treated the case $p=1$ in 1919 {cite:p}`Steinhaus1919`.
Banach collected these results in the book of 1932, with the duals of $c$ and $\ell^1$ (Chapter
IV, § 4 of {cite}`Banach1932`). The functionals on the space of bounded measurable functions
were described by Fichtenholz and Kantorovitch in 1934 with the help of integrals against
finitely additive set functions {cite:p}`FichtenholzKantorovitch1934`.

Riesz proved in 1909 that every continuous linear functional on $C[0,1]$ is a Stieltjes integral
{cite:p}`Riesz1909Operations`. Radon extended this in 1913 to closed bounded sets in Euclidean
spaces, where the Stieltjes integral becomes an integral against a countably additive set
function {cite:p}`Radon1913`. Markoff studied positive functionals on normal spaces in 1938
{cite:p}`Markoff1938`, and Kakutani gave the theorem for compact Hausdorff spaces in 1941
{cite:p}`Kakutani1941M`. It is therefore also called the Riesz–Markov–Kakutani theorem. The proof in
the text is the one in the book of Conway (Appendix C of {cite}`Conway1990`); Cohn writes a functional as a combination of
positive ones instead (Section 7.3 of {cite}`Cohn2013`).

Banach introduced the adjoint of an operator between arbitrary Banach spaces in 1929
{cite:p}`Banach1929II`. In the same paper are the theorems that relate the solvability of an
equation $Tx=y$ to that of the adjoint equation. Riesz had proved some of them for $L^p$ in
1910, and for $\ell^p$ in the book of 1913 ({cite}`Riesz1910`; {cite}`Riesz1913`). The closed
range theorem is contained in the first section of Chapter X of Banach's book
{cite:p}`Banach1932`. Hausdorff gave another account of the theory in 1932, in which an operator
is called normally solvable when its range consists of the vectors annihilated by the kernel of
the adjoint, and proved that this happens exactly when the range is closed
{cite:p}`Hausdorff1932`.

The text follows the books of Davidson {cite:p}`Davidson2025` and Brezis {cite:p}`Brezis2011`,
and for the functionals on $C(K)$ also the book of Albiac and Kalton {cite:p}`AlbiacKalton2006`.
Brezis proves the statements on the duals of $L^p$ for $\sigma$-finite measures, while Davidson
states the case $p>1$ for arbitrary measures. The closed range theorem is proved by Brezis for
closed densely defined operators, which need not be bounded.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files
`Mathlib/MeasureTheory/Measure/Regular.lean` (by Sébastien Gouëzel, Floris van Doorn, and
Yury Kudryashov), and `Mathlib/Topology/Algebra/Module/Spaces/ContinuousLinearMap.lean` (by
Anatole Dedecker and Yury Kudryashov). The other links point to Tau Ceti, to the files
`TauCeti/Analysis/Normed/Lp/Dual.lean`;
`TauCeti/Topology/ContinuousMap/ZeroAtInfty/Dual.lean`;
`TauCeti/MeasureTheory/Function/Lp/Dual.lean`;
`TauCeti/MeasureTheory/Integral/RieszMarkovKakutani/Dual.lean`;
`TauCeti/MeasureTheory/VectorMeasure/RegularSubmodule.lean`; `Functoriality.lean` and
`Adjoint.lean` of the directory `TauCeti/Analysis/Normed/Module/Dual`;
`TauCeti/Analysis/LocallyConvex/Transpose.lean`; and
`TauCeti/Analysis/Normed/Module/Annihilator.lean`. Mathlib has the adjoint of an operator
between Banach spaces as the precomposition with the operator,
`ContinuousLinearMap.precomp`. The name `ContinuousLinearMap.adjoint` is that of the adjoint
on Hilbert spaces. The dual of the space of the convergent sequences and the dual of
$C_0(X)$ for a space $X$ that is not compact were not found in either library.
