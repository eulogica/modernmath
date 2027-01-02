(sec-m-matrices)=
# M-matrices

An M-matrix is an invertible real square matrix that has no positive entry off the diagonal and whose inverse has no negative entry. For
example,

$$
A=\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}\qquad\text{has the inverse}\qquad
A^{-1}=\frac14\begin{pmatrix}3&2&1\\2&4&2\\1&2&3\end{pmatrix}.
$$

So if all coordinates of $Ax$ are nonnegative, then all coordinates of $x$ are nonnegative. It is easy to recognise an M-matrix without its
inverse: a matrix without positive entries off the diagonal is an M-matrix if and only if it maps some column with positive coordinates to a
column with positive coordinates. Here $(3,4,3)$ is mapped to $(2,2,2)$.

Such matrices appear when differential equations are replaced by difference equations, and in models with quantities that cannot be
negative. They are also the matrices for which the classical iterative methods for linear systems can be compared with each other. To solve
$Ax=b$ for the matrix $A$ above, one can compute $x_1=\frac12(b_1+x_2)$, $x_2=\frac12(b_2+x_1+x_3)$, and $x_3=\frac12(b_3+x_2)$ again and
again. If the old values are used on the right, this is the Jacobi method. If each new value is used as soon as it is known, it is the
Gauss–Seidel method. Both converge for every start, the first one like $2^{-k/2}$ and the second one like $2^{-k}$.

This page contains the following statements.

* {prf:ref}`def-m-matrix`: monotone matrices and M-matrices.
* {prf:ref}`thm-characterisations-of-m-matrices`: characterisations by positive columns, eigenvalues, and minors.
* {prf:ref}`prop-diagonal-of-an-m-matrix` and {prf:ref}`cor-diagonally-dominant-m-matrices`: the diagonal, and diagonal
  dominance.
* {prf:ref}`thm-majorants-for-monotone-matrices`: a bound for the norm of the inverse.
* {prf:ref}`thm-comparison-of-m-matrices`: comparison of inverses and determinants.
* {prf:ref}`prop-submatrices-of-m-matrices`: principal submatrices, Schur complements, and the LU factorisation.
* {prf:ref}`prop-symmetric-m-matrices`: symmetric M-matrices.
* {prf:ref}`def-splitting-of-a-matrix` and {prf:ref}`thm-convergence-of-splittings`: splittings, the Jacobi method, the
  Gauss–Seidel method, and the criterion for convergence.
* {prf:ref}`thm-regular-splittings` and {prf:ref}`thm-comparison-of-regular-splittings`: regular splittings and their
  comparison.
* {prf:ref}`cor-jacobi-and-gauss-seidel-for-m-matrices`, {prf:ref}`thm-jacobi-and-gauss-seidel-for-dominant-matrices`, and
  {prf:ref}`thm-iterations-for-positive-definite-matrices`: convergence for M-matrices, for diagonally dominant matrices, and for
  positive definite matrices.
* {prf:ref}`ex-m-matrices-from-difference-equations`: matrices of difference equations.

**Conventions.** The conventions of [](#sec-perron-frobenius-theorem) are in force. So $n\geq1$, inequalities between real
matrices or columns are meant for each entry, $|C|$ has the entries $|c_{ij}|$, all coordinates of $e$ are $1$, and $r(C)$ is the spectral
radius. We write $\|x\|_\infty=\max_i|x_i|$, and $\|C\|_\infty$ is the corresponding operator norm, the greatest sum of a row of $|C|$
({prf:ref}`thm-matrix-column-row-norms`). A matrix $A\in M_n(\mathbb{R})$ with $a_{ij}\leq0$ for all $i\neq j$ is called a
*Z-matrix*. For $J\subseteq\{1,\dots,n\}$ let $A[J]$ be the principal submatrix of $A$ with the rows and columns in $J$. For
$C\in M_n(\mathbb{C})$ the *comparison matrix* $\langle C\rangle$ has the entries $|c_{ii}|$ on the diagonal and $-|c_{ij}|$ for
$i\neq j$. A matrix is *irreducible* in the sense of {prf:ref}`thm-weakly-diagonally-dominant-matrices`(2), where the diagonal is
of no importance.

(sec-m-matrices-characterisations)=
## Definition and characterisations

:::{prf:definition} Monotone matrices and M-matrices
:label: def-m-matrix

A matrix $A\in M_n(\mathbb{R})$ is *monotone* if for all $x\in\mathbb{R}^n$ with $Ax\geq0$ we have $x\geq0$. An *M-matrix* is a
monotone Z-matrix.
:::

A matrix $A$ is monotone if and only if it is invertible and $A^{-1}\geq0$. For if $A$ is monotone and $Ax=0$, then $x\geq0$ and $-x\geq0$, so $x=0$. Hence $A$
is invertible, and the columns $A^{-1}e_j$ are nonnegative. Conversely, if $A^{-1}\geq0$ and $Ax\geq0$, then $x=A^{-1}(Ax)\geq0$. Transposes of
monotone matrices are monotone, and transposes of M-matrices are M-matrices.

:::{prf:theorem} Characterisations of M-matrices
:label: thm-characterisations-of-m-matrices

Let $A\in M_n(\mathbb{R})$ be a Z-matrix. The following are equivalent:

1. [(a)] $A$ is an M-matrix;
1. [(b)] $A=s1_n-B$ with a matrix $B\geq0$ and a real number $s>r(B)$;
1. [(c)] there is a column $x>0$ with $Ax>0$;
1. [(d)] all complex eigenvalues of $A$ have a positive real part;
1. [(e)] $\det A[\{1,\dots,k\}]>0$ for $1\leq k\leq n$;
1. [(f)] all principal minors of $A$ are positive.

In this case $s>r(B)$ for every representation $A=s1_n-B$ with $B\geq0$. If $A$ is moreover irreducible, then $A^{-1}>0$.
:::

:::{prf:proof}
Let $s\geq a_{ii}$ for all $i$, and let $B=s1_n-A$. Then $B\geq0$, and every representation as in (b) is of this kind. By
{prf:ref}`thm-nonnegative-inverses`, applied to $B$ and $\lambda=s$, each of (a), (c), and (e) is equivalent to $s>r(B)$, and $s>r(B)$ implies (f).
Clearly (f) implies (e). So (a), (b), (c), (e), and (f) are equivalent, and the additional claim about $s$ holds.

The eigenvalues of $A$ are the numbers $s-\mu$ for the eigenvalues $\mu$ of $B$. Since $\operatorname{Re}(s-\mu)\geq s-|\mu|\geq s-r(B)$, the inequality
$s>r(B)$ implies (d). By {prf:ref}`thm-perron-frobenius-nonnegative` the number $s-r(B)$ is an eigenvalue of $A$. So (d) implies $s>r(B)$.

Let $A$ be an irreducible M-matrix. We choose $s>a_{ii}$ for all $i$. Then $B$ has a positive diagonal, and it is irreducible in the sense of
{prf:ref}`def-irreducible-matrix`: this is clear for $n=1$, and for $n\geq2$ it is
{prf:ref}`prop-irreducible-matrix-partition`. So $A^{-1}>0$ by the last claim of {prf:ref}`thm-nonnegative-inverses`.
:::

:::{prf:proposition} The diagonal of an M-matrix
:label: prop-diagonal-of-an-m-matrix

Let $A\in M_n(\mathbb{R})$ be a Z-matrix.

1. If $A$ is an M-matrix, then all $a_{ii}$ are positive, and the diagonal entries of $A^{-1}$ are at least $1/a_{ii}$.
1. Suppose that all $a_{ii}$ are positive, and let $D$ be the diagonal matrix with the entries $a_{ii}$. Then $A$ is an M-matrix if and only if
   $r(1_n-D^{-1}A)<1$.
:::

:::{prf:proof}
(1) Let $C=A^{-1}\geq0$. Then $a_{ii}c_{ii}=1-\sum_{j\neq i}a_{ij}c_{ji}\geq1$. Since $c_{ii}\geq0$, both factors are positive.

(2) The matrix $1_n-D^{-1}A$ has the entries $0$ on the diagonal and $-a_{ij}/a_{ii}\geq0$ for $i\neq j$. The Z-matrix $D^{-1}A$ is an M-matrix if and only if
$A$ is one, because $(D^{-1}A)^{-1}=A^{-1}D$. So the claim follows from the equivalence of (a) and (b) in
{prf:ref}`thm-characterisations-of-m-matrices` for $D^{-1}A=1_n-(1_n-D^{-1}A)$.
:::

:::{prf:corollary} Diagonally dominant M-matrices
:label: cor-diagonally-dominant-m-matrices

Let $A\in M_n(\mathbb{R})$ be a Z-matrix for which the sum of each row is nonnegative, and let $T$ be the set of the rows with a positive sum.

1. If for each $i$ there are $r\geq0$ and indices $i=i_0,i_1,\dots,i_r$ with $i_r\in T$ and $a_{i_{s-1}i_s}\neq0$ for $1\leq s\leq r$, then $A$ is an
   M-matrix. In particular this is so if $T$ contains all rows.
1. If $A$ is irreducible and $T$ is not empty, then $A$ is an M-matrix and $A^{-1}>0$.
1. A Z-matrix $C\in M_n(\mathbb{R})$ is an M-matrix if and only if there is a diagonal matrix $D$ with positive diagonal entries such that all
   sums of the rows of $CD$ are positive.
:::

:::{prf:proof}
(3) If $x$ is the column of the diagonal entries of $D$, the sums of the rows of $CD$ are the coordinates of $Cx$. So this is the equivalence of (a)
and (c) in {prf:ref}`thm-characterisations-of-m-matrices`.

(1) and (2) We have $a_{ii}\geq\sum_{j\neq i}|a_{ij}|$, with a strict inequality exactly for $i\in T$. So $A$ is invertible by
{prf:ref}`thm-weakly-diagonally-dominant-matrices`. For $\varepsilon>0$ the sums of the rows of the Z-matrix $A+\varepsilon1_n$ are positive. By (3) it
is an M-matrix. For $\varepsilon\to0$ its inverse converges to $A^{-1}$, and so $A^{-1}\geq0$. In (2) the rest follows from the last claim of
{prf:ref}`thm-characterisations-of-m-matrices`.
:::

If all sums $s_1,\dots,s_n$ of the rows of a Z-matrix are positive, its determinant is at least $s_1s_2\cdots s_n$ by
{prf:ref}`thm-nonpositive-entries-off-the-diagonal`.

(sec-m-matrices-inequalities)=
## Inequalities

:::{prf:theorem} Majorants
:label: thm-majorants-for-monotone-matrices

Let $A\in M_n(\mathbb{R})$ be monotone.

1. If $x,z\in\mathbb{R}^n$ and $|Ax|\leq Az$, then $|x|\leq z$.
1. Let $w\in\mathbb{R}^n$ be a column with $Aw>0$. Then $w>0$ and

   $$
   \|A^{-1}\|_\infty\leq\frac{\max_iw_i}{\min_i(Aw)_i} .
   $$

   If all coordinates of $Aw$ are equal, then equality holds.
:::

:::{prf:proof}
(1) We have $A(z-x)\geq0$ and $A(z+x)\geq0$. So $z-x\geq0$ and $z+x\geq0$.

(2) Let $\delta=\min_i(Aw)_i$. Then $Aw\geq\delta e$, so $w\geq\delta A^{-1}e$. All sums of the rows of $A^{-1}\geq0$ are positive, because no row of an
invertible matrix is $0$. So $w>0$, and $\|A^{-1}\|_\infty$ is the greatest coordinate of $A^{-1}e\leq\delta^{-1}w$. If $Aw=\delta e$, then
$A^{-1}e=\delta^{-1}w$.
:::

For $w=e$ this gives $\|A^{-1}\|_\infty\leq1/\min_is_i$ for a Z-matrix $A$ with the sums of rows $s_i>0$. A column $w$ with small coordinates and with
$Aw\geq e$ is called a majorant. For difference equations it is found from a function that satisfies a differential inequality, as in
{prf:ref}`ex-m-matrices-from-difference-equations`.

:::{prf:theorem} Comparison
:label: thm-comparison-of-m-matrices

Let $A\in M_n(\mathbb{R})$ be an M-matrix.

1. Let $B\in M_n(\mathbb{R})$ be a Z-matrix with $A\leq B$. Then $B$ is an M-matrix, $0\leq B^{-1}\leq A^{-1}$, and $\det B\geq\det A>0$.
1. Let $C\in M_n(\mathbb{C})$ with $|c_{ii}|\geq a_{ii}$ for all $i$ and $|c_{ij}|\leq-a_{ij}$ for all $i\neq j$. Then $C$ is
   invertible, $|C^{-1}|\leq A^{-1}$, and $|\det C|\geq\det A$.

In particular, if the comparison matrix $\langle C\rangle$ of a matrix $C\in M_n(\mathbb{C})$ is an M-matrix, then $C$ is invertible and
$|C^{-1}|\leq\langle C\rangle^{-1}$.
:::

:::{prf:proof}
(2) Let $D$ and $D'$ be the diagonal matrices with the entries $a_{ii}>0$ and $c_{ii}$, and let $G=1_n-D^{-1}A$ and $H=1_n-D'^{-1}C$. For $i\neq j$ we have
$|h_{ij}|=|c_{ij}|/|c_{ii}|\leq-a_{ij}/a_{ii}=g_{ij}$, and the diagonals of $G$ and $H$ are $0$. So $|H|\leq G$, and $r(H)\leq r(G)<1$ by
{prf:ref}`thm-monotonicity-of-the-spectral-radius`(1) and {prf:ref}`prop-diagonal-of-an-m-matrix`(2). By
{prf:ref}`thm-powers-tending-to-zero` the matrices $C=D'(1_n-H)$ and $A=D(1_n-G)$ are invertible, and

$$
|C^{-1}|=\Bigl|\sum_{k\geq0}H^kD'^{-1}\Bigr|\leq\sum_{k\geq0}G^kD^{-1}=A^{-1} .
$$

For a matrix $H$ with the eigenvalues $\mu_1,\dots,\mu_n$ and $r(H)<1$ we have

$$
-\log|\det(1_n-H)|=-\sum_i\log|1-\mu_i|=\operatorname{Re}\sum_{k\geq1}\frac1k\sum_i\mu_i^k=\operatorname{Re}\sum_{k\geq1}\frac1k\operatorname{tr}(H^k) .
$$

Since $|\operatorname{tr}(H^k)|\leq\operatorname{tr}(G^k)$, it follows that $|\det(1_n-H)|\geq|\det(1_n-G)|$. We multiply this by
$|\det D'|\geq\det D$. Since $\det A>0$ by {prf:ref}`thm-characterisations-of-m-matrices`, this gives $|\det C|\geq\det A$.

(1) If $x>0$ and $Ax>0$, then $Bx=Ax+(B-A)x>0$. So $B$ is an M-matrix by {prf:ref}`thm-characterisations-of-m-matrices`, and $\det B>0$. It satisfies
the hypothesis of (2). So $B^{-1}=|B^{-1}|\leq A^{-1}$ and $\det B\geq\det A$. The last claim is (2) for $A=\langle C\rangle$.
:::

A matrix $C\in M_n(\mathbb{C})$ for which $\langle C\rangle$ is an M-matrix is called an *H-matrix*. By
{prf:ref}`cor-diagonally-dominant-m-matrices` all strictly diagonally dominant matrices are H-matrices.

:::{prf:proposition} Submatrices, Schur complements, and elimination
:label: prop-submatrices-of-m-matrices

Let $A\in M_n(\mathbb{R})$ be an M-matrix.

1. For every nonempty $J\subseteq\{1,\dots,n\}$ the matrix $A[J]$ is an M-matrix, and $A[J]^{-1}\leq A^{-1}[J]$.
1. If $A=\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}$ with square diagonal blocks, then the Schur complement
   $S=A_{22}-A_{21}A_{11}^{-1}A_{12}$ is an M-matrix, $S\leq A_{22}$, and $S^{-1}$ is the block of $A^{-1}$ at the place of $A_{22}$.
1. $A$ has a unique LU factorisation $A=LU$, and $L$ and $U$ are M-matrices. Conversely, a Z-matrix with an LU factorisation for which all
   diagonal entries of $U$ are positive is an M-matrix.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-characterisations-of-m-matrices`(f), $A[J]$ is an M-matrix. Let $B$ arise from $A$ if all entries $a_{ij}$ with $i\neq j$
that are not in $A[J]$ are replaced by $0$. Then $A\leq B$, and $B^{-1}\leq A^{-1}$ by {prf:ref}`thm-comparison-of-m-matrices`. Since
$B^{-1}[J]=A[J]^{-1}$, the claim follows.

(2) By (1), $A_{11}^{-1}\geq0$. Since $A_{21}\leq0$ and $A_{12}\leq0$, we have $S\leq A_{22}$. So $S$ is a Z-matrix. By
{prf:ref}`thm-inverse-of-a-block-matrix` its inverse is a block of $A^{-1}\geq0$.

(3) The leading principal minors of $A$ are positive. So the factorisation exists and is unique, and all $u_{kk}$ are positive
({prf:ref}`thm-existence-and-uniqueness-of-the-lu-factorisation`). By {prf:ref}`thm-gaussian-elimination-and-the-lu-factorisation` the row $k$ of $U$ is the first row of $A$
or of a Schur complement as in (2), and the column $k$ of $L$ is the first column of this matrix divided by $u_{kk}$. So $L$ and $U$ are
Z-matrices. Their leading principal minors are positive. For the converse, $\det A[\{1,\dots,k\}]=u_{11}\cdots u_{kk}>0$ for all $k$.
:::

So Gaussian elimination for an M-matrix can be carried out without exchanges of rows. All numbers off the diagonal become smaller or stay equal,
and the diagonal entries stay positive.

:::{prf:proposition} Symmetric M-matrices
:label: prop-symmetric-m-matrices

Let $A\in M_n(\mathbb{R})$ be a Z-matrix.

1. If $A$ is symmetric, then $A$ is an M-matrix if and only if $A$ is positive definite.
1. If $A+A^{\mathsf T}$ is positive definite, then $A$ is an M-matrix.
:::

:::{prf:proof}
(1) Both properties hold if and only if the leading principal minors of $A$ are positive, by
{prf:ref}`thm-characterisations-of-m-matrices`(e) and {prf:ref}`thm-sylvester-criterion`.

(2) If $Ax=\lambda x$ with $x\in\mathbb{C}^n$ and $x\neq0$, then $0<x^*(A+A^{\mathsf T})x=2\operatorname{Re}(\lambda)\,x^*x$. So (d) in
{prf:ref}`thm-characterisations-of-m-matrices` holds.
:::

The converse of (2) is false. For $t>2$ the matrix $\begin{pmatrix}1&-t\\0&1\end{pmatrix}$ is an M-matrix, and $A+A^{\mathsf T}$ has the negative determinant
$4-t^2$.

(sec-splittings-of-matrices)=
## Splittings and iterative methods

:::{prf:definition} Splitting of a matrix
:label: def-splitting-of-a-matrix

Let $A\in M_n(\mathbb{C})$. A *splitting* of $A$ is a representation $A=M-N$ with an invertible matrix $M$. Its
*iteration matrix* is $G=M^{-1}N=1_n-M^{-1}A$. For $b\in\mathbb{C}^n$ and $x_0\in\mathbb{C}^n$ the splitting defines the sequence with

$$
Mx_{k+1}=Nx_k+b\qquad(k\geq0),
$$

that is, $x_{k+1}=Gx_k+M^{-1}b$. We say that the splitting *converges* if this sequence converges for all $b$ and $x_0$. A splitting of a real
matrix is *regular* if $M^{-1}\geq0$ and $N\geq0$, and *weakly regular* if $M^{-1}\geq0$ and $M^{-1}N\geq0$.

Suppose that all $a_{ii}$ are different from $0$, and let $A=D+L+U$ with a diagonal matrix $D$, a matrix $L$ with entries only below the diagonal,
and a matrix $U$ with entries only above the diagonal. The *Jacobi method* is given by $M=D$, the *Gauss–Seidel
method* by $M=D+L$, and the *successive over-relaxation* with the parameter $\omega\neq0$ by $M=\omega^{-1}D+L$.
:::

So the new values of the coordinates $i=1,\dots,n$ are computed from the old values by

$$
x_i^{\mathrm{new}}=\frac1{a_{ii}}\Bigl(b_i-\sum_{j\neq i}a_{ij}x_j^{\mathrm{old}}\Bigr)
$$

in the Jacobi method, and by

$$
x_i^{\mathrm{new}}=\frac1{a_{ii}}\Bigl(b_i-\sum_{j<i}a_{ij}x_j^{\mathrm{new}}-\sum_{j>i}a_{ij}x_j^{\mathrm{old}}\Bigr)
$$

in the Gauss–Seidel method. In the successive over-relaxation the right side of the second formula is multiplied by
$\omega$, and $(1-\omega)x_i^{\mathrm{old}}$ is added. For $\omega=1$ this is the Gauss–Seidel method. A step costs about as much as one
multiplication of $A$ with a column, and zeros in $A$ are left out.

:::{prf:theorem} Convergence of splittings
:label: thm-convergence-of-splittings

Let $A=M-N$ be a splitting of $A\in M_n(\mathbb{C})$ with the iteration matrix $G$.

1. The splitting converges if and only if $r(G)<1$. In this case $A$ is invertible, and the limit is $A^{-1}b$.
1. If $A$ is invertible and $x=A^{-1}b$, then $x_k-x=G^k(x_0-x)$. For every norm on $\mathbb{C}^n$ the number $r(G)$ is the maximum of
   $\limsup_{k\to\infty}\|x_k-x\|^{1/k}$ over all $x_0$.
1. If $\|G\|=q<1$ for the operator norm of a norm on $\mathbb{C}^n$, then
   $\|x_k-x\|\leq\frac{q^k}{1-q}\|x_1-x_0\|$ for all $k\geq0$.
:::

:::{prf:proof}
(2) The equations $Mx_{k+1}=Nx_k+b$ and $Mx=Nx+b$ give $x_{k+1}-x=G(x_k-x)$. So $\|x_k-x\|^{1/k}\leq\|G^k\|^{1/k}\|x_0-x\|^{1/k}$, and the limit superior is at most
$r(G)$ by {prf:ref}`prop-spectral-radius`. If $x_0-x$ is an eigenvector for an eigenvalue of the absolute value $r(G)$, then
$\|x_k-x\|=r(G)^k\|x_0-x\|$, and it is $r(G)$.

(1) If $r(G)<1$, then $A=M(1_n-G)$ is invertible, and $G^k(x_0-x)\to0$ by {prf:ref}`thm-powers-tending-to-zero`. Conversely, suppose that the splitting
converges. For $x_0=0$ we have $x_1=M^{-1}b$ and $x_{k+1}-x_k=G^k(x_1-x_0)=G^kM^{-1}b$. This tends to $0$ for all $b$. So
$G^ky\to0$ for all $y\in\mathbb{C}^n$, and $r(G)<1$ by {prf:ref}`thm-powers-tending-to-zero`.

(3) We have $x_0-x=(x_0-x_1)+G(x_0-x)$, so $(1-q)\|x_0-x\|\leq\|x_1-x_0\|$. Now (2) gives the claim.
:::

:::{prf:theorem} Regular splittings
:label: thm-regular-splittings

Let $A=M-N$ be a weakly regular splitting of $A\in M_n(\mathbb{R})$ with the iteration matrix $G$.

1. We have $r(G)<1$ if and only if $A$ is monotone.
1. If $A$ is monotone, then $A^{-1}N\geq0$ and

   $$
   r(G)=\frac{r(A^{-1}N)}{1+r(A^{-1}N)} .
   $$
:::

:::{prf:proof}
(1) If $r(G)<1$, then $A^{-1}=(1_n-G)^{-1}M^{-1}=\sum_{k\geq0}G^kM^{-1}\geq0$. Conversely, let $A^{-1}\geq0$. Since $M^{-1}=(1_n-G)A^{-1}$, we have for all $k$

$$
\sum_{0\leq i<k}G^iM^{-1}=(1_n-G^k)A^{-1}\leq A^{-1} .
$$

For each index $m$ there is an index $l$ such that the entry of $M^{-1}$ at $(m,l)$ is positive, because $M^{-1}$ is invertible. So for all $j$ the sums
$\sum_{i<k}(G^i)_{jm}$ are bounded by the quotient of the entries of $A^{-1}$ at $(j,l)$ and of $M^{-1}$ at $(m,l)$. Hence the series
$\sum_kG^k$ of nonnegative matrices converges, and $r(G)<1$ by {prf:ref}`thm-powers-tending-to-zero`.

(2) We have $A^{-1}N=(1_n-G)^{-1}M^{-1}N=(1_n-G)^{-1}G=\sum_{k\geq1}G^k\geq0$. By {prf:ref}`thm-schur-triangular-form` we can assume that $G$ is
triangular. So the eigenvalues of $A^{-1}N$ are the numbers $\mu/(1-\mu)$ for the eigenvalues $\mu$ of $G$. Let $r=r(G)$. Then
$|\mu/(1-\mu)|\leq|\mu|/(1-|\mu|)\leq r/(1-r)$, and for $\mu=r$, which is an eigenvalue by {prf:ref}`thm-perron-frobenius-nonnegative`, we have equality. So
$r(A^{-1}N)=r/(1-r)$.
:::

:::{prf:theorem} Comparison of regular splittings
:label: thm-comparison-of-regular-splittings

Let $A\in M_n(\mathbb{R})$ be monotone, and let $A=M_1-N_1=M_2-N_2$ be weakly regular splittings with $N_1\leq N_2$ and the iteration matrices $G_1$ and
$G_2$. Then $r(G_1)\leq r(G_2)<1$. If moreover both splittings are regular, $A^{-1}>0$, and $N_1\neq N_2$, then $r(G_1)<r(G_2)$.
:::

:::{prf:proof}
Let $P_i=A^{-1}N_i$. By {prf:ref}`thm-regular-splittings`(2), $0\leq P_1\leq P_2$. So $r(P_1)\leq r(P_2)$ by
{prf:ref}`thm-monotonicity-of-the-spectral-radius`(1). The function $t\mapsto t/(1+t)$ is strictly increasing on $[0,\infty[$. This proves the first claim.

Under the additional hypotheses every column of $P_2$ and every column of $P_2-P_1=A^{-1}(N_2-N_1)$ is $0$ or positive, and $P_2-P_1$ has a positive column.
Let $J$ be the set of the indices of the positive columns of $P_2$. The columns of $P_1$ and $P_2$ with an index outside $J$ are $0$. So the eigenvalues of $P_i$ that
are different from $0$ are those of $P_i[J]$, and $r(P_i)=r(P_i[J])$. Now $P_2[J]>0$, $0\leq P_1[J]\leq P_2[J]$, and $P_1[J]\neq P_2[J]$. By
{prf:ref}`thm-monotonicity-of-the-spectral-radius`(2), $r(P_1[J])<r(P_2[J])$.
:::

:::{prf:corollary} Classical iterative methods for M-matrices
:label: cor-jacobi-and-gauss-seidel-for-m-matrices

Let $A\in M_n(\mathbb{R})$ be an M-matrix.

1. Let $M\geq A$ be a Z-matrix. Then $M$ is an M-matrix, and $A=M-(M-A)$ is a regular splitting that converges.
1. The Jacobi method, the Gauss–Seidel method, and the successive over-relaxation with $0<\omega\leq1$ converge. If
   $G_{\mathrm J}$ and $G_\omega$ are the iteration matrices, then $r(G_1)\leq r(G_{\mathrm J})<1$, and $r(G_{\omega'})\leq r(G_\omega)$ for
   $0<\omega\leq\omega'\leq1$.
1. If $A$ is irreducible and $n\geq2$, then $r(G_1)<r(G_{\mathrm J})$.
:::

:::{prf:proof}
(1) follows from {prf:ref}`thm-comparison-of-m-matrices`(1) and {prf:ref}`thm-regular-splittings`(1).

(2) By {prf:ref}`prop-diagonal-of-an-m-matrix` the diagonal $D$ is positive, and $L\leq0$ and $U\leq0$. The matrices $D$ and $\omega^{-1}D+L$ for $0<\omega\leq1$ are
Z-matrices that are $\geq A$. The matrices $N$ of the splittings are $-L-U$ for the Jacobi method and $(\omega^{-1}-1)D-U$ for the
others. For $\omega=1$ the latter is at most $-L-U$, and it decreases if $\omega$ increases. So the claims follow from
{prf:ref}`thm-comparison-of-regular-splittings`.

(3) We have $A^{-1}>0$ by {prf:ref}`thm-characterisations-of-m-matrices`. Since $A$ is irreducible and $n\geq2$, the last row of $L$ is not $0$. So
$-U\neq-L-U$.
:::

:::{prf:theorem} Diagonally dominant matrices
:label: thm-jacobi-and-gauss-seidel-for-dominant-matrices

Let $A\in M_n(\mathbb{C})$.

1. If $\langle A\rangle$ is an M-matrix, then the Jacobi method and the Gauss–Seidel method for $A$ converge, and the spectral radii of their
   iteration matrices are at most those for $\langle A\rangle$.
1. In particular both methods converge if $|a_{ii}|>\sum_{j\neq i}|a_{ij}|$ for all $i$, or if $|a_{jj}|>\sum_{i\neq j}|a_{ij}|$ for all $j$, or if $A$ is
   irreducible and $|a_{ii}|\geq\sum_{j\neq i}|a_{ij}|$ for all $i$, with a strict inequality for at least one $i$.
1. Let all $a_{ii}$ be different from $0$, and let $q=\max_i\sum_{j\neq i}|a_{ij}|/|a_{ii}|<1$. Then the iteration matrices satisfy $\|G_{\mathrm J}\|_\infty=q$ and
   $\|G_1\|_\infty\leq q$.
:::

:::{prf:proof}
(1) Let $A=D+L+U$. Then $\langle A\rangle=|D|-|L|-|U|$. The iteration matrix of the Jacobi method for $\langle A\rangle$ is $|D|^{-1}(|L|+|U|)=|G_{\mathrm J}|$. Since
$\langle D+L\rangle=|D|-|L|\geq\langle A\rangle$, {prf:ref}`thm-comparison-of-m-matrices` shows that $\langle D+L\rangle$ is an M-matrix and that
$|(D+L)^{-1}|\leq\langle D+L\rangle^{-1}$. So $|G_1|=|(D+L)^{-1}U|\leq(|D|-|L|)^{-1}|U|$, and this is the iteration matrix of the Gauss–Seidel method for
$\langle A\rangle$. Now {prf:ref}`thm-monotonicity-of-the-spectral-radius`(1) and {prf:ref}`cor-jacobi-and-gauss-seidel-for-m-matrices`(2) give the
claim.

(2) In each case $\langle A\rangle$ or its transpose is an M-matrix by {prf:ref}`cor-diagonally-dominant-m-matrices`.

(3) The sums of the rows of $|G_{\mathrm J}|$ are the numbers $\sum_{j\neq i}|a_{ij}|/|a_{ii}|$. Let $\|x\|_\infty\leq1$ and $y=G_1x$. Then
$a_{ii}y_i=-\sum_{j<i}a_{ij}y_j-\sum_{j>i}a_{ij}x_j$. If $|y_j|\leq q$ for all $j<i$, it follows that
$|a_{ii}||y_i|\leq\sum_{j\neq i}|a_{ij}|\leq q|a_{ii}|$. So $|y_i|\leq q$ for all $i$ by induction.
:::

:::{prf:theorem} Positive definite matrices
:label: thm-iterations-for-positive-definite-matrices

Let $A\in M_n(\mathbb{C})$ be Hermitian.

1. Let $A=M-N$ be a splitting such that $M+M^*-A$ is positive definite. Then it converges if and only if $A$ is positive definite. In this case
   the numbers $(x_k-x)^*A(x_k-x)$ with $x=A^{-1}b$ decrease strictly as long as $x_k\neq x$.
1. Let all $a_{ii}$ be positive, and let $0<\omega<2$. Then the successive over-relaxation with the parameter $\omega$ converges if and only if $A$ is
   positive definite. In particular this holds for the Gauss–Seidel method.
1. Let $A$ be positive definite, and let $D$ be its diagonal. Then the Jacobi method converges if and only if $2D-A$ is positive
   definite.
1. For every matrix in $M_n(\mathbb{C})$ without zeros on the diagonal and for every real $\omega\neq0$ the iteration matrix of the successive
   over-relaxation satisfies $r(G_\omega)\geq|1-\omega|$. So the method does not converge if $\omega<0$ or $\omega\geq2$.
:::

:::{prf:proof}
(1) Let $Q=M+M^*-A$. For $y\in\mathbb{C}^n$ let $z=(1_n-G)y=M^{-1}Ay$. Then $Ay=Mz$, $y^*A=z^*M^*$, and $Gy=y-z$. So

$$
y^*Ay-(Gy)^*A(Gy)=z^*Ay+y^*Az-z^*Az=z^*(M+M^*-A)z=z^*Qz .
$$

Let $A$ be positive definite, and let $Gy=\lambda y$ with $y\neq0$. Then $z\neq0$, because $A$ is invertible, and $(1-|\lambda|^2)\,y^*Ay=z^*Qz>0$. So
$|\lambda|<1$, and $r(G)<1$. The formula for $y=x_k-x$ gives the last claim. Conversely, let $r(G)<1$, and suppose that $y^*Ay\leq0$ for some
$y\neq0$. Since $1$ is not an eigenvalue of $G$, we have $z\neq0$, and $(Gy)^*A(Gy)<y^*Ay\leq0$. By the formula the numbers $(G^ky)^*A(G^ky)$ do not increase
with $k$. So they do not tend to $0$. But $G^ky\to0$, a contradiction.

(2) Here $M=\omega^{-1}D+L$ and $U=L^*$. So $M+M^*-A=(2\omega^{-1}-1)D$ is positive definite, and (1) applies.

(3) If $2D-A$ is positive definite, (1) applies with $M=D$. Conversely, suppose that $r(G)<1$ for $G=1_n-D^{-1}A$. The matrix
$H=D^{1/2}GD^{-1/2}=1_n-D^{-1/2}AD^{-1/2}$ is Hermitian and similar to $G$. So its eigenvalues are greater than $-1$, and $1_n+H$ is positive definite. Hence
$D^{1/2}(1_n+H)D^{1/2}=2D-A$ is positive definite.

(4) The matrices $M=\omega^{-1}D+L$ and $N=(\omega^{-1}-1)D-U$ are triangular. So
$\det G_\omega=\det N/\det M=(1-\omega)^n$, and this is the product of the eigenvalues of $G_\omega$.
:::

For example, let $A\in M_3(\mathbb{R})$ have the entries $1$ on the diagonal and $a$ off the diagonal. It is positive definite if and only if
$-\frac12<a<1$, since its eigenvalues are $1+2a$ and $1-a$. So for these $a$ the Gauss–Seidel method converges. The Jacobi method converges only for
$|a|<\frac12$, because its iteration matrix has the eigenvalues $-2a$ and $a$.

:::{prf:example} Difference equations
:label: ex-m-matrices-from-difference-equations

Let $n\geq1$ and $h=1/(n+1)$.

1. Let $L_n$ have the entries $2$ on the diagonal, $-1$ at $(i,j)$ with $|i-j|=1$, and $0$ elsewhere. It is irreducible, and the sums of its rows are
   nonnegative and not all $0$. By {prf:ref}`cor-diagonally-dominant-m-matrices` it is an M-matrix, and $L_n^{-1}>0$. The matrix $A=h^{-2}L_n$ replaces
   $-u''$ on $]0,1[$ with $u(0)=u(1)=0$. Let $w_i=\frac12ih(1-ih)$. Then $Aw=e$, and $\|A^{-1}\|_\infty=\max_iw_i\leq\frac18$ for every $n$ by
   {prf:ref}`thm-majorants-for-monotone-matrices`.

   The iteration matrix of the Jacobi method is $1_n-\frac12L_n$. By {prf:ref}`ex-condition-number-of-second-differences` its eigenvalues are the numbers
   $1-2\sin^2\frac{k\pi}{2(n+1)}=\cos\frac{k\pi}{n+1}$ for $1\leq k\leq n$. In the Gauss–Seidel method, a number $\lambda=\sigma^2\neq0$ is an
   eigenvalue of the iteration matrix if and only if there is $x\neq0$ with $\lambda(2x_i-x_{i-1})=x_{i+1}$ for $1\leq i\leq n$, where $x_0=x_{n+1}=0$. With
   $x_i=\sigma^iy_i$ this says that $2\sigma y_i=y_{i-1}+y_{i+1}$, so that $\sigma$ is an eigenvalue of the iteration matrix of the Jacobi method. Hence

   $$
   r(G_{\mathrm J})=\cos\frac\pi{n+1},\qquad r(G_1)=\cos^2\frac\pi{n+1} .
   $$

   Both are close to $1$ for large $n$, and the Gauss–Seidel method needs half as many steps as the Jacobi method for the same
   reduction of the error.
1. Let $\varepsilon,\beta>0$. To replace $-\varepsilon u''+\beta u'$ on $]0,1[$ with $u(0)=u(1)=0$ by a tridiagonal matrix, one can use for $u'$ the
   central quotient $(u_{i+1}-u_{i-1})/(2h)$ or the quotient $(u_i-u_{i-1})/h$. The entries at $(i,i-1)$, $(i,i)$, and $(i,i+1)$ are

   $$
   -\frac\varepsilon{h^2}-\frac\beta{2h},\quad\frac{2\varepsilon}{h^2},\quad-\frac\varepsilon{h^2}+\frac\beta{2h}\qquad\text{or}\qquad
   -\frac\varepsilon{h^2}-\frac\beta h,\quad\frac{2\varepsilon}{h^2}+\frac\beta h,\quad-\frac\varepsilon{h^2} .
   $$

   The second matrix is an M-matrix for every $h$. For $n\geq2$ the first one is an M-matrix if and only if $\beta h\leq2\varepsilon$, because otherwise it is not
   a Z-matrix. In fact, for a Z-matrix of this kind all sums of rows are nonnegative, the first one is positive, and the entries at $(i,i-1)$ are
   not $0$. So {prf:ref}`cor-diagonally-dominant-m-matrices`(1) applies. Let $n\geq2$, let $A$ be one of these M-matrices, and let $w_i=ih$. Then
   $(Aw)_i=\beta$ for $i<n$ and $(Aw)_n\geq\beta$. So $\|A^{-1}\|_\infty\leq1/\beta$, and this bound does not depend on $\varepsilon$ and $h$.
1. For the grid of the points $(ih,jh)$ with $1\leq i,j\leq n$ let $A\in M_{n^2}(\mathbb{R})$ be the matrix with

   $$
   (Au)_{ij}=h^{-2}(4u_{ij}-u_{i-1,j}-u_{i+1,j}-u_{i,j-1}-u_{i,j+1}),
   $$

   where $u_{ij}=0$ for the points on the boundary of the unit square. It replaces the operator $-\partial_1^2-\partial_2^2$. As in (1), it is an irreducible
   symmetric M-matrix, and so it is positive definite. For $w_{ij}=\frac12ih(1-ih)$ we have $Aw\geq e$, and therefore $\|A^{-1}\|_\infty\leq\frac18$.
:::

% history

Ostrowski introduced the M-determinants in 1937, in a paper on lower bounds for determinants (pp.
69–72 of {cite}`Ostrowski1937`). His definition asks that the principal minors be nonnegative, and
he proved that the inverse is nonnegative and that the inverses and determinants can be compared
as in {prf:ref}`thm-comparison-of-m-matrices`. The list of most of the equivalent conditions in
{prf:ref}`thm-characterisations-of-m-matrices` follows Fiedler and Pták, who call most of it
essentially known (Section 4, pp. 386–389 of {cite}`FiedlerPtak1962`). Textbooks start from the
nonnegative inverse (Section 1.10, pp. 29–32 of {cite}`Saad2003`; Section 1.12, pp. 29–30 of
{cite}`QuarteroniSaccoSaleri2000`). {prf:ref}`cor-diagonally-dominant-m-matrices`(1) and its
converse are in a paper of Azimzadeh, who dates the corollary itself to 1964 at the latest
(Theorem 2.24 and Remark 2.25 of {cite}`Azimzadeh2019`). Majorants are used in lecture notes of
John on convection-dominated problems (Lemma 5.22 and Remark 5.23, pp. 71–72 of {cite}`John2021`).

The history of the iterative methods is told by Ostrowski (pp. 176–181 of {cite}`Ostrowski1956`).
Gauss used to change one coordinate after the other, and he chose the coordinate with the greatest
correction. Jacobi published his method in 1845. Seidel proved in 1874 the convergence of a method
for symmetric definite matrices that changes one coordinate at a time, but he did not recommend to
run through the coordinates in a fixed cyclic order. This cyclic method, which is now named after
Gauss and Seidel, was discussed by Nekrasov in 1884. Mehmke and Nekrasov found the criteria with
the sums of the rows and columns in 1892. Ostrowski showed that the Jacobi method and the
Gauss–Seidel method converge for all matrices with given absolute values of the entries if and
only if these matrices are H-matrices (Satz II to Satz IV, pp. 183–184 of {cite}`Ostrowski1956`).
He remarks that his proof of the necessity could be shortened by a theorem of Stein and Rosenberg
of 1948 (p. 183, note 5 of {cite}`Ostrowski1956`).
That convergence forces a symmetric matrix with positive diagonal to be positive definite was
proved by Reich in 1949, and Ostrowski gave a simpler proof for more general methods, also with
relaxation factors between $0$ and $2$ (pp. 1–5 of {cite}`Ostrowski1952`). The comparison of two regular splittings is attributed to a book of Varga
(pp. 170 and 185 of {cite}`SeidmanSchneiderArav2005`). Theorems on the successive over-relaxation,
in part without proofs, are in the textbooks (Theorem 4.10, p. 122 of {cite}`Saad2003`; Sections 4.2.1 to 4.2.3, pp.
127–131 of {cite}`QuarteroniSaccoSaleri2000`).

% formalisation-note

Mathlib has no definition of M-matrices at this commit. Its file
`Mathlib/LinearAlgebra/Matrix/ZMatrix.lean` contains a bound for the eigenvalues of matrices $A$
without positive entries off the diagonal for which $DA$ is positive definite with a positive
diagonal matrix $D$. Tau Ceti (by the Tau Ceti contributors) has the criterion with the
spectral radius in `TauCeti/LinearAlgebra/Matrix/PerronFrobenius/NeumannSeries.lean`, regular and
weakly regular splittings in `TauCeti/Analysis/Matrix/WeakRegularSplitting.lean`, and the methods
of Jacobi and of Gauss and Seidel with the successive over-relaxation in
`TauCeti/Analysis/Matrix/JacobiSOR.lean` and in the directory with the same name. Symmetric
Z-matrices that are not positive definite are treated in
`TauCeti/LinearAlgebra/Matrix/ZMatrix.lean`. The characterisations by minors and by positive columns, the comparison theorems, and the formula for
the spectral radius of a regular splitting were not found.
