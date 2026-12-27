(sec-schur-complements)=
# Block matrices and Schur complements

A large matrix can be divided into blocks, and the rules of matrix multiplication hold for the blocks as they do for the entries. If the
block in the upper left corner is invertible, block elimination leaves a smaller matrix in the lower right corner, the Schur complement.
It takes the place of the number $d-ca^{-1}b$, which decides whether a $2\times2$ matrix with the rows $(a,b)$ and $(c,d)$, $a\neq0$, is
invertible. The determinant, the inverse, and the rank of the large matrix can be computed from the block and its Schur complement. Since
a block matrix has two Schur complements in general, such computations can be done in two ways, and the comparison gives formulas for the
inverse of a matrix after a change of small rank. For example, the matrix in $M_n(\mathbb{Q})$ with the entries $2$ on the diagonal and
$1$ elsewhere has the inverse with the entries $n/(n+1)$ on the diagonal and $-1/(n+1)$ elsewhere.

This page contains the Schur complement ({prf:ref}`def-schur-complement`) and the factorisation of a block matrix
({prf:ref}`thm-block-factorisation`); the consequences for the determinant ({prf:ref}`thm-schur-determinant-formula` and
{prf:ref}`prop-determinant-of-commuting-blocks`), for the inverse ({prf:ref}`thm-inverse-of-a-block-matrix`), and for the rank
({prf:ref}`prop-rank-and-schur-complements`); the determinant and the inverse of $A+UV$
({prf:ref}`thm-matrix-determinant-lemma`, {prf:ref}`thm-woodbury-identity`, and {prf:ref}`cor-sherman-morrison-formula`); and
block triangular matrices ({prf:ref}`def-block-triangular-matrix` and {prf:ref}`prop-block-triangular-matrices`).

**Conventions.** On this page $R$ is a commutative ring with unit element and $K$ is a field. The notation for matrices is that of
the page Determinants ([](#sec-determinants)). A block matrix is written with its blocks as entries. All matrices are assumed to
have sizes for which the expressions are defined.

(sec-schur-complement-factorisation)=
## The Schur complement

:::{prf:definition} Schur complement
:label: def-schur-complement

Let $M$ be the block matrix

$$
M=\begin{pmatrix}A&B\\C&D\end{pmatrix}
$$

with $A\in M_m(R)$, $B\in M_{m,q}(R)$, $C\in M_{p,m}(R)$, and $D\in M_{p,q}(R)$. If $A$ is invertible, then the *Schur complement* of
$A$ in $M$ is the matrix

$$
M/A=D-CA^{-1}B\in M_{p,q}(R).
$$

If $p=q$ and $D$ is invertible, then the Schur complement of $D$ in $M$ is the matrix $M/D=A-BD^{-1}C\in M_m(R)$.
:::

:::{prf:theorem} Factorisation of a block matrix
:label: thm-block-factorisation

Let $M$ be a block matrix as in {prf:ref}`def-schur-complement`. If $A$ is invertible, then

$$
M=\begin{pmatrix}1_m&0\\CA^{-1}&1_p\end{pmatrix}\begin{pmatrix}A&0\\0&M/A\end{pmatrix}\begin{pmatrix}1_m&A^{-1}B\\0&1_q\end{pmatrix}.
$$

If $p=q$ and $D$ is invertible, then

$$
M=\begin{pmatrix}1_m&BD^{-1}\\0&1_p\end{pmatrix}\begin{pmatrix}M/D&0\\0&D\end{pmatrix}\begin{pmatrix}1_m&0\\D^{-1}C&1_p\end{pmatrix}.
$$
:::

:::{prf:proof}
The product of the first two matrices of the first formula has the rows of blocks $(A,0)$ and $(C,M/A)$. If we multiply by the third
matrix, we get the blocks $A$, $B$, $C$, and $CA^{-1}B+M/A=D$. The second formula is proved in the same way.
:::

:::{prf:theorem} Schur's determinant formula
:label: thm-schur-determinant-formula

Let $M$ be a block matrix as in {prf:ref}`def-schur-complement` with $p=q$. If $A$ is invertible, then $\det M=\det(A)\det(M/A)$. If
$D$ is invertible, then $\det M=\det(D)\det(M/D)$.
:::

:::{prf:proof}
By {prf:ref}`prop-determinant-rules`(3) and (4) the outer factors in {prf:ref}`thm-block-factorisation` have the determinant
$1$, and the determinant of the factor in the middle is the product of the determinants of its two blocks. So the formulas follow from
{prf:ref}`thm-determinant-product`.
:::

In general the determinant of $M$ is not $\det(AD-CB)$, and it is not determined by the determinants of the four blocks. The first formula
holds if two of the blocks commute.

:::{prf:proposition} Determinant of a matrix with commuting blocks
:label: prop-determinant-of-commuting-blocks

Let $A,B,C,D\in M_n(R)$ with $AC=CA$. Then

$$
\det\begin{pmatrix}A&B\\C&D\end{pmatrix}=\det(AD-CB).
$$
:::

:::{prf:proof}
If $A$ is invertible, then {prf:ref}`thm-schur-determinant-formula` gives $\det(A)\det(D-CA^{-1}B)=\det(AD-ACA^{-1}B)=\det(AD-CB)$ for
the determinant on the left side.

In general we consider the matrix $A_x=A+x1_n$ over the polynomial ring $R[x]$. It commutes with $C$. Its determinant $f$ is a polynomial
of degree $n$ with the leading coefficient $1$, so multiplication by $f$ is injective on $R[x]$. Hence $R[x]$ is a subring of the ring $S$
of the fractions $g/f^k$ with $g\in R[x]$ and $k\geq0$. Over $S$ the matrix $A_x$ is invertible, so the first case shows that the equation
holds with $A_x$ in place of $A$, in $S$ and thus in $R[x]$. The homomorphism $R[x]\to R$ with $x\mapsto0$ takes it to the equation for
$A$ by {prf:ref}`prop-determinant-rules`(2).
:::

:::{prf:theorem} Inverse of a block matrix
:label: thm-inverse-of-a-block-matrix

Let $M$ be a block matrix as in {prf:ref}`def-schur-complement` with $p=q$. If $A$ is invertible, then $M$ is invertible if and only
if $T=M/A$ is invertible, and in this case

$$
M^{-1}=\begin{pmatrix}A^{-1}+A^{-1}BT^{-1}CA^{-1}&-A^{-1}BT^{-1}\\-T^{-1}CA^{-1}&T^{-1}\end{pmatrix}.
$$

If $D$ is invertible, then $M$ is invertible if and only if $T'=M/D$ is invertible, and in this case

$$
M^{-1}=\begin{pmatrix}T'^{-1}&-T'^{-1}BD^{-1}\\-D^{-1}CT'^{-1}&D^{-1}+D^{-1}CT'^{-1}BD^{-1}\end{pmatrix}.
$$
:::

:::{prf:proof}
A square matrix is invertible if and only if its determinant is a unit ({prf:ref}`cor-invertible-matrices`). So
{prf:ref}`thm-schur-determinant-formula` gives the two equivalences. The outer factors in {prf:ref}`thm-block-factorisation` are
inverted by changing the sign of the block that is not on the diagonal. If $A$ and $T$ are invertible, this gives

$$
M^{-1}=\begin{pmatrix}1_m&-A^{-1}B\\0&1_p\end{pmatrix}\begin{pmatrix}A^{-1}&0\\0&T^{-1}\end{pmatrix}\begin{pmatrix}1_m&0\\-CA^{-1}&1_p\end{pmatrix},
$$

and the product is the first formula. The second one follows in the same way from the second factorisation.
:::

:::{prf:proposition} Rank of a block matrix
:label: prop-rank-and-schur-complements

Let $M$ be a block matrix as in {prf:ref}`def-schur-complement` over a field $K$. If $A\in M_m(K)$ is invertible, then
$\operatorname{rank}M=m+\operatorname{rank}(M/A)$. If $p=q$ and $D\in M_p(K)$ is invertible, then
$\operatorname{rank}M=p+\operatorname{rank}(M/D)$.
:::

:::{prf:proof}
The outer factors in {prf:ref}`thm-block-factorisation` are invertible, so the rank of $M$ is the rank of the factor in the middle by
{prf:ref}`prop-rank-inequalities`(3). The column space of a matrix with the blocks $A$ and $T$ on the diagonal and zeros elsewhere
is the direct sum of the column spaces of the two blocks, so its rank is $\operatorname{rank}A+\operatorname{rank}T$.
:::

(sec-changes-of-small-rank)=
## Changes of small rank

If $U$ has $n$ columns and $V$ has $n$ rows, then the rank of $UV$ over a field is at most $n$. The following results reduce the
determinant and the inverse of $A+UV$ to those of $A$ and of a matrix with $n$ rows and $n$ columns. They are useful if $n$ is small and
$A^{-1}$ is known.

:::{prf:theorem} Matrix determinant lemma
:label: thm-matrix-determinant-lemma

Let $A\in M_m(R)$ be invertible, and let $U\in M_{m,n}(R)$ and $V\in M_{n,m}(R)$. Then

$$
\det(A+UV)=\det(A)\det(1_n+VA^{-1}U).
$$

In particular $\det(A+uv^{\mathsf T})=\det(A)\,(1+v^{\mathsf T}A^{-1}u)$ for $u,v\in R^m$.
:::

:::{prf:proof}
The block matrix

$$
M=\begin{pmatrix}A&-U\\V&1_n\end{pmatrix}
$$

has the Schur complements $M/A=1_n+VA^{-1}U$ and $M/1_n=A+UV$. By {prf:ref}`thm-schur-determinant-formula` both sides of the equation
are equal to $\det M$.
:::

For $A=1_m$ this is the identity $\det(1_m+UV)=\det(1_n+VU)$ of {prf:ref}`prop-characteristic-polynomials-of-products`.

:::{prf:theorem} Woodbury identity
:label: thm-woodbury-identity

Let $A\in M_m(R)$ and $C\in M_n(R)$ be invertible, and let $U\in M_{m,n}(R)$ and $V\in M_{n,m}(R)$. The matrix $A+UCV$ is invertible if
and only if the matrix $C^{-1}+VA^{-1}U$ is invertible. In this case

$$
(A+UCV)^{-1}=A^{-1}-A^{-1}U\bigl(C^{-1}+VA^{-1}U\bigr)^{-1}VA^{-1}.
$$
:::

:::{prf:proof}
The block matrix

$$
M=\begin{pmatrix}A&U\\V&-C^{-1}\end{pmatrix}
$$

has the Schur complements $M/A=-(C^{-1}+VA^{-1}U)$ and $M/(-C^{-1})=A+UCV$. By {prf:ref}`thm-inverse-of-a-block-matrix` each of them is
invertible if and only if $M$ is invertible. In this case the two formulas of the theorem for the block of $M^{-1}$ in the upper left
corner give $(A+UCV)^{-1}=A^{-1}+A^{-1}U(M/A)^{-1}VA^{-1}$.
:::

If $C$ is not invertible, the theorem can be applied to $UC$ and $1_n$ in place of $U$ and $C$.

:::{prf:corollary} Sherman–Morrison formula
:label: cor-sherman-morrison-formula

Let $A\in M_m(R)$ be invertible, let $u,v\in R^m$, and let $\delta=1+v^{\mathsf T}A^{-1}u$. The matrix $A+uv^{\mathsf T}$ is invertible if
and only if $\delta$ is a unit of $R$. In this case

$$
(A+uv^{\mathsf T})^{-1}=A^{-1}-\delta^{-1}A^{-1}uv^{\mathsf T}A^{-1}.
$$
:::

:::{prf:proof}
This is {prf:ref}`thm-woodbury-identity` for $n=1$, $C=1$, $U=u$, and $V=v^{\mathsf T}$.
:::

For example, let $A=1_n$ and $u=v=(1,\dots,1)^{\mathsf T}$. Then $\delta=n+1$, and we get the inverse in the introduction of this page.

(sec-block-triangular-matrices)=
## Block triangular matrices

:::{prf:definition} Block triangular matrix
:label: def-block-triangular-matrix

Let $n=n_1+\dots+n_k$ with integers $n_p\geq1$, and divide the matrices in $M_n(R)$ into blocks $A_{pq}\in M_{n_p,n_q}(R)$ for
$1\leq p,q\leq k$. The matrix $A=(A_{pq})$ is *block triangular* for this division if $A_{pq}=0$ for all $p>q$. If $n_p=1$ for every
$p$, then $A$ is called *upper triangular*.
:::

:::{prf:proposition} Properties of block triangular matrices
:label: prop-block-triangular-matrices

Let $A$ and $B$ be block triangular for the same division of the rows and columns.

1. The matrices $A+B$ and $AB$ are block triangular.
1. We have $\det A=\det(A_{11})\cdots\det(A_{kk})$.
1. If $A$ is invertible, then $A^{-1}$ is block triangular.
:::

:::{prf:proof}
(1) For $p>q$ the block of $AB$ with the indices $p$ and $q$ is $\sum_sA_{ps}B_{sq}$. In each summand we have $p>s$ or $s\geq p>q$, so one
of the factors is $0$.

(2) follows from {prf:ref}`prop-determinant-rules`(3) by induction on $k$.

(3) By (2) and {prf:ref}`cor-invertible-matrices` the determinants of the blocks $A_{pp}$ are units, so these blocks are invertible.
Let $E$ be the matrix with the blocks $A_{pp}$ on the diagonal and zeros elsewhere, and let $N=1_n-E^{-1}A$. The blocks of $N$ with the
indices $p\geq q$ are $0$. By induction on $l$ the blocks of $N^l$ with $q<p+l$ are $0$, so $N^k=0$. Hence $E^{-1}A=1_n-N$ has the inverse
$1_n+N+\dots+N^{k-1}$, and $A^{-1}=(1_n+N+\dots+N^{k-1})E^{-1}$ is block triangular by (1).
:::

By (2) a block triangular matrix is invertible if and only if the blocks on its diagonal are invertible. The proof of (3) shows that
$A^{-1}$ has the blocks $A_{pp}^{-1}$ on the diagonal. In the case of two blocks,

$$
\begin{pmatrix}A&B\\0&D\end{pmatrix}^{-1}=\begin{pmatrix}A^{-1}&-A^{-1}BD^{-1}\\0&D^{-1}\end{pmatrix}.
$$

% history

The formula $\det M=\det(A)\det(D-CA^{-1}B)$ occurs in the proof of a lemma in a paper by Schur of 1917 on power series that are bounded
in the unit disc; the lemma is {prf:ref}`prop-determinant-of-commuting-blocks` (pp. 216–217 of {cite}`Schur1917`). According to the
survey of Styan (Sections 1.1 and 1.2 of {cite}`Styan1985`), the name Schur complement and a notation for it were introduced by Haynsworth in
1968, the formula for the inverse is due to Banachiewicz (1937), the formula for the rank was first established by Guttman (1946), and the
general form of {prf:ref}`thm-woodbury-identity` apparently appeared first in a paper of Duncan of 1944. Styan also mentions earlier
traces of the idea in papers of Sylvester (1851) and Frobenius (1908).

The history of the formulas for changes of small rank is told by Hager (Section 1 of {cite}`Hager1989`). The formula of
{prf:ref}`thm-woodbury-identity` is contained in the papers of Duncan and Guttman on partitioned matrices, where it did not attract
much attention. In 1949 Sherman and Morrison published an abstract on the change of the inverse when one column of a matrix is changed.
Bartlett generalised their result to {prf:ref}`cor-sherman-morrison-formula`, and a report of Woodbury of 1950 contains the general
formula, which Plackett found independently in the same year.

The determinant of a block triangular matrix is a part of the usual theory of determinants, for instance in the book of Knapp
(Proposition 5.1(g), p. 216 of {cite}`Knapp2016a`).

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra/Matrix`. The factorisation, the
determinant formulas, and the inverse of a block matrix are in `SchurComplement.lean` (by Alexander Bentkamp, Eric Wieser,
Jeremy Avigad, and Johan Commelin); the Woodbury identity is in `Invertible.lean` (by Eric Wieser and Ahmad Alkhalawi) and in
`NonsingularInverse.lean` (by Anne Baanen and Lu-Ming Zhang); block triangular matrices are in `Block.lean` (by
Johannes Hölzl, Patrick Massot, Casper Putz, Anne Baanen, and Wen Yang). Mathlib describes a division into blocks by a function from the
set of indices to an ordered set, so the indices of a block need not be consecutive. The formula for matrices with commuting blocks and
the formula for the rank are not linked.
