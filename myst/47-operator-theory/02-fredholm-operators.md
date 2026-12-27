(sec-fredholm-operators)=
# Fredholm operators

A Fredholm operator is an operator between Banach spaces whose kernel is
finite-dimensional and whose range has finite codimension; its index is the difference
of these two dimensions. Fredholm operators are the operators that are invertible up to
finite-dimensional obstructions, and the index is stable under small and under compact
perturbations. The unilateral shift $S$ on $\ell^p$, $1\leq p<\infty$, is injective with
a range of codimension one, so it is Fredholm of index $-1$, and the backward shift is
Fredholm of index $1$.

This page contains the definition of Fredholm operators and of the index
({prf:ref}`def-fredholm-operator`); the closedness and complementation of their
ranges and kernels ({prf:ref}`prop-fredholm-closed-range`); invertible operators
as Fredholm operators of index zero ({prf:ref}`prop-invertible-fredholm`);
Atkinson's theorem, which characterises the Fredholm operators as the operators that are
invertible modulo finite-rank or modulo compact operators
({prf:ref}`thm-fredholm-characterisations`); the openness of the set of Fredholm
operators and the local constancy of the index ({prf:ref}`thm-fredholm-open` and
{prf:ref}`cor-index-homotopy`); the index of compact perturbations of multiples of
the identity ({prf:ref}`prop-identity-minus-compact-index`); the multiplicativity
of the Fredholm property with the additivity of the index
({prf:ref}`thm-index-product`); and the invariance of the index under compact
perturbations ({prf:ref}`cor-compact-perturbation`). On this page the
*codimension* of a subspace $M$ of a vector space $Y$ is the dimension of the
quotient space $Y/M$, and an operator has *finite rank* if its range is
finite-dimensional.

:::{prf:definition} Fredholm operator and index
:label: def-fredholm-operator

Let $X$ and $Y$ be Banach spaces. An operator $T\in B(X,Y)$ is a *Fredholm
operator* if $\ker T$ is finite-dimensional and the range $TX$ has finite codimension in
$Y$. The *index* of a Fredholm operator $T$ is the integer

$$
\operatorname{ind}T=\dim\ker T-\dim(Y/TX).
$$

Between locally convex spaces an operator is called a Fredholm operator if it is
invertible modulo operators of finite rank, which for Banach spaces is the same. The index is sometimes defined with the opposite sign.
:::

:::{prf:proposition} Ranges and kernels of Fredholm operators
:label: prop-fredholm-closed-range

Let $X$ and $Y$ be Banach spaces and $T\in B(X,Y)$ a Fredholm operator. Then the range
of $T$ is closed, and $\ker T$ and the range of $T$ are complemented subspaces of $X$
and of $Y$.
:::

:::{prf:proof}
Let $m=\dim(Y/TX)$ and choose $y_1,\dots,y_m\in Y$ whose classes form a basis of
$Y/TX$. The map $S\colon(X/\ker T)\oplus\mathbb{F}^m\to Y$,
$S(x+\ker T,a)=Tx+\sum_ia_iy_i$, is a bounded linear bijection from a Banach space
({prf:ref}`prop-quotient-space` and {prf:ref}`prop-direct-sums-banach`, with
{prf:ref}`thm-finite-dimensional-norms` for $\mathbb{F}^m$), hence an isomorphism by
{prf:ref}`cor-inverse-mapping`(1). So $TX=S\big((X/\ker T)\oplus\{0\}\big)$ is
closed. The kernel, which is
finite-dimensional, and the range, which is closed and of finite codimension, are
complemented by {prf:ref}`prop-finite-complemented`.
:::

:::{prf:proposition} Invertible operators are Fredholm
:label: prop-invertible-fredholm

Let $X$ and $Y$ be Banach spaces. Every invertible operator in $B(X,Y)$ is Fredholm of
index $0$, and an operator in $B(X,Y)$ is invertible if and only if it is a Fredholm
operator that is injective and surjective.
:::

:::{prf:proof}
An invertible operator has kernel $\{0\}$ and range $Y$, so it is Fredholm of index
$0$. A bijective operator is invertible by
{prf:ref}`prop-invertibility-criteria`.
:::

:::{prf:theorem} Atkinson's theorem
:label: thm-fredholm-characterisations

Let $X$ and $Y$ be Banach spaces and $T\in B(X,Y)$. The following are equivalent:

1. $T$ is a Fredholm operator;
1. there is $S\in B(Y,X)$ such that $I_X-ST$ and $I_Y-TS$ have finite rank;
1. there are closed subspaces $X_1\subseteq X$ and $Y_1\subseteq Y$ of finite
   codimension with $T(X_1)\subseteq Y_1$ such that $T$ restricts to an invertible
   operator from $X_1$ to $Y_1$;
1. there is $S\in B(Y,X)$ such that $I_X-ST$ and $I_Y-TS$ are compact.

For $X=Y$, the equivalence of (1) and (4) says that $T$ is Fredholm if and only if its
class in the quotient of $B(X)$ by the ideal of compact operators is invertible.
Invertibility here is relative to the quotient identity $[I_X]$, also when the
quotient is the zero algebra, as it is for finite-dimensional $X$.
The four conditions are also
equivalent for Hausdorff locally convex spaces, when (1) also asks that $TX$ be closed and
that $T$ be open onto $TX$; this is not proved here.
:::

:::{prf:proof}
(1) implies (2) and (3). Let $N=\ker T$. By
{prf:ref}`prop-fredholm-closed-range` the range $TX$ is closed and there are
closed subspaces $V$ and $W$ with $X=N\oplus V$ and $Y=TX\oplus W$; here $W$ is
finite-dimensional, and $V$ has finite codimension, $X/V$ being isomorphic to $N$
({prf:ref}`prop-complemented-projections`). The restriction of $T$ to $V$ is a
bounded bijection of $V$ onto the Banach space $TX$, so it is invertible by
{prf:ref}`cor-inverse-mapping`(1); this gives (3) with $X_1=V$ and $Y_1=TX$. Let
$R\colon TX\to V$ be its inverse and $P$ the bounded idempotent on $Y$ with range $TX$
and kernel $W$ ({prf:ref}`prop-complemented-projections`), and put $S=RP$. Then
$ST$ is the idempotent with range $V$ and kernel $N$, and $TS=P$, so $I_X-ST$ and
$I_Y-TS$ are the idempotents with ranges $N$ and $W$, which have finite rank.

(2) implies (4), since operators of finite rank are compact
({prf:ref}`prop-compact-operators`).

(4) implies (1). Write $ST=I_X-K$ and $TS=I_Y-L$ with $K$ and $L$ compact. Then
$\ker T\subseteq\ker(I_X-K)$, which is finite-dimensional, and $TX\supseteq TS(Y)$,
which is the range of $I_Y-L$ and has finite codimension, by
{prf:ref}`thm-riesz-compact`. So $T$ is Fredholm.

(3) implies (1). Since $T$ is injective on $X_1$, the quotient map $X\to X/X_1$ is
injective on $\ker T$, so $\dim\ker T\leq\dim X/X_1$. The range of $T$ contains
$Y_1=T(X_1)$, so it has finite codimension.
:::

:::{prf:theorem} The Fredholm operators form an open set
:label: thm-fredholm-open

Let $X$ and $Y$ be Banach spaces. The set of Fredholm operators is open in $B(X,Y)$, and
the index is locally constant on it: every Fredholm operator $T$ has a neighbourhood in
$B(X,Y)$ consisting of Fredholm operators of index $\operatorname{ind}T$.
:::

:::{prf:proof}
Let $N=\ker T$ and choose closed subspaces $V$ and $W$ with $X=N\oplus V$ and
$Y=TX\oplus W$ ({prf:ref}`prop-fredholm-closed-range`); $W$ is
finite-dimensional. The operator $\hat T\colon V\oplus_1W\to Y$,
$\hat T(v,w)=Tv+w$, is bounded and bijective, hence invertible
({prf:ref}`prop-direct-sums-banach` and {prf:ref}`cor-inverse-mapping`). Let
$\delta=(1+\|\hat T^{-1}\|)^{-1}>0$ and take $S\in B(X,Y)$ with
$\|S-T\|<\delta$. Define $\hat S(v,w)=Sv+w$. Then
$\|\hat S-\hat T\|\leq\|S-T\|$ and
$\|\hat T^{-1}\|\,\|\hat S-\hat T\|<1$, so $\hat S$ is invertible by
{prf:ref}`prop-neumann-series`. Hence $S$ is injective on $V$, $SV$ is closed, and
$Y=SV\oplus W$. So $\dim Y/SX\leq\dim Y/SV=\dim W$, and since $\ker S\cap V=\{0\}$ the
quotient map $X\to X/V$ is injective on $\ker S$, so $\dim\ker S\leq\dim X/V=\dim N$.
Thus $S$ is Fredholm.

For the index, the subspace $V+\ker S$ contains $V$, so it has finite codimension, and
$V\cap\ker S=\{0\}$; so there is a finite-dimensional $Z$ with $X=V\oplus\ker S\oplus Z$. Since $S$ is injective on $V\oplus
Z$, we get $SX=SV\oplus SZ$ with $\dim SZ=\dim Z$, and
$\dim Y/SX=\dim W-\dim Z$. Therefore
$$
\operatorname{ind}S=\dim\ker S-\dim W+\dim Z=\dim(X/V)-\dim W=\dim N-\dim(Y/TX)
=\operatorname{ind}T,
$$
using $\dim(\ker S\oplus Z)=\dim X/V=\dim N$.
:::

:::{prf:corollary} Homotopy invariance of the index
:label: cor-index-homotopy

Let $X$ and $Y$ be Banach spaces. The index is constant on each connected component of
the set of Fredholm operators in $B(X,Y)$. In particular, if $t\mapsto T_t$ is a
norm-continuous map from $[0,1]$ to $B(X,Y)$ and every $T_t$ is Fredholm, then
$\operatorname{ind}T_0=\operatorname{ind}T_1$.
:::

:::{prf:proof}
By {prf:ref}`thm-fredholm-open` the index is a continuous map from the set of
Fredholm operators to the discrete space $\mathbb{Z}$, so it is constant on connected
subsets; the image of $[0,1]$ under a continuous map is connected.
:::

:::{prf:proposition} Index of $\lambda I-K$
:label: prop-identity-minus-compact-index

Let $X$ be a Banach space, $K\in B(X)$ compact, and $\lambda\neq0$. Then $\lambda I-K$
is a Fredholm operator of index $0$. More generally, an operator between Hausdorff locally convex spaces is Fredholm
of index $0$ if and only if it differs from an isomorphism by a compact operator; this is not proved here.
:::

:::{prf:proof}
For $t\in[0,1]$ the operator $tK$ is compact, so $\lambda I-tK$ is Fredholm by
{prf:ref}`thm-riesz-compact`. The map $t\mapsto\lambda I-tK$ is norm-continuous, so
by {prf:ref}`cor-index-homotopy` the index of $\lambda I-K$ equals that of the
invertible operator $\lambda I$, which is $0$ by
{prf:ref}`prop-invertible-fredholm`. The statement also follows from the
equality $\dim\ker(\lambda I-K)=\dim X/(\lambda I-K)X$, which can be obtained from a
decomposition of $X$ into the kernel and the range of a power of $\lambda I-K$.
:::

:::{prf:theorem} Index of a product
:label: thm-index-product

Let $X$, $Y$, and $Z$ be Banach spaces, and let $T\in B(X,Y)$ and $S\in B(Y,Z)$ be
Fredholm operators. Then $ST$ is a Fredholm operator and
$\operatorname{ind}(ST)=\operatorname{ind}S+\operatorname{ind}T$.
:::

:::{prf:proof}
By {prf:ref}`thm-fredholm-characterisations` there are $T'$ and $S'$ with
$I_X-T'T$, $I_Y-TT'$, $I_Y-S'S$, and $I_Z-SS'$ of finite rank. Then
$I_X-T'S'ST=(I_X-T'T)+T'(I_Y-S'S)T$ and $I_Z-STT'S'=(I_Z-SS')+S(I_Y-TT')S'$ have
finite rank, so $ST$ is Fredholm by {prf:ref}`thm-fredholm-characterisations`.

For the index, let $R=TX$ and $N=\ker S$. Then $\ker ST=T^{-1}(N\cap R)$, so
$\dim\ker ST=\dim\ker T+\dim(N\cap R)$. The map $y\mapsto Sy$ induces a linear bijection
from $Y/(R+N)$ onto $SY/STX$, so
$\dim Z/STX=\dim Z/SY+\dim Y/(R+N)$. Moreover
$\dim N=\dim(N\cap R)+\dim(R+N)/R$ and
$\dim Y/R=\dim Y/(R+N)+\dim(R+N)/R$. Combining these identities,

$$
\begin{aligned}
\operatorname{ind}(ST)&=\dim\ker T+\dim(N\cap R)-\dim Z/SY-\dim Y/(R+N)\\
&=\dim\ker T+\dim N-\dim Z/SY-\dim Y/R
=\operatorname{ind}T+\operatorname{ind}S.
\end{aligned}
$$
:::

:::{prf:corollary} Compact perturbations
:label: cor-compact-perturbation

Let $X$ and $Y$ be Banach spaces, $T\in B(X,Y)$ a Fredholm operator, and $K\in B(X,Y)$
compact. Then $T+K$ is a Fredholm operator and $\operatorname{ind}(T+K)=\operatorname{ind}T$.
:::

:::{prf:proof}
By {prf:ref}`thm-fredholm-characterisations` there is $S\in B(Y,X)$ with $I_X-ST$
and $I_Y-TS$ compact. For $t\in[0,1]$,
$I_X-S(T+tK)=(I_X-ST)-tSK$ and $I_Y-(T+tK)S=(I_Y-TS)-tKS$ are compact by
{prf:ref}`prop-compact-operator-ideal` and {prf:ref}`prop-compact-operators`, so
$T+tK$ is Fredholm by {prf:ref}`thm-fredholm-characterisations`. The path
$t\mapsto T+tK$ is norm-continuous, and {prf:ref}`cor-index-homotopy` gives
$\operatorname{ind}(T+K)=\operatorname{ind}T$.
:::

% history

The operators are named after Fredholm, who studied integral equations of the second kind in
1903 {cite:p}`Fredholm1903`. F. Riesz treated such equations in 1916 through compact operators
{cite:p}`Riesz1916`, and there the index is zero ([](#sec-compact-operator-theory)). A non-zero
index appears in 1920 in a paper of Fritz Noether on singular integral equations. The
homogeneous equation and its transpose can have different numbers of independent solutions
there, and the difference is determined by a winding number {cite:p}`NoetherF1920`.

Nikolskii characterised in 1943 the Fredholm operators of index zero ({cite}`Nikolskii1943`;
Section 1 of {cite}`Atkinson1951`). In the same year Dieudonné proved that the index is constant
under perturbations of small norm {cite:p}`Dieudonne1943`, and the quotient by the compact
operators had been studied by Calkin in 1941 for Hilbert spaces {cite:p}`Calkin1941`. According
to Bourbaki the general notion took shape around 1950 in works of Atkinson
{cite:p}`Atkinson1951`, Gohberg {cite:p}`Gohberg1951`, Mikhlin {cite:p}`Mikhlin1947`, and Yood
{cite:p}`Yood1951` on compact perturbations (Historical note, pp. V.523–V.525 of
{cite}`Bourbaki2023Spectral`).

Atkinson's paper, submitted in 1948 and published in 1951, treats operators from a complex
Banach space to itself, called generalised Fredholm operators, with the index of this page. It
proves the equivalence of (1) and (2) in {prf:ref}`thm-fredholm-characterisations`, where (1)
asks that $TX$ be closed and that $\ker T$ and the annihilator of $TX$ in $X^*$ be
finite-dimensional. For these operators it also proves {prf:ref}`thm-fredholm-open` and
{prf:ref}`thm-index-product` and {prf:ref}`cor-index-homotopy` and
{prf:ref}`cor-compact-perturbation`.

The text follows Section 5.3 of the book of Davidson {cite:p}`Davidson2025`, where
{prf:ref}`thm-fredholm-characterisations` and {prf:ref}`cor-compact-perturbation` are stated for
$X=Y$, the index of a product is computed with chosen complements, and the shifts are an example
(Example 5.3.3(2) of {cite}`Davidson2025`). Brezis lists the main properties without proof; of
{prf:ref}`thm-fredholm-characterisations` the list has the implications from (1) to (2) and from
(4) to (1) (Comments on Chapter 6 of {cite}`Brezis2011`). Bourbaki works mostly with locally convex spaces, takes invertibility modulo operators of finite rank as the definition, and gives
the index the opposite sign (Chapter III, Section 3 of {cite}`Bourbaki2023Spectral`).

% formalisation-note

The formalisation links on this page point to Mathlib's Fredholm theory, including
`Basic.lean` (by Jon Bannon, Anatole Dedecker, Yongxi Lin, Patrick Massot, Oliver
Nash, and Filippo A. E. Nuccio) and `Open.lean` (by Anatole Dedecker) of the
directory `Mathlib/Analysis/Normed/Operator/Fredholm`, and, where Mathlib does not
state a result, to the files `ClosedRange.lean`, `CompactPerturbation.lean`,
`Calkin.lean`, and `ContinuousFamily.lean` (by the Tau Ceti contributors) of
the directory `TauCeti/Analysis/Fredholm` and `Index.lean` (by the Tau Ceti
contributors) of the directory `TauCeti/Topology/Algebra/Module/ContinuousLinearMap`
of Tau Ceti. The header of Mathlib's
`Basic.lean` attributes its treatment to Bourbaki's *Théories spectrales*. Mathlib's definition
additionally requires closed range, complemented kernel, and openness onto the range.
For real or complex Banach spaces these
follow from {prf:ref}`def-fredholm-operator`, {prf:ref}`prop-fredholm-closed-range`,
and the open mapping theorem; Tau Ceti proves that the two definitions agree there, and
the links to results stated with Mathlib's definition rest on this. For
{prf:ref}`thm-fredholm-characterisations`, Mathlib covers the finite-rank conditions and
Tau Ceti the compact-parametrix condition and its form in the quotient algebra. Tau Ceti
proves {prf:ref}`cor-index-homotopy` and {prf:ref}`cor-compact-perturbation` as stated,
{prf:ref}`prop-identity-minus-compact-index` for $\lambda=1$, and, for Banach spaces, that
an operator is Fredholm of index $0$ if and only if it differs from an invertible operator
by a compact one; Mathlib proves only that the Fredholm property survives perturbations of
finite rank. Two links, to Tau Ceti and to Mathlib, together cover
{prf:ref}`prop-fredholm-closed-range`. The algebraic index identity in
{prf:ref}`thm-index-product` is also linked to `LinearMap.index_comp` in
`Mathlib/Algebra/Module/LinearMap/Index.lean` (by Oliver Nash), whose hypotheses are
finite-dimensional kernels and cokernels.
