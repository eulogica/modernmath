(sec-compact-operator-theory)=
# Compact operators and the Fredholm alternative

A compact operator maps the unit ball onto a relatively compact set
({prf:ref}`def-compact-operator`). The compact operators are the operators that
behave most like matrices: for a compact operator $K$ on a Banach space and a scalar
$\lambda\neq0$, the equation $\lambda x-Kx=y$ has a unique solution for every $y$ as
soon as the homogeneous equation $\lambda x-Kx=0$ has only the solution $x=0$, as for a
square matrix. A diagonal operator $(x_n)\mapsto(d_nx_n)$ on $\ell^p$ with $d_n\to0$ is
compact, and its non-zero eigenvalues are the non-zero $d_n$.

This page contains the ideal property of the compact operators
({prf:ref}`prop-compact-operator-ideal`), the characterisation of the
finite-dimensional spaces as those whose identity is compact
({prf:ref}`prop-compact-identity`), the restriction of a compact operator to an
invariant subspace ({prf:ref}`prop-compact-restriction`), and the key lemma on
chains of subspaces ({prf:ref}`lem-key-lemma`). From these it proves that for
$\lambda\neq0$ the operator $\lambda I-K$ has a finite-dimensional kernel and a closed
range of finite codimension ({prf:ref}`thm-riesz-compact`), the Fredholm alternative
({prf:ref}`thm-fredholm-alternative`, {prf:ref}`prop-fredholm-alternative-converse`,
and {prf:ref}`cor-compact-bounded-below`), and the description of the spectrum of a
compact operator ({prf:ref}`thm-compact-operator-spectrum`). The theory continues
with the [Fredholm operators](#sec-fredholm-operators), of which $\lambda
I-K$ is the first example.

:::{prf:proposition} Compact operators form an ideal
:label: prop-compact-operator-ideal

Let $W$, $X$, $Y$, and $Z$ be Banach spaces, $K\in B(X,Y)$ compact, $R\in B(W,X)$, and
$S\in B(Y,Z)$. Then $SK$ and $KR$ are compact. Hence the compact operators on $X$ form a
norm-closed two-sided ideal of $B(X)$.
:::

:::{prf:proof}
The closure $C$ of $K(B_X)$ is compact, so $S(C)$ is compact and contains $SK(B_X)$.
The set $R(B_W)$ is contained in $\|R\|B_X$, so $KR(B_W)$ is contained in the compact
set $\|R\|C$. The last statement follows with {prf:ref}`prop-compact-operators`.
:::

:::{prf:proposition} Compactness of the identity
:label: prop-compact-identity

The identity of a Banach space $X$ is compact if and only if $X$ is finite-dimensional.
Consequently, if $X$ is infinite-dimensional, no compact operator on $X$ is invertible.
:::

:::{prf:proof}
The identity is compact if and only if the closed unit ball of $X$ is compact, which by
{prf:ref}`thm-riesz-compact-ball` happens exactly when $X$ is finite-dimensional. If
$K$ is compact and invertible, then $I=K^{-1}K$ is compact by
{prf:ref}`prop-compact-operator-ideal`, so $X$ is finite-dimensional.
:::

:::{prf:proposition} Restriction to an invariant subspace
:label: prop-compact-restriction

Let $X$ be a Banach space, $K\in B(X)$ compact, and $V$ a closed subspace of $X$ with
$K(V)\subseteq V$. Then the restriction of $K$ to $V$ is a compact operator on $V$.
:::

:::{prf:proof}
The unit ball of $V$ is $B_X\cap V$, and its image lies in $K(B_X)\cap V$. The closure
of this set is a closed subset of the compact closure of $K(B_X)$, and it lies in $V$
since $V$ is closed; so it is compact.
:::

:::{prf:lemma} Key lemma
:label: lem-key-lemma

Let $X$ be a Banach space and $K\in B(X)$ compact. Suppose that there are closed
subspaces $V_0\subsetneq V_1\subsetneq V_2\subsetneq\cdots$ of $X$ and scalars
$\alpha_i$ with $(\alpha_iI-K)V_i\subseteq V_{i-1}$ for $i\geq1$. Then
$\lim_{i\to\infty}\alpha_i=0$.
:::

:::{prf:proof}
By {prf:ref}`lem-riesz-lemma` there are unit vectors $x_i\in V_i$ with
$\operatorname{dist}(x_i,V_{i-1})\geq\frac12$ for $i\geq1$. Write $Kx_i=\alpha_ix_i+y_i$
with $y_i=Kx_i-\alpha_ix_i\in V_{i-1}$. If the $\alpha_i$ do not tend to $0$, there are
$\delta>0$ and $i_1<i_2<\cdots$ with $|\alpha_{i_n}|\geq\delta$. For $m<n$ the vector
$y_{i_n}-Kx_{i_m}$ lies in $V_{i_n-1}$, since $V_{i_m}\subseteq V_{i_n-1}$ is mapped into
itself by $K=\alpha_{i_m}I-(\alpha_{i_m}I-K)$, and so
$$
\|Kx_{i_n}-Kx_{i_m}\|=\|\alpha_{i_n}x_{i_n}+(y_{i_n}-Kx_{i_m})\|
\geq|\alpha_{i_n}|\operatorname{dist}(x_{i_n},V_{i_n-1})\geq\frac\delta2.
$$
Then $(Kx_{i_n})$ has no convergent subsequence, while $K(B_X)$ has compact closure; a
contradiction.
:::

:::{prf:theorem} Kernel and range of $\lambda I-K$
:label: thm-riesz-compact

Let $X$ be a Banach space, $K\in B(X)$ compact, and $\lambda\neq0$. Then
$\ker(\lambda I-K)$ is finite-dimensional, and the range of $\lambda I-K$ is closed and
has finite codimension.
:::

:::{prf:proof}
Replacing $K$ by $\lambda^{-1}K$ we may assume $\lambda=1$. The closed unit ball of
$N=\ker(I-K)$ equals its image under $K$, so it lies in the compact closure of $K(B_X)$
and is compact; by {prf:ref}`thm-riesz-compact-ball`, $N$ is finite-dimensional. By
{prf:ref}`prop-finite-complemented` there is a closed subspace $V$ with
$X=N\oplus V$; then $I-K$ is injective on $V$ and maps $V$ onto the range $R$ of $I-K$.
The restriction of $I-K$ to $V$ is bounded below: otherwise there are unit vectors
$v_n\in V$ with $(I-K)v_n\to0$, a subsequence with $Kv_{n_i}\to y$, and then
$v_{n_i}\to y$, so that $y\in V\cap N$ and $\|y\|=1$, which is absurd. By
{prf:ref}`prop-closed-range-bounded-below`, applied to the Banach space $V$, the
range $R$ is closed. Suppose that $X/R$ is infinite-dimensional, and choose $x_1,x_2,\dots$
in $X$ whose classes in $X/R$ are linearly independent. The subspaces
$R_n=R+\operatorname{span}\{x_1,\dots,x_n\}$ are closed, being the preimages of the
finite-dimensional, hence closed, subspaces $R_n/R$ of $X/R$
({prf:ref}`thm-finite-dimensional-norms` and {prf:ref}`prop-quotient-space`),
and $R=R_0\subsetneq R_1\subsetneq\cdots$ with $(I-K)R_n\subseteq R\subseteq R_{n-1}$. By
{prf:ref}`lem-key-lemma`, applied with $\alpha_n=1$, this is impossible. So $R$ has
finite codimension.
:::

:::{prf:theorem} Fredholm alternative
:label: thm-fredholm-alternative

Let $X$ be a Banach space, $K\in B(X)$ compact, and $\lambda\neq0$. If $\lambda I-K$ is
injective, then it is invertible. That is, either $\lambda$ is an eigenvalue of $K$, or
$\lambda$ lies in the resolvent set of $K$.
:::

:::{prf:proof}
Replacing $K$ by $\lambda^{-1}K$ we may assume $\lambda=1$; let $A=I-K$ be injective, and
suppose that $E_1=A(X)$ is not $X$. Put $E_n=A^n(X)$. We show by induction that every
$E_n$ is closed and $K(E_n)\subseteq E_n$. The range $E_1$ is closed by
{prf:ref}`thm-riesz-compact`, and $K$ commutes with $A$. If $E_n$ is closed and
invariant, the restriction of $K$ to $E_n$ is compact
({prf:ref}`prop-compact-restriction`), so {prf:ref}`thm-riesz-compact`, applied
in the Banach space $E_n$, shows that $E_{n+1}=A(E_n)$ is closed, and it is invariant.
Since $A$ is injective and $E_1\neq X$, we have $E_{n+1}=A(E_n)\neq A(E_{n-1})=E_n$, so
$E_1\supsetneq E_2\supsetneq\cdots$. By {prf:ref}`lem-riesz-lemma` there are unit
vectors $u_n\in E_n$ with $\operatorname{dist}(u_n,E_{n+1})\geq\frac12$. For $n>m$,
$$
Ku_m-Ku_n=u_m-\big(Au_m-Au_n+u_n\big),
$$
and $Au_m-Au_n+u_n\in E_{m+1}$; so $\|Ku_m-Ku_n\|\geq\frac12$, which contradicts the
compactness of $K$. Hence $A$ is surjective, and invertible by
{prf:ref}`prop-invertibility-criteria`.
:::

:::{prf:proposition} Surjective $\lambda I-K$ is injective
:label: prop-fredholm-alternative-converse

Let $X$ be a Banach space, $K\in B(X)$ compact, and $\lambda\neq0$. If $\lambda I-K$ is
surjective, then it is injective, hence invertible. So $\lambda I-K$ is injective if and
only if it is surjective.
:::

:::{prf:proof}
Let $A=\lambda I-K$ be surjective and suppose that $\ker A\neq\{0\}$. The kernels
$N_n=\ker A^n$ are closed, $N_0=\{0\}$, and $AN_n\subseteq N_{n-1}$. Choose $x_1\neq0$
in $N_1$ and, using surjectivity, $x_{n+1}$ with $Ax_{n+1}=x_n$. Then
$A^nx_n=A^{n-1}x_{n-1}=\dots=Ax_1=0$ while $A^{n-1}x_n=x_1\neq0$, so
$x_n\in N_n\setminus N_{n-1}$ and $N_0\subsetneq N_1\subsetneq\cdots$. By
{prf:ref}`lem-key-lemma`, applied with $\alpha_n=\lambda$, we get $\lambda=0$; a
contradiction. So $A$ is injective, and invertible by
{prf:ref}`thm-fredholm-alternative`. The statement can also be deduced
from the case of injective operators by duality.
:::

:::{prf:corollary}
:label: cor-compact-bounded-below

Let $X$ be a Banach space, $K\in B(X)$ compact, and $\lambda\neq0$ a scalar that is not
an eigenvalue of $K$. Then $\lambda I-K$ is bounded below.
:::

:::{prf:proof}
By {prf:ref}`thm-fredholm-alternative` the operator $\lambda I-K$ is invertible, and
invertible operators are bounded below by {prf:ref}`prop-invertibility-criteria`.
:::

:::{prf:theorem} Spectrum of a compact operator
:label: thm-compact-operator-spectrum

Let $X$ be an infinite-dimensional Banach space and $K\in B(X)$ compact. Then

1. $0\in\sigma(K)$;
1. $\sigma(K)\setminus\{0\}=\sigma_p(K)\setminus\{0\}$: every non-zero point of the
   spectrum is an eigenvalue;
1. for every $r>0$ the set $\{\lambda\in\sigma(K):|\lambda|\geq r\}$ is finite, so
   $\sigma(K)\setminus\{0\}$ is either finite or the set of terms of a sequence
   converging to $0$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-compact-identity`, $K=K-0I$ is not invertible. (2) If
$\lambda$ is an eigenvalue, $\lambda I-K$ is not injective, hence not invertible; if
$\lambda\neq0$ is not an eigenvalue, $\lambda$ lies in the resolvent set by
{prf:ref}`thm-fredholm-alternative`. (3) Suppose that there are infinitely many
distinct $\lambda_1,\lambda_2,\dots$ in $\sigma(K)$ with $|\lambda_n|\geq r$. By (2) they
are eigenvalues; choose eigenvectors $e_n$ with $Ke_n=\lambda_ne_n$. The vectors
$e_1,\dots,e_n$ are linearly independent: if $e_{n+1}=\sum_{i\leq n}a_ie_i$ with
$e_1,\dots,e_n$ independent, applying $K-\lambda_{n+1}I$ gives
$\sum_{i\leq n}a_i(\lambda_i-\lambda_{n+1})e_i=0$, so all $a_i=0$ and $e_{n+1}=0$, which
is absurd. The subspaces $V_n=\operatorname{span}\{e_1,\dots,e_n\}$ are closed
({prf:ref}`thm-finite-dimensional-norms`), $V_0=\{0\}\subsetneq V_1\subsetneq\cdots$,
and $(\lambda_nI-K)V_n\subseteq V_{n-1}$. {prf:ref}`lem-key-lemma` gives
$\lambda_n\to0$, which contradicts $|\lambda_n|\geq r$. So each set
$F_m=\{\lambda\in\sigma(K):|\lambda|\geq1/m\}$ is finite, and
$\sigma(K)\setminus\{0\}=\bigcup_{m\geq1}F_m$. If this union is infinite, enumerate it
without repetitions as $(\mu_n)$. For every $\varepsilon>0$, only finitely many of the
$\mu_n$ have modulus at least $\varepsilon$, so $\mu_n\to0$.
:::

For self-adjoint operators on a Hilbert space more is true: if $K$ is compact and self-adjoint,
then the space has an orthonormal basis that consists of eigenvectors of $K$
({prf:ref}`cor-compact-self-adjoint-diagonalisation`). This form of the spectral
theorem, and the singular values of compact operators between Hilbert spaces, are the subject of
[](#sec-approximation-numbers).

% history

Fredholm proved the alternative in 1903 for integral equations, by means of infinite
determinants {cite:p}`Fredholm1903`. In 1906 Hilbert singled out, among the bounded quadratic
forms in infinitely many variables, those called completely continuous, which include the forms
that come from Fredholm's equation {cite:p}`Hilbert1906`. Riesz described in 1913 the spectrum
of the corresponding operators on the space of square-summable sequences: it consists of $0$ and
of eigenvalues of finite multiplicity, which form a finite set or a sequence tending to $0$ (p.
146 of {cite}`Riesz1913`; Historical note, pp. V.518–V.521 of {cite}`Bourbaki2023Spectral`).

The theory of this page comes from a paper of Riesz of 1916 {cite:p}`Riesz1916`. It is written
for the space of continuous functions on an interval, before the notion of a Banach space, with
the remark that the method applies more generally. An operator is completely continuous there if
it takes bounded sequences to sequences with convergent subsequences. Riesz proved that the
kernel of $I-K$ is finite-dimensional and that its range is closed and of finite codimension,
studied the kernels and ranges of the powers of $I-K$, and obtained the alternative and the
spectrum from them. Riesz also observed that the operators form a two-sided ideal (Historical
note, pp. V.521–V.524 of {cite}`Bourbaki2023Spectral`). The relation with the adjoint operator
was added by Hildebrandt in 1928 {cite:p}`Hildebrandt1928` and Schauder in 1930
{cite:p}`Schauder1930Compact`. The word compact replaced completely continuous only in the
second half of the century (Historical note, pp. V.522–V.523 of {cite}`Bourbaki2023Spectral`).

The text combines Chapter 5 of the book of Davidson {cite:p}`Davidson2025`, from which it takes
the key lemma, and Chapter 6 of the book of Brezis {cite:p}`Brezis2011`, which it follows for
the alternative and the spectrum. Brezis proves {prf:ref}`prop-fredholm-alternative-converse` by
duality. The diagonal operators of the introduction are examples in both books (Examples 4.3.9
and 5.1.3 of {cite}`Davidson2025`; Section 6.3, Remark 7 of {cite}`Brezis2011`).

% formalisation-note

The formalisation links on this page point to the Mathlib files
`Basic.lean` (by Anatole Dedecker), `FiniteDimension.lean` (by Anatole
Dedecker, Bhavik Mehta, and Thomas Browning), and `FredholmAlternative.lean` (by
Bhavik Mehta) of the directory `Mathlib/Analysis/Normed/Operator/Compact`, and to
the files `RieszTheory.lean` and `Spectrum.lean` (by the Tau Ceti
contributors) of the directory `TauCeti/Analysis/Normed/Operator/Compact` of Tau
Ceti. Tau Ceti proves {prf:ref}`thm-riesz-compact` for $\lambda=1$, the first and
third parts of {prf:ref}`thm-compact-operator-spectrum`, and the case of the key lemma
({prf:ref}`lem-key-lemma`) in which the scalars are bounded away from $0$, where it says
that no such chain of subspaces exists. It also proves, for $\lambda=1$, that $\lambda I-K$
is invertible if it is injective and that it is a Fredholm operator of index $0$, from which
{prf:ref}`prop-fredholm-alternative-converse` follows. Mathlib proves the Fredholm
alternative for complete normed spaces over every non-trivially normed field, without
requiring the field itself to be complete. Its source credits an argument of Tao that does
not go through {prf:ref}`thm-riesz-compact`.
