(sec-lu-factorisation)=
# LU factorisation

An LU factorisation writes a square matrix as the product of a lower triangular matrix $L$ with the entries $1$ on the diagonal and an upper
triangular matrix $U$. Gaussian elimination computes it. For example,

$$
\begin{pmatrix}2&1&1\\4&3&3\\8&7&9\end{pmatrix}=
\begin{pmatrix}1&0&0\\2&1&0\\4&3&1\end{pmatrix}\begin{pmatrix}2&1&1\\0&1&1\\0&0&2\end{pmatrix}.
$$

The first step of the elimination subtracts $2$ times the first row from the second row and $4$ times the first row from the third row, and
the second step subtracts $3$ times the new second row $(0,1,1)$ from the new third row $(0,3,5)$. The numbers $2$, $4$, and $3$ are the
entries of $L$ below the diagonal, and the rows that result are the rows of $U$. The determinant is the product $2\cdot1\cdot2=4$ of the
diagonal entries of $U$. To solve $Ax=b$ one solves $Ly=b$ from the first equation to the last one, and then $Ux=y$ from the last one to the
first. For a second right side the elimination is not repeated.

Not every invertible matrix has such a factorisation, but each has one after a permutation of its rows, and the choice of the permutation
decides whether the method can be used with rounded numbers. For a positive definite matrix no permutation is needed, and the two factors can
be made conjugate transposes of each other.

This page contains the following statements.

* {prf:ref}`def-lu-factorisation`: LU factorisation.
* {prf:ref}`thm-existence-and-uniqueness-of-the-lu-factorisation`: existence, uniqueness, and leading principal minors.
* {prf:ref}`thm-gaussian-elimination-and-the-lu-factorisation`: Gaussian elimination computes the factors, and the number of
  operations.
* {prf:ref}`thm-lu-factorisation-with-pivoting`: partial pivoting.
* {prf:ref}`thm-cholesky-factorisation` and {prf:ref}`prop-ldl-factorisation`: the Cholesky factorisation, and the
  signs of the eigenvalues of a Hermitian matrix.
* {prf:ref}`thm-elimination-for-diagonally-dominant-matrices`: diagonally dominant matrices.
* {prf:ref}`thm-lu-factorisation-of-band-matrices` and {prf:ref}`prop-envelope-of-a-matrix`: band matrices, and the zeros of
  the Cholesky factor.
* {prf:ref}`lem-rounding-in-an-elimination-formula` and {prf:ref}`thm-backward-error-of-substitution`: rounding errors in the
  solution of a triangular system.
* {prf:ref}`thm-backward-error-of-gaussian-elimination` and {prf:ref}`thm-growth-factor`: rounding errors in Gaussian
  elimination, and the growth factor.
* {prf:ref}`thm-backward-error-of-the-cholesky-factorisation`: rounding errors in the Cholesky factorisation.
* {prf:ref}`ex-elimination-with-a-small-pivot`: a small pivot.

**Conventions.** $K$ is a field, and $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$. For $A=(a_{ij})\in M_n(K)$ and $1\leq k\leq n$ let
$A_k=(a_{ij})_{i,j\leq k}$, the *leading principal submatrix* of size $k$, and let $\det A_0=1$. A matrix $L$ is *lower
triangular* if $l_{ij}=0$ for $i<j$, and *unit lower triangular* if moreover $l_{ii}=1$ for all $i$, and $U$ is *upper triangular*
if $u_{ij}=0$ for $i>j$. Products of lower triangular matrices are lower triangular, and so are the inverses of invertible ones
({prf:ref}`prop-block-triangular-matrices`). An *operation* is an addition, subtraction, multiplication, or division of two numbers, or a
square root.

(sec-lu-and-gaussian-elimination)=
## Gaussian elimination

:::{prf:definition} LU factorisation
:label: def-lu-factorisation

Let $A\in M_n(K)$. An *LU factorisation* of $A$ is a pair of a unit lower triangular matrix $L\in M_n(K)$ and an upper triangular matrix
$U\in M_n(K)$ with $A=LU$. An *LU factorisation with pivoting* consists of an LU factorisation $PA=LU$ and a permutation matrix $P$
({prf:ref}`def-permutation-matrix`).
:::

:::{prf:theorem} Existence and uniqueness
:label: thm-existence-and-uniqueness-of-the-lu-factorisation

Let $A\in M_n(K)$.

1. If $A=LU$ is an LU factorisation, then $\det A_k=u_{11}u_{22}\cdots u_{kk}$ for $1\leq k\leq n$.
1. $A$ has exactly one LU factorisation if and only if $\det A_k\neq0$ for $1\leq k\leq n-1$.
1. Let $A$ be invertible. Then $A$ has an LU factorisation if and only if $\det A_k\neq0$ for $1\leq k\leq n$. In this case it is unique,
   and $u_{kk}=\det A_k/\det A_{k-1}$ for all $k$.
:::

:::{prf:proof}
(1) Since $L$ is lower triangular, $A_k=L_kU_k$, and $\det L_k=1$.

(2) Suppose that $\det A_k\neq0$ for $k<n$. We use induction on $n$. The case $n=1$ is clear. Let $n\geq2$, and write

$$
A=\begin{pmatrix}B&b\\c&d\end{pmatrix},\qquad L=\begin{pmatrix}L'&0\\\ell&1\end{pmatrix},\qquad U=\begin{pmatrix}U'&v\\0&\delta\end{pmatrix}
$$

with $B=A_{n-1}$. Then $A=LU$ means that $B=L'U'$, $b=L'v$, $c=\ell U'$, and $d=\ell v+\delta$. By induction there is exactly one pair
$(L',U')$. Since $B$ is invertible, $L'$ and $U'$ are invertible, so $v$, $\ell$, and $\delta$ are determined and exist.

Conversely, suppose that $A=LU$ and that $\det A_k=0$ for some $k<n$. By (1) the matrix $U_k$ is not invertible, so there is a row $w\neq0$ in
$K^n$ with $w_j=0$ for $j>k$ and $(wU)_j=0$ for $j\leq k$. Let $N$ be the matrix whose row $k+1$ is $w$ and whose other rows are $0$. Then
$N^2=0$, the matrix $L(1_n+N)$ is unit lower triangular, and $(1_n-N)U=U-NU$ is upper triangular because the row $k+1$ of $NU$ is
$wU$. The product of these two matrices is $LU=A$, and $L(1_n+N)\neq L$. So $A$ has a second LU factorisation.

(3) If $A=LU$ is invertible, then all $u_{ii}$ are different from $0$ since their product is $\det A$, and $\det A_k\neq0$ by (1). The rest
follows from (2) and (1).
:::

The matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ has no LU factorisation. The matrix $\begin{pmatrix}0&1\\0&2\end{pmatrix}$ has the
factorisations $\begin{pmatrix}1&0\\t&1\end{pmatrix}\begin{pmatrix}0&1\\0&2-t\end{pmatrix}$ for all $t$.

:::{prf:theorem} Gaussian elimination
:label: thm-gaussian-elimination-and-the-lu-factorisation

Let $A\in M_n(K)$. Let $a_{ij}^{(1)}=a_{ij}$, and for $k=1,\dots,n-1$, as long as $a_{kk}^{(k)}\neq0$, let

$$
l_{ik}=\frac{a_{ik}^{(k)}}{a_{kk}^{(k)}}\quad(i>k),\qquad a_{ij}^{(k+1)}=a_{ij}^{(k)}-l_{ik}a_{kj}^{(k)}\quad(i,j>k).
$$

1. All $n-1$ steps can be carried out if and only if $\det A_k\neq0$ for $1\leq k\leq n-1$. In this case the numbers $l_{ik}$ and
   $u_{kj}=a_{kj}^{(k)}$ for $j\geq k$ are the entries below the diagonal of $L$ and the entries on and above the diagonal of $U$ in the LU
   factorisation of $A$. After the step $k$ the matrix $(a_{ij}^{(k+1)})_{i,j>k}$ is the Schur complement $A/A_k$.
1. The $n-1$ steps consist of $\frac16n(n-1)(4n+1)=\frac23n^3-\frac12n^2-\frac16n$ operations. If $A=LU$ is invertible, the solution of
   $Ly=b$ and $Ux=y$ for one vector $b$ needs $2n^2-n$ further operations.
:::

:::{prf:proof}
(1) Suppose that $\det A_k\neq0$ for $k<n$, and let $A=LU$. Then $u_{kk}\neq0$ for $k<n$. We show by induction on $k$ that
$a_{ij}^{(k)}=\sum_{r\geq k}l_{ir}u_{rj}$ for $i,j\geq k$. For $k=1$ this is the equation $A=LU$. If it holds for $k<n$, then
$a_{kj}^{(k)}=u_{kj}$ and $a_{ik}^{(k)}=l_{ik}u_{kk}$, because $L$ and $U$ are triangular and $l_{kk}=1$. So the pivot is not $0$, the quotient in the
step $k$ is the entry $l_{ik}$ of $L$, and the claim for $k+1$ follows. For $k=n$ we get $a_{nn}^{(n)}=u_{nn}$.

Conversely, if all steps can be carried out, let $L$ and $U$ be the matrices with the entries in the statement. Adding the equations for
$a_{ij}^{(k+1)}$ we get $a_{ij}=\sum_{k<i}l_{ik}u_{kj}+u_{ij}$ for $i\leq j$ and $a_{ij}=\sum_{k<j}l_{ik}u_{kj}+l_{ij}u_{jj}$ for $i>j$. So
$A=LU$, and $\det A_k=u_{11}\cdots u_{kk}\neq0$ for $k<n$.

For the last claim write $L$, $U$, and $A$ as block matrices with the diagonal blocks $L_k$ and $L''$, $U_k$ and $U''$, $A_k$ and $A_{22}$.
Then $A_{21}=L_{21}U_k$, $A_{12}=L_kU_{12}$, and $A_{22}=L_{21}U_{12}+L''U''$. So $A/A_k=A_{22}-L_{21}U_kU_k^{-1}L_k^{-1}L_kU_{12}=L''U''$,
and the entries of this matrix are $\sum_{r>k}l_{ir}u_{rj}=a_{ij}^{(k+1)}$.

(2) The step $k$ consists of $n-k$ divisions, $(n-k)^2$ multiplications, and $(n-k)^2$ subtractions. The sum is
$\frac12n(n-1)+2\cdot\frac16n(n-1)(2n-1)$. The equation $i$ of $Ly=b$ needs $i-1$ multiplications and $i-1$ subtractions, together $n^2-n$.
The system $Ux=y$ needs also $n$ divisions.
:::

The numbers $a_{kk}^{(k)}=u_{kk}$ are the *pivots*, and the $l_{ik}$ are the *multipliers*. The inverse of $A$ is not needed for the
solution of linear systems, and its computation from $L$ and $U$ costs more than that of $L$ and $U$.

:::{prf:theorem} Partial pivoting
:label: thm-lu-factorisation-with-pivoting

For every $A\in M_n(\mathbb{F})$ there is an LU factorisation with pivoting $PA=LU$ such that $|l_{ij}|\leq1$ for all $i$ and $j$. It is
computed if before the step $k$ of the elimination the row $k$ is exchanged with a row $p\geq k$ for which $|a_{pk}^{(k)}|$ is as
great as possible, where the exchange includes the multipliers that were computed before. If $a_{ik}^{(k)}=0$ for all $i\geq k$, the multipliers
of the step are $0$. Over an arbitrary field there is an LU factorisation with pivoting for every matrix.
:::

:::{prf:proof}
We use induction on $n$. The case $n=1$ is clear. Let $n\geq2$, and let $P_1$ be the permutation matrix that exchanges the rows $1$ and $p$,
where $|a_{p1}|$ is the greatest absolute value in the first column. Over an arbitrary field choose $p$ with $a_{p1}\neq0$, if possible. Let

$$
P_1A=\begin{pmatrix}\alpha&r\\c&B\end{pmatrix},
$$

and let $\ell=\alpha^{-1}c$ if $\alpha\neq0$ and $\ell=0$ if $\alpha=0$. In the second case $c=0$. So $c=\alpha\ell$ in both cases, and the
entries of $\ell$ have absolute values at most $1$. By induction there is a factorisation $P'(B-\ell r)=L'U'$ of the kind in question. Let
$P=\begin{pmatrix}1&0\\0&P'\end{pmatrix}P_1$. Then

$$
PA=\begin{pmatrix}\alpha&r\\P'c&P'B\end{pmatrix}=\begin{pmatrix}1&0\\P'\ell&L'\end{pmatrix}\begin{pmatrix}\alpha&r\\0&U'\end{pmatrix}.
$$

The matrix $B-\ell r$ is the result of the first step, and $P'\ell$ contains the multipliers after the later exchanges.
:::

If $A$ is invertible, all pivots of this method are different from $0$. The system $Ax=b$ is then solved by $Ly=Pb$ and $Ux=y$. There are
$\frac12n(n-1)$ comparisons of absolute values, which is little compared with the number of operations. A *complete pivoting* also
exchanges columns and takes the entry of $(a_{ij}^{(k)})_{i,j\geq k}$ with the greatest absolute value.

(sec-cholesky-factorisation)=
## Hermitian matrices

:::{prf:theorem} Cholesky factorisation
:label: thm-cholesky-factorisation

A matrix $A\in M_n(\mathbb{F})$ is positive definite if and only if $A=LL^*$ with a lower triangular matrix $L\in M_n(\mathbb{F})$ whose
diagonal entries are positive real numbers. In this case $L$ is unique, and its columns are computed one after another by

$$
l_{jj}=\Bigl(a_{jj}-\sum_{k<j}|l_{jk}|^2\Bigr)^{1/2},\qquad l_{ij}=\frac1{l_{jj}}\Bigl(a_{ij}-\sum_{k<j}l_{ik}\overline{l_{jk}}\Bigr)
\quad(i>j).
$$

For a real matrix these are $\frac13n^3+\frac12n^2+\frac16n$ operations, and $n$ of them are square roots.
:::

:::{prf:proof}
If $A=LL^*$ with such a matrix $L$, then $L^*$ is invertible, and $A$ is positive definite by
{prf:ref}`thm-characterisations-of-positive-definite-matrices`(2).

Conversely, let $A$ be positive definite. By {prf:ref}`thm-sylvester-criterion` all $\det A_k$ are positive. So $A$ has a unique LU
factorisation $A=MU$, and $u_{kk}=\det A_k/\det A_{k-1}>0$. Let $D$ be the diagonal matrix with the entries $u_{kk}$. Then
$A=A^*=(D^{-1}U)^*(DM^*)$, and this is also an LU factorisation. So $M=(D^{-1}U)^*$, and $A=MDM^*=LL^*$ for $L=MD^{1/2}$.

If $A=LL^*$ and $E$ is the diagonal matrix with the entries $l_{ii}$, then $A=(LE^{-1})(EL^*)$ is an LU factorisation. So $LE^{-1}=M$ and
$l_{ii}^2=u_{ii}$, and $L=ME$ is determined by $A$. The formulas are the equations for the entries at $(j,j)$ and $(i,j)$ in $A=LL^*$.

For the column $j$ one needs $j-1$ multiplications and $j-1$ subtractions for each of the $n-j+1$ entries, a square root, and $n-j$
divisions. Since $\sum_{j=1}^n(n-j+1)(j-1)=\frac16(n-1)n(n+1)$, the sum is $\frac13(n^3-n)+n+\frac12n(n-1)$.
:::

For large $n$ this is half of the work of Gaussian elimination. The calculation is also a test whether a given Hermitian matrix is positive
definite. If it is not, a number that is not positive appears under one of the square roots, since otherwise $A=LL^*$.

:::{prf:proposition} The factorisation $A=LDL^*$ and the signs of the eigenvalues
:label: prop-ldl-factorisation

Let $A\in M_n(\mathbb{F})$ be Hermitian with $\det A_k\neq0$ for $1\leq k\leq n$. Then there is exactly one pair of a unit lower triangular
matrix $L$ and a diagonal matrix $D$ with $A=LDL^*$. The diagonal entries of $D$ are the real numbers $d_k=\det A_k/\det A_{k-1}$. The number
of the positive $d_k$ is the number of positive eigenvalues of $A$, and the number of the negative $d_k$ is the number of negative eigenvalues of
$A$, where each eigenvalue is counted with its multiplicity.
:::

:::{prf:proof}
Let $A=LU$, and let $D$ be the diagonal matrix with the entries $u_{kk}=\det A_k/\det A_{k-1}$. They are real since the determinants of
Hermitian matrices are real. Then $A=A^*=(D^{-1}U)^*(DL^*)$ is an LU factorisation, so $L=(D^{-1}U)^*$ and $A=LDL^*$. If $A=L'D'L'^*$ is another
representation of this kind, then $A=L'(D'L'^*)$ is an LU factorisation. So $L'=L$, and $D'=D$. By
{prf:ref}`thm-eigenvalues-of-congruent-matrices` the $k$-th greatest eigenvalues of $D$ and of $A=(L^*)^*DL^*$ have the same sign.
:::

If $\mu$ is a real number such that the leading principal minors of $A-\mu1_n$ are not $0$, the signs of the pivots of $A-\mu1_n$ give the number
of eigenvalues of $A$ that are smaller than $\mu$. The Hermitian matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ has no factorisation of this
kind.

(sec-lu-special-matrices)=
## Matrices with a special form

:::{prf:theorem} Diagonally dominant matrices
:label: thm-elimination-for-diagonally-dominant-matrices

Let $A\in M_n(\mathbb{F})$ be *strictly diagonally dominant by columns*, that is, $|a_{jj}|>\sum_{i\neq j}|a_{ij}|$ for all $j$.

1. All $\det A_k$ are different from $0$, and each matrix $(a_{ij}^{(k)})_{i,j\geq k}$ of the elimination is strictly diagonally dominant by
   columns. So $\sum_{i>k}|l_{ik}|<1$ for all $k$, and partial pivoting does not exchange rows.
1. For $1\leq k\leq j\leq n$ we have $\sum_{i\geq k}|a_{ij}^{(k)}|\leq\sum_{i=1}^n|a_{ij}|<2|a_{jj}|$. So no number
   $a_{ij}^{(k)}$ with $i,j\geq k$ has an absolute value greater than $2\max_{i,j}|a_{ij}|$.
1. If $|a_{ii}|>\sum_{j\neq i}|a_{ij}|$ for all $i$, then also $\det A_k\neq0$ for all $k$, the matrices $(a_{ij}^{(k)})_{i,j\geq k}$ have the same
   property, and $|a_{ij}^{(k)}|\leq2\max_{i,j}|a_{ij}|$.
:::

:::{prf:proof}
Each $A_k$ is strictly diagonally dominant by columns, and so $\det A_k\neq0$ by {prf:ref}`thm-strictly-diagonally-dominant-matrices`. For
the other claims in (1) and (2) it suffices to consider the first step, because the later steps are first steps for smaller matrices. Let
$b_{ij}=a_{ij}-a_{i1}a_{1j}/a_{11}$ for $i,j\geq2$, and let $s=\sum_{i\geq2}|a_{i1}|/|a_{11}|<1$. Then

$$
\sum_{i\geq2}|b_{ij}|\leq\sum_{i\geq2}|a_{ij}|+|a_{1j}|s\leq\sum_{i\geq1}|a_{ij}| ,
$$

and

$$
\sum_{i\geq2,\,i\neq j}|b_{ij}|\leq\sum_{i\geq2,\,i\neq j}|a_{ij}|+|a_{1j}|\Bigl(s-\frac{|a_{j1}|}{|a_{11}|}\Bigr)
<|a_{jj}|-\frac{|a_{1j}||a_{j1}|}{|a_{11}|}\leq|b_{jj}| ,
$$

because the first sum on the right is less than $|a_{jj}|-|a_{1j}|$ and $s<1$. This is the dominance of the next matrix. The dominance of $(a_{ij}^{(k)})_{i,j\geq k}$ in its first column says that $\sum_{i>k}|l_{ik}|<1$, and
that the pivot has the greatest absolute value in this column. Finally, $\sum_i|a_{ij}|<2|a_{jj}|$ by assumption.

(3) The transpose $A^{\mathsf T}$ satisfies the hypothesis of (1). The formula for $b_{ij}$ shows that the matrices of the elimination for
$A^{\mathsf T}$ are the transposes of those for $A$. So (3) follows from (1) and (2).
:::

:::{prf:theorem} Band matrices
:label: thm-lu-factorisation-of-band-matrices

Let $0\leq p,q<n$, and let $A\in M_n(K)$ with $a_{ij}=0$ if $i-j>p$ or $j-i>q$. Suppose that $\det A_k\neq0$ for $1\leq k\leq n$, and let
$A=LU$.

1. We have $l_{ij}=0$ for $i-j>p$ and $u_{ij}=0$ for $j-i>q$.
1. If the operations with numbers that are $0$ for this reason are omitted, $L$ and $U$ are computed with at most $(2q+1)p\,n$
   operations, and the systems $Ly=b$ and $Ux=y$ are solved with at most $(2p+2q+1)n$ operations.
1. Let $A$ be tridiagonal, that is, $p=q=1$, and $n\geq2$. Then the factors and the solution of one linear system need $8n-7$ operations.
:::

:::{prf:proof}
(1) We show by induction on $k$ that $a_{ij}^{(k)}=0$ for $i,j\geq k$ if $i-j>p$ or $j-i>q$. In the step from $k$ to $k+1$ the entry at $(i,j)$
with $i,j>k$ changes only if $a_{ik}^{(k)}\neq0$ and $a_{kj}^{(k)}\neq0$. Then $i-j<i-k\leq p$ and $j-i<j-k\leq q$. The claim follows since $l_{ik}$ is a
multiple of $a_{ik}^{(k)}$ and $u_{kj}=a_{kj}^{(k)}$.

(2) By the proof of (1), the step $k$ needs at most $p$ divisions, $pq$ multiplications, and $pq$ subtractions. Each equation of $Ly=b$ needs at most
$p$ multiplications and $p$ subtractions, and each equation of $Ux=y$ at most $q$ multiplications, $q$ subtractions, and one division.

(3) Each of the $n-1$ steps needs one division, one multiplication, and one subtraction. The systems need $2(n-1)$ and $2(n-1)+n$ operations.
:::

For real strictly diagonally dominant tridiagonal matrices the formulas are written down in
{prf:ref}`prop-tridiagonal-elimination`. The inverse of a band matrix usually has no zero entries. For example, the inverse of the
tridiagonal matrix $L_n$ of {prf:ref}`ex-condition-number-of-second-differences` has the entries $i(n+1-j)/(n+1)$ for $i\leq j$.

:::{prf:proposition} Envelope
:label: prop-envelope-of-a-matrix

Let $A\in M_n(\mathbb{F})$ be positive definite with the Cholesky factorisation $A=LL^*$, and let $f_i$ be the least $j$ with $a_{ij}\neq0$. Then
$f_i\leq i$, and $l_{ij}=0$ for $j<f_i$. If $j=f_i$, then $l_{ij}\neq0$.
:::

:::{prf:proof}
We have $a_{ii}=e_i^*Ae_i>0$, so $f_i\leq i$. Let $j\leq f_i$ and $j<i$, and suppose that $l_{ik}=0$ for $k<j$. Then
$l_{jj}l_{ij}=a_{ij}-\sum_{k<j}l_{ik}\overline{l_{jk}}=a_{ij}$. By induction on $j$ we get $l_{ij}=0$ for $j<f_i$, and $l_{ij}=a_{ij}/l_{jj}\neq0$ for
$j=f_i<i$. If $f_i=i$, the claim is that $l_{ii}>0$.
:::

Between $f_i$ and $i$ the row of $L$ can have entries that are not $0$ where $A$ has zeros. This is called *fill-in*, and it depends on the
order of the unknowns. For example, let $a_{ii}=n$ for all $i$, and let all other entries of $A$ be $0$ except $a_{1j}=a_{j1}=1$ for $j\geq2$.
For $n\geq3$ the first step of the elimination gives a matrix in which all entries off the diagonal are equal to $-1/n$, and the later
steps make these entries only smaller. So all zeros below the diagonal are lost. If the order of the rows and columns is reversed, then $f_i=i$ for $i<n$ and $f_n=1$, and there is no fill-in at all.

(sec-rounding-errors-in-elimination)=
## Rounding errors

All matrices are real in this part. The computations are carried out in the standard model with the unit roundoff $u$
({prf:ref}`def-standard-model-of-rounded-arithmetic`), and $\gamma_k=ku/(1-ku)$. Computed values have a hat, and $|A|$ is the
matrix of the absolute values of the entries of $A$.

:::{prf:lemma} Rounding errors in one formula
:label: lem-rounding-in-an-elimination-formula

Let $k\geq1$ with $ku<1$, let $c,a_1,\dots,a_{k-1},b_1,\dots,b_k$ be real numbers with $b_k\neq0$, and let $\hat y$ be the computed value of
$\bigl(c-\sum_{i<k}a_ib_i\bigr)/b_k$, with the subtractions in any order. Then there are numbers $\theta_1,\dots,\theta_k$ with
$|\theta_i|\leq\gamma_k$ and

$$
b_k\hat y(1+\theta_k)=c-\sum_{i<k}a_ib_i(1+\theta_i) .
$$

The same holds if $b_k=1$ and the division is omitted.
:::

:::{prf:proof}
The numerator is a sum of $k$ terms and is computed with $k-1$ additions or subtractions. Each of them gives a factor $1+\delta$ to the terms that
take part in it, directly or as a part of a partial sum. So the computed numerator is $c\varphi_0-\sum_{i<k}a_ib_i(1+\varepsilon_i)\varphi_i$, where
$1+\varepsilon_i$ belongs to the multiplication, and where $\varphi_i$ is the product of the factors of those of the $k-1$ additions in which the term takes part. Further
$b_k\hat y$ is this number times a factor $1+\varepsilon_k$. We divide by $\varphi_0$. Then
$b_k\hat y(1+\varepsilon_k)^{-1}\varphi_0^{-1}=c-\sum_{i<k}a_ib_i(1+\varepsilon_i)\varphi_i\varphi_0^{-1}$. In $\varphi_i\varphi_0^{-1}$ the factors of the
additions that are common to both terms cancel. So each of the coefficients is a product of at most $k$ numbers of the form $(1+\delta)^{\pm1}$
with $|\delta|\leq u$, and {prf:ref}`lem-products-of-rounding-factors`(1) applies. Here $\varphi_0\neq0$ since $u<1$.
:::

:::{prf:theorem} Backward error of substitution
:label: thm-backward-error-of-substitution

Let $T\in M_n(\mathbb{R})$ be an invertible triangular matrix, let $b\in\mathbb{R}^n$, and let $nu<1$. If $Tx=b$ is solved by substitution, the
computed solution satisfies

$$
(T+E)\hat x=b\qquad\text{with}\qquad|E|\leq\gamma_n|T| .
$$

If $x\neq0$ and $\gamma_n\operatorname{cond}(T)<1$, then
$\|\hat x-x\|_\infty/\|x\|_\infty\leq\gamma_n\operatorname{cond}(T,x)/(1-\gamma_n\operatorname{cond}(T))$ with Skeel's condition numbers.
:::

:::{prf:proof}
Let $T$ be lower triangular. The method computes $x_i=\bigl(b_i-\sum_{j<i}t_{ij}x_j\bigr)/t_{ii}$ for $i=1,\dots,n$. By
{prf:ref}`lem-rounding-in-an-elimination-formula` there are numbers $\theta_{ij}$ with $|\theta_{ij}|\leq\gamma_i\leq\gamma_n$ and
$\sum_{j\leq i}t_{ij}(1+\theta_{ij})\hat x_j=b_i$. So we can take $e_{ij}=t_{ij}\theta_{ij}$. For upper triangular matrices the order of the unknowns is
reversed. The bound for the error is {prf:ref}`thm-componentwise-perturbation`(3) with $\varepsilon=\gamma_n$, $H=|T|$, and $h=0$.
:::

:::{prf:theorem} Backward error of Gaussian elimination
:label: thm-backward-error-of-gaussian-elimination

Let $A\in M_n(\mathbb{R})$ and $nu<1$. Suppose that Gaussian elimination for $A$ is carried out in the standard model and that no computed
pivot is $0$. Let $\hat L$ and $\hat U$ be the computed factors.

1. $\hat L\hat U=A+E$ with $|E|\leq\gamma_n|\hat L||\hat U|$.
1. Let $b\in\mathbb{R}^n$. If $\hat Ly=b$ and then $\hat Ux=y$ are solved by substitution with the computed vector $\hat y$, the
   computed solution $\hat x$ satisfies $(A+F)\hat x=b$ with $|F|\leq(3\gamma_n+\gamma_n^2)|\hat L||\hat U|$. If $3nu<1$, then
   $|F|\leq\gamma_{3n}|\hat L||\hat U|$.
:::

:::{prf:proof}
(1) The elimination computes $u_{kj}=a_{kj}-\sum_{r<k}l_{kr}u_{rj}$ for $j\geq k$ and $l_{ik}=\bigl(a_{ik}-\sum_{r<k}l_{ir}u_{rk}\bigr)/u_{kk}$ for
$i>k$, where the products are subtracted one after another. By {prf:ref}`lem-rounding-in-an-elimination-formula`, with $\hat l_{kk}=1$ in the
first case, $a_{ij}=\sum_{r\leq\min(i,j)}\hat l_{ir}\hat u_{rj}(1+\theta_{ijr})$ with $|\theta_{ijr}|\leq\gamma_n$. This is (1).

(2) By {prf:ref}`thm-backward-error-of-substitution`, $(\hat L+E_1)\hat y=b$ and $(\hat U+E_2)\hat x=\hat y$ with
$|E_1|\leq\gamma_n|\hat L|$ and $|E_2|\leq\gamma_n|\hat U|$. So $(\hat L+E_1)(\hat U+E_2)\hat x=b$, and

$$
F=E+E_1\hat U+\hat LE_2+E_1E_2
$$

satisfies $|F|\leq(3\gamma_n+\gamma_n^2)|\hat L||\hat U|$. By {prf:ref}`lem-products-of-rounding-factors`(2),
$1+3\gamma_n+\gamma_n^2\leq(1+\gamma_n)^3\leq1+\gamma_{3n}$.
:::

The theorem has no hypothesis on the size of the pivots. If the absolute values of the computed factors are large compared with $A$, the bound is large.
With pivoting the theorem is applied to $PA$ and $Pb$. The exchanges do not cause rounding errors.

:::{prf:theorem} Growth factor
:label: thm-growth-factor

Let $A\in M_n(\mathbb{R})$ be invertible. The *growth factor* of the elimination with partial pivoting is the quotient of the
greatest absolute value of all numbers $a_{ij}^{(k)}$ with $i,j\geq k$ and the greatest absolute value of an entry of $A$.

1. In exact arithmetic the growth factor is at most $2^{n-1}$. For the matrix $W_n$ with the entries $1$ on the diagonal and in the last column,
   $-1$ below the diagonal, and $0$ elsewhere, it is equal to $2^{n-1}$, if the row $k$ is kept in the step $k$ whenever its entry has the
   greatest absolute value.
1. Suppose that the elimination with partial pivoting and the solution of the triangular systems are carried out in the standard model,
   that $3nu<1$, and that no computed pivot is $0$. Let $P$ be the permutation matrix of the exchanges in this computation, and let $\hat\rho$ be the growth factor of the computed numbers. Then the computed solution
   satisfies $(PA+F)\hat x=Pb$ with $\|F\|_\infty\leq n^2\gamma_{3n}\hat\rho\,\|A\|_\infty$.
:::

:::{prf:proof}
(1) Since $|l_{ik}|\leq1$, we have $|a_{ij}^{(k+1)}|\leq|a_{ij}^{(k)}|+|a_{kj}^{(k)}|\leq2\max_{i,j}|a_{ij}^{(k)}|$. For $W_n$ all multipliers are $-1$. In the step
$k$ the row $k$ is added to the rows below it. This replaces the entries $-1$ in the column $k$ by $0$ and doubles the entries of the last
column below the row $k$, which are equal to $2^{k-1}$ before. The other entries do not change. So $u_{nn}=2^{n-1}$.

(2) For $n=1$ we have $\hat L=1$ and $|\hat L||\hat U|=|A|$. Let $n\geq2$, and let $\mu$ be the greatest absolute value of an entry of $A$. A computed multiplier is
a number with absolute value at most $1$ times $1+\delta$, so $|\hat l_{ik}|\leq1+u$. The entry of $|\hat L||\hat U|$ at $(i,j)$ is at most
$\min(i,j)(1+u)\hat\rho\mu\leq j(1+u)\hat\rho\mu$. So
$\bigl\||\hat L||\hat U|\bigr\|_\infty\leq\frac12n(n+1)(1+u)\hat\rho\mu$, and this is at most $n^2\hat\rho\mu$, because
$u<\frac16$ and $(1+u)(n+1)\leq2n$ for $n\geq2$. Since $\mu\leq\|A\|_\infty$, the claim follows from
{prf:ref}`thm-backward-error-of-gaussian-elimination`(2).
:::

So the backward error is small if the growth factor is not large. For the matrices $W_n$ it is as large as possible, but such matrices are rare in
applications, and Gaussian elimination with partial pivoting is the standard method for linear systems without a special form. For strictly
diagonally dominant matrices the growth factor is at most $2$ by {prf:ref}`thm-elimination-for-diagonally-dominant-matrices`.

:::{prf:theorem} Backward error of the Cholesky factorisation
:label: thm-backward-error-of-the-cholesky-factorisation

Let $A\in M_n(\mathbb{R})$ be symmetric with positive diagonal entries, and let $2(n+1)u<1$. Suppose that the Cholesky factorisation is computed in
the standard model and that all computed numbers under the square roots are positive. Then the computed factor satisfies

$$
\hat L\hat L^{\mathsf T}=A+E,\qquad|E|\leq\gamma_{n+1}|\hat L||\hat L^{\mathsf T}|,\qquad
|e_{ij}|\leq\frac{\gamma_{n+1}}{1-\gamma_{n+1}}\sqrt{a_{ii}a_{jj}} .
$$

So $\|E\|_2\leq\frac{\gamma_{n+1}}{1-\gamma_{n+1}}\sum_ia_{ii}\leq\frac{n\gamma_{n+1}}{1-\gamma_{n+1}}\|A\|_2$.
:::

:::{prf:proof}
For $i>j$, {prf:ref}`lem-rounding-in-an-elimination-formula` gives
$a_{ij}=\sum_{k\leq j}\hat l_{ik}\hat l_{jk}(1+\theta_k)$ with $|\theta_k|\leq\gamma_j$. For $i=j$ the quotient is replaced by a square root. If
$\hat s$ is the computed value of $a_{jj}-\sum_{k<j}\hat l_{jk}^2$, then $\hat l_{jj}^2=\hat s(1+\delta)^2$. So we get the formula of the lemma with at
most $j+1$ factors in place of $j$, and $a_{jj}=\sum_{k\leq j}\hat l_{jk}^2(1+\theta_k)$ with $|\theta_k|\leq\gamma_{j+1}$. This proves the first
bound for $E$. In particular $a_{jj}\geq(1-\gamma_{n+1})\sum_k\hat l_{jk}^2$, where $\gamma_{n+1}<1$ because $2(n+1)u<1$. By the Cauchy–Schwarz inequality the entry of
$|\hat L||\hat L^{\mathsf T}|$ at $(i,j)$ is at most $\bigl(\sum_k\hat l_{ik}^2\bigr)^{1/2}\bigl(\sum_k\hat l_{jk}^2\bigr)^{1/2}$, and the second bound follows.
The matrix $\bigl(\sqrt{a_{ii}a_{jj}}\bigr)_{i,j}$ is $vv^{\mathsf T}$ with $v_i=\sqrt{a_{ii}}$, and its norm is $\|v\|_2^2=\sum_ia_{ii}$. So the third
bound follows from {prf:ref}`prop-comparison-of-matrix-norms`(4), and $a_{ii}=e_i^{\mathsf T}Ae_i\leq\|A\|_2$.
:::

No growth factor appears in this bound, and no pivoting is needed. This is so although the quotients $l_{ij}/l_{jj}$ can be large.

:::{prf:example} A small pivot
:label: ex-elimination-with-a-small-pivot

Let $0<\varepsilon<1$, and let

$$
A=\begin{pmatrix}\varepsilon&1\\1&1\end{pmatrix},\qquad b=\begin{pmatrix}1\\2\end{pmatrix},\qquad
x=\frac1{1-\varepsilon}\begin{pmatrix}1\\1-2\varepsilon\end{pmatrix}.
$$

The inverse matrix is

$$
A^{-1}=\frac1{1-\varepsilon}\begin{pmatrix}-1&1\\1&-\varepsilon\end{pmatrix}.
$$

Then $Ax=b$, and the condition number $\kappa_\infty(A)=4/(1-\varepsilon)$ is small if $\varepsilon$ is small. Let $\varepsilon$ be so small that
the rounding of $1-1/\varepsilon$ to $-1/\varepsilon$, of $2-1/\varepsilon$ to $-1/\varepsilon$, of $1-\varepsilon$ to $1$, and of
$1-2\varepsilon$ to $1$ is permitted in the standard model. For this it is sufficient that $\varepsilon<\frac12$ and $2\varepsilon/(1-2\varepsilon)\leq u$. We round these
numbers in this way, and all other operations are exact.

1. *Without pivoting* the multiplier is $1/\varepsilon$, and

   $$
   \hat L=\begin{pmatrix}1&0\\1/\varepsilon&1\end{pmatrix},\qquad\hat U=\begin{pmatrix}\varepsilon&1\\0&-1/\varepsilon\end{pmatrix},\qquad
   \hat L\hat U-A=\begin{pmatrix}0&0\\0&-1\end{pmatrix}.
   $$

   So the entry $a_{22}=1$ is lost. Further $\hat y=(1,-1/\varepsilon)$, $\hat x_2=1$, and $\hat x_1=(1-1)/\varepsilon=0$. But $x_1$ is close to
   $1$. The product $|\hat L||\hat U|$ has the entry $2/\varepsilon$, so {prf:ref}`thm-backward-error-of-gaussian-elimination` says nothing useful.
1. *With partial pivoting* the rows are exchanged. Then the multiplier is $\varepsilon$, and
   $\hat U=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $\hat y=(2,1)$, and $\hat x=(1,1)$. The relative error of $\hat x$ is of the order
   of $\varepsilon$.
:::

% history

The older history of elimination is told on [](#sec-gaussian-elimination). The calculation was
arranged in compact forms by Doolittle, who adjusted triangulations by hand, by Cholesky, a
military geodesist, for symmetric systems and for calculating machines, and by Crout in 1941 for
general systems. The method of Cholesky was published in 1924 by Benoit, after Cholesky's death.
None of them used matrices. Toeplitz wrote down a triangular factorisation of a symmetric matrix
with leading principal minors different from $0$ in 1907, with entries that are given by
determinants (Sections 4.3, 4.5, 4.6, 5.1, and 5.2 of {cite}`Grcar2011`). The forms of the
elimination that compute the entries of $L$ and $U$ by sums of products are named after Doolittle
and Crout (pp. 173–174 of {cite}`Higham1996`). The names partial and complete pivoting were
introduced by Wilkinson in a paper of 1961, and pivoting was in use in the 1940s (p. 196 of
{cite}`Higham1996`). In the same paper Wilkinson proved
{prf:ref}`thm-elimination-for-diagonally-dominant-matrices` for dominance by columns, and
Wendroff's book of 1966 contains the case of rows (p. 197 of {cite}`Higham1996`). The bound for
the error in terms of the growth factor and the matrices $W_n$ are also due to Wilkinson (p. 177
of {cite}`Higham1996`).

The existence theorem is in the textbooks (Theorem 9.1, pp. 171–172 of {cite}`Higham1996`; Theorem
2.4, p. 39 of {cite}`Demmel1997`), and the factorisation $A=LDM^{\mathsf T}$ for general matrices
is in another one (Theorem 3.5, pp. 79–80 of {cite}`QuarteroniSaccoSaleri2000`). Atkinson's book
gives the numbers of operations and the formulas for tridiagonal matrices (Table 8.1, p. 513, and
pp. 527–529 of {cite}`Atkinson1989`). Hager's book treats band matrices, and the storage inside
the envelope, which it attributes to Jennings (Section 2-4, pp. 77–99 of {cite}`Hager1988`).
Higham's book states {prf:ref}`thm-lu-factorisation-of-band-matrices`(1), and it refers to Golub
and Van Loan for the proof (Section 9.4, p. 182 of {cite}`Higham1996`). The
analysis of the rounding errors above follows Higham's book (Chapters 8 to 10 of
{cite}`Higham1996`). The bound for the single entries of $E$ in
{prf:ref}`thm-backward-error-of-the-cholesky-factorisation` is a theorem of Demmel (Theorem 10.5,
p. 207 of {cite}`Higham1996`).

% formalisation-note

Mathlib contains the factorisation $S=LDL^*$ of a positive definite matrix, in the file
`Mathlib/Analysis/Matrix/LDL.lean`, and certificates for a reduction to echelon form with
exchanges of rows, in `Mathlib/LinearAlgebra/Matrix/Echelon/Decomposition.lean`. The LU
factorisation was not found in Mathlib at this commit. It is in the file
`TauCeti/LinearAlgebra/Matrix/LU.lean` of Tau Ceti (by the Tau Ceti contributors), with the
characterisation of existence and uniqueness. The Cholesky factorisation is in the directory
`TauCeti/LinearAlgebra/Matrix/Cholesky` for real matrices, and in
`TauCeti/Analysis/Matrix/LDL.lean` for real and complex ones. The factorisation $A=LDL^*$ for
Hermitian matrices that need not be positive definite is in
`TauCeti/LinearAlgebra/Matrix/LDU.lean`, for matrices that are divided into blocks. No declaration
was found for partial pivoting, the numbers of operations, band matrices, or the bounds for rounding errors in
elimination.
