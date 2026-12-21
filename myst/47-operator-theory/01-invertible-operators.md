(sec-invertible-operators)=
# Invertible operators and one-sided inverses

An operator between Banach spaces is invertible when it has a bounded inverse, and by
the inverse mapping theorem this happens exactly when it is bijective. On an
infinite-dimensional space an operator can have an inverse on one side only: the
unilateral shift $S(x_1,x_2,\dots)=(0,x_1,x_2,\dots)$ on $\ell^p$, $1\leq p<\infty$, is an
isometry, and the backward shift $T(x_1,x_2,\dots)=(x_2,x_3,\dots)$ satisfies $TS=I$,
while neither $S$ nor $T$ is invertible (Examples 4.3.2(2) and (3) of {cite}`Davidson2025`).

This entry contains the definition of invertible and bounded below operators
({prf:ref}`def-invertible-operator`); the criteria for invertibility
({prf:ref}`prop-invertibility-criteria`) and the description of the injective
operators with closed range as those bounded below
({prf:ref}`prop-closed-range-bounded-below`); the Neumann series and the
perturbation of invertible operators ({prf:ref}`prop-neumann-series`), with the
consequence that the invertible operators form an open set on which inversion is
continuous ({prf:ref}`prop-invertible-operators-open`); left and right inverses
({prf:ref}`def-one-sided-inverse` and {prf:ref}`prop-one-sided-inverses`),
with the criteria for their existence by complemented subspaces
({prf:ref}`thm-right-inverse-complemented-kernel`
and {prf:ref}`thm-left-inverse-complemented-range`); and the spectrum of an operator, with
its compactness ({prf:ref}`def-operator-spectrum` and
{prf:ref}`prop-operator-spectrum-compact`). The spectrum of an operator on a
complex Banach space is its spectrum as an element of the Banach algebra $B(X)$ (compare
{prf:ref}`def-spectrum`); here it is defined over $\mathbb{R}$ as well, as the
spectral theory of compact operators ([](#sec-compact-operator-theory)) needs
it over both fields.

:::{prf:definition} Invertible and bounded below operators
:label: def-invertible-operator

Let $X$ and $Y$ be Banach spaces. An operator $T\in B(X,Y)$ is *invertible* if
there is $S\in B(Y,X)$ with $ST=I_X$ and $TS=I_Y$, where $I_X$ is the identity of $X$;
then $S$ is unique, it is the *inverse* $T^{-1}$ of $T$, and $T$ is an isomorphism
in the sense of {prf:ref}`def-equivalent-norms`. The invertible operators in
$B(X)$ form a group under composition, written $B(X)^{-1}$. An operator $T\in B(X,Y)$ is
*bounded below* if there is $\varepsilon>0$ with $\|Tx\|\geq\varepsilon\|x\|$ for
all $x\in X$ (Definition 4.3.1 of {cite}`Davidson2025`).
:::

:::{prf:proposition} Invertibility criteria
:label: prop-invertibility-criteria

Let $X$ and $Y$ be Banach spaces and $T\in B(X,Y)$. The following are equivalent:

1. $T$ is invertible;
1. $T$ is injective and surjective;
1. $T$ is bounded below and has dense range.

An invertible operator $T$ satisfies
$\|Tx\|\geq(1+\|T^{-1}\|)^{-1}\|x\|$ for all $x\in X$.
If $X\neq\{0\}$, then $\|T^{-1}\|>0$ and the sharper bound
$\|Tx\|\geq\|T^{-1}\|^{-1}\|x\|$ holds. Every operator that is bounded below is injective
(Proposition 4.3.3 of {cite}`Davidson2025`).
:::

:::{prf:proof}
If $T$ is invertible, it is bijective, and (2) implies (1) by
{prf:ref}`cor-inverse-mapping`(1). If $T$ is invertible, then
$\|x\|=\|T^{-1}Tx\|\leq\|T^{-1}\|\,\|Tx\|\leq(1+\|T^{-1}\|)\|Tx\|$,
so the stated positive lower bound holds, including when $X=Y=\{0\}$, and the range is
$Y$. If $X\neq\{0\}$, then $T^{-1}\neq0$, so $\|T^{-1}\|>0$ and division by this
norm gives the sharper bound. If $\|Tx\|\geq\varepsilon\|x\|$ for all $x$, then $Tx=0$ forces $x=0$, so $T$ is
injective. Suppose that $T$ is bounded below, with $\varepsilon$, and has dense range,
and let $y\in Y$. Choose $x_n\in X$ with $Tx_n\to y$. Then
$\|x_m-x_n\|\leq\varepsilon^{-1}\|Tx_m-Tx_n\|$, so $(x_n)$ is a Cauchy sequence; its
limit $x$ satisfies $Tx=y$. So $T$ is surjective, and (3) implies (2)
(proof of Proposition 4.3.3 of {cite}`Davidson2025`).
:::

:::{prf:proposition} Closed range and bounded below operators
:label: prop-closed-range-bounded-below

Let $X$ and $Y$ be Banach spaces and let $T\in B(X,Y)$ be injective. Then the range of
$T$ is closed if and only if $T$ is bounded below.
:::

:::{prf:proof}
If the range $TX$ is closed, it is a Banach space, and $T$ is a bounded bijection of $X$
onto $TX$; by {prf:ref}`prop-invertibility-criteria` it is invertible as an
operator from $X$ to $TX$, so it is bounded below. Conversely, if
$\|Tx\|\geq\varepsilon\|x\|$ for all $x$ and $Tx_n\to y$, then $(x_n)$ is a Cauchy
sequence, and its limit $x$ satisfies $Tx=y$; so $TX$ is closed
(proof of Proposition 4.3.3 of {cite}`Davidson2025`).
:::

:::{prf:proposition} Neumann series
:label: prop-neumann-series

Let $X$ be a Banach space and $A\in B(X)$ with $\|A\|<1$. Then $I-A$ is invertible,
$$
(I-A)^{-1}=\sum_{n\geq0}A^n,
\qquad
\|(I-A)^{-1}\|\leq\frac1{1-\|A\|}.
$$
If $Y$ is a Banach space, $T\in B(X,Y)$ is invertible and $S\in B(X,Y)$ satisfies
$\|T^{-1}\|\,\|S-T\|<1$, then $S$ is invertible
(Proposition 4.3.5 and its proof of {cite}`Davidson2025`). Davidson states the second assertion
for $Y=X$.
:::

:::{prf:proof}
For operators $A$ and $B$ on $X$ we have $\|ABx\|\leq\|A\|\,\|Bx\|\leq\|A\|\,\|B\|\,\|x\|$,
so $\|AB\|\leq\|A\|\,\|B\|$ and $\|A^n\|\leq\|A\|^n$. Hence the series
$\sum_nA^n$ converges absolutely in $B(X)$, which is complete by
{prf:ref}`prop-operator-space-complete`, and its sum $R$ has norm at most
$\sum_n\|A\|^n=(1-\|A\|)^{-1}$. Since
$(I-A)\sum_{n=0}^NA^n=\sum_{n=0}^NA^n(I-A)=I-A^{N+1}$ and $A^{N+1}\to0$, we get
$(I-A)R=R(I-A)=I$. For the second statement write $S=T(I-T^{-1}(T-S))$; here
$\|T^{-1}(T-S)\|\leq\|T^{-1}\|\,\|T-S\|<1$, so $I-T^{-1}(T-S)$ is invertible in
$B(X)$, and $S$ is invertible with inverse $(I-T^{-1}(T-S))^{-1}T^{-1}$
(proof of Proposition 4.3.5 of {cite}`Davidson2025`).
:::

:::{prf:proposition} Invertible operators form an open set
:label: prop-invertible-operators-open

Let $X$ and $Y$ be Banach spaces. The invertible operators form an open subset of
$B(X,Y)$, and the map $T\mapsto T^{-1}$ is continuous on $B(X)^{-1}$
(Propositions 4.3.5 and 4.3.7 of {cite}`Davidson2025`). Davidson states the first assertion for
$Y=X$.
:::

:::{prf:proof}
The first statement follows from {prf:ref}`prop-neumann-series`, which shows that
the open ball of positive radius $(1+\|T^{-1}\|)^{-1}$ about an invertible $T$
consists of invertible operators: throughout this ball,
$\|T^{-1}\|\,\|S-T\|<1$. If $A_k\to0$ in $B(X)$, then for $\|A_k\|<1$
$$
\|I-(I-A_k)^{-1}\|=\Big\|\sum_{n\geq1}A_k^n\Big\|\leq\frac{\|A_k\|}{1-\|A_k\|}\to0,
$$
so inversion is continuous at $I$. If $T$ is invertible and $S_k\to T$, then $S_k$ is
invertible for all sufficiently large $k$ by the first assertion, and
$T^{-1}S_k\to I$, hence $S_k^{-1}T=(T^{-1}S_k)^{-1}\to I$ and
$S_k^{-1}=(S_k^{-1}T)T^{-1}\to T^{-1}$ (proof of Proposition 4.3.7 of {cite}`Davidson2025`).
:::

:::{prf:definition} Left and right inverses
:label: def-one-sided-inverse

Let $X$ and $Y$ be Banach spaces and $T\in B(X,Y)$. A *left inverse* of $T$ is an
operator $S\in B(Y,X)$ with $ST=I_X$, and a *right inverse* of $T$ is an operator
$S\in B(Y,X)$ with $TS=I_Y$ (Section 2.4, Definition of {cite}`Brezis2011`).
:::

:::{prf:proposition} Properties of one-sided inverses
:label: prop-one-sided-inverses

Let $X$, $Y$ and $Z$ be Banach spaces, $T\in B(X,Y)$ and $T'\in B(Y,Z)$.

1. If $T$ has a left inverse $S$, then $\|x\|\leq\|S\|\,\|Tx\|$ for all $x\in X$, so
   $T$ is injective, and the range of $T$ is closed. If $T$ has a right inverse, then
   $T$ is surjective.
1. If $T$ is invertible, then $T^{-1}$ is a left and a right inverse of $T$.
1. If $T$ and $T'$ have left inverses, so does $T'T$; if they have right inverses, so
   does $T'T$.
1. If $T'T$ has a left inverse, so does $T$; if $T'T$ has a right inverse, so does
   $T'$.
1. If $Y$ is finite-dimensional, then $T$ has a left inverse if it is injective, and a
   right inverse if it is surjective.

:::

:::{prf:proof}
(1) From $x=STx$ we get $\|x\|\leq\|S\|\,\|Tx\|$. The range of $T$ is the kernel of the
bounded operator $TS-I_Y$: if $y=Tx$ then $TSy=TSTx=Tx=y$, and if $TSy=y$ then $y$ lies
in the range of $T$. Hence it is closed. If $TS=I_Y$, every $y=T(Sy)$ lies in the range
of $T$. (2) is the definition of the inverse. (3) If $ST=I_X$ and $S'T'=I_Y$, then
$(SS')(T'T)=I_X$; if $TS=I_Y$ and $T'S'=I_Z$, then $(T'T)(SS')=I_Z$. (4) If
$R(T'T)=I_X$, then $RT'$ is a left inverse of $T$; if $(T'T)R=I_Z$, then $TR$ is a right
inverse of $T'$. (5) If $T$ is injective, then $X$ is finite-dimensional as well, and
there is a linear map $S\colon Y\to X$ with $ST=I_X$, obtained by inverting $T$ on its
range and extending linearly; if $T$ is surjective, choose $Sy_i\in T^{-1}(y_i)$ on a
basis $(y_i)$ of $Y$ and extend linearly, so that $TS=I_Y$. In both cases $S$ is a
linear map defined on the finite-dimensional space $Y$; it is bounded, because by
{prf:ref}`thm-finite-dimensional-norms` the norm of $Y$ is equivalent to the norm
$\sum_i|a_i|$ of the coefficients in the basis, and
$\|S\sum_ia_iy_i\|\leq\big(\sum_i\|Sy_i\|\big)\sum_i|a_i|$, with empty sums equal to $0$.
:::

:::{prf:theorem} Right inverses and complemented kernels
:label: thm-right-inverse-complemented-kernel

Let $X$ and $Y$ be Banach spaces and let $T\in B(X,Y)$ be surjective. Then $T$ has a
right inverse if and only if $\ker T$ is complemented in $X$
(Theorem 2.12 of {cite}`Brezis2011`).
:::

:::{prf:proof}
If $TS=I_Y$, then $P=ST$ is a bounded idempotent: $P^2=S(TS)T=P$. Its kernel is
$\ker T$, since $Tx=TSTx=TPx$, and its range is the range of $S$, since $S=STS=PS$. So
the range of $S$ is a complement of $\ker T$
({prf:ref}`prop-complemented-projections`). Conversely, let $L$ be a complement
of $\ker T$. Then $T$ restricts to a bounded bijection of the Banach space $L$ onto $Y$:
it is injective on $L$ because $L\cap\ker T=\{0\}$, and surjective because every $x\in X$
is the sum of an element of $L$ and an element of $\ker T$. By
{prf:ref}`cor-inverse-mapping`(1) its inverse $S\colon Y\to L\subseteq X$ is
bounded, and $TS=I_Y$ (proof of Theorem 2.12 of {cite}`Brezis2011`).
:::

:::{prf:theorem} Left inverses and complemented ranges
:label: thm-left-inverse-complemented-range

Let $X$ and $Y$ be Banach spaces and let $T\in B(X,Y)$ be injective. Then $T$ has a
left inverse if and only if the range of $T$ is closed and complemented in $Y$
(Theorem 2.13 of {cite}`Brezis2011`).
:::

:::{prf:proof}
If $ST=I_X$, the range of $T$ is closed by {prf:ref}`prop-one-sided-inverses`(1),
and $TS$ is a bounded idempotent with range $TX$: $(TS)^2=T(ST)S=TS$ and $TSTx=Tx$. So
$TX$ is complemented, by $\ker S=\ker TS$
({prf:ref}`prop-complemented-projections`). Conversely, let $P$ be a bounded
idempotent on $Y$ with range $TX$ ({prf:ref}`prop-complemented-projections`).
Since $TX$ is closed, $T$ is a bounded bijection of $X$ onto the Banach space $TX$, with
bounded inverse $R$ by {prf:ref}`cor-inverse-mapping`(1). Then $S=RP$ satisfies
$STx=RTx=x$ (proof of Theorem 2.13 of {cite}`Brezis2011`).
:::

:::{prf:definition} Spectrum and eigenvalues of an operator
:label: def-operator-spectrum

Let $X$ be a Banach space over $\mathbb{F}$ and $T\in B(X)$. The *resolvent set*
of $T$ is $\rho(T)=\{\lambda\in\mathbb{F}:\lambda I-T\text{ is invertible}\}$, and the
*spectrum* of $T$ is $\sigma(T)=\mathbb{F}\setminus\rho(T)$. A scalar $\lambda$ is
an *eigenvalue* of $T$ if $\ker(\lambda I-T)\neq\{0\}$; the non-zero elements of
$\ker(\lambda I-T)$ are the corresponding *eigenvectors*, and the set
$\sigma_p(T)$ of eigenvalues is the *point spectrum* of $T$
(Definition 4.3.4 of {cite}`Davidson2025`; Section 6.3, Definition of {cite}`Brezis2011`).
Davidson defines these notions for complex Banach spaces, and Brezis for real ones.
:::

:::{prf:proposition} The spectrum is compact
:label: prop-operator-spectrum-compact

Let $X$ be a Banach space and $T\in B(X)$. The spectrum $\sigma(T)$ is a closed subset
of $\{\lambda\in\mathbb{F}:|\lambda|\leq\|T\|\}$, hence compact
(Proposition 4.3.6 of {cite}`Davidson2025`; Proposition 6.7 of {cite}`Brezis2011`).
:::

:::{prf:proof}
If $|\lambda|>\|T\|$, then $\lambda I-T=\lambda(I-\lambda^{-1}T)$ with
$\|\lambda^{-1}T\|<1$, so it is invertible by {prf:ref}`prop-neumann-series`. The
map $\lambda\mapsto\lambda I-T$ from $\mathbb{F}$ to $B(X)$ is continuous, and $\rho(T)$
is the preimage under it of the open set $B(X)^{-1}$
({prf:ref}`prop-invertible-operators-open`); so $\rho(T)$ is open and
$\sigma(T)$ is closed. A closed bounded subset of $\mathbb{F}$ is compact
(proof of Proposition 4.3.6 of {cite}`Davidson2025`).
:::

% formalisation-note

The formalisation links in this entry point to Mathlib, including the files
`ContinuousInverse.lean` (by Michael Rothgang) of the directory
`Mathlib/Analysis/Normed/Module`, `Complement.lean` (by Anatole Dedecker and
Sharvil Kesarwani) of the directory `Mathlib/Topology/Algebra/Module`,
`Banach.lean` (by Sébastien Gouëzel) and
`BoundedLinearMaps.lean` (by Patrick Massot and Johannes Hölzl) of the directory
`Mathlib/Analysis/Normed/Operator`, `Units.lean` (by Heather Macbeth) of
the directory `Mathlib/Analysis/Normed/Ring`, and `Spectrum.lean` (by
Jireh Loreaux) of the directory `Mathlib/Analysis/Normed/Algebra`. Of the
invertibility criteria of {prf:ref}`prop-invertibility-criteria` the links cover
only the implication from (2) to (1), and of the criterion for right inverses of
{prf:ref}`thm-right-inverse-complemented-kernel` only the implication from a right
inverse to a complemented kernel. They do not cover the full perturbation assertion of
{prf:ref}`prop-neumann-series` for operators between different spaces. The linked perturbation declaration concerns
endomorphisms and has a reciprocal-radius hypothesis; the product condition in the
proposition also covers the zero space.
