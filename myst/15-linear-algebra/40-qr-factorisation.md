(sec-qr-factorisation)=
# QR factorisation

A QR factorisation writes a matrix as the product of a matrix $Q$ with orthonormal columns and an upper triangular matrix $R$. It
contains the result of the orthogonalisation of the columns. For example,

$$
A=\begin{pmatrix}1&3\\2&3\\2&0\end{pmatrix}=
\frac13\begin{pmatrix}1&2\\2&1\\2&-2\end{pmatrix}\begin{pmatrix}3&3\\0&3\end{pmatrix}.
$$

The first column of $A$ has the length $3$, and division by $3$ gives the first column $q_1$ of $Q$. The inner product of the second column
with $q_1$ is $3$, and the difference of the second column and $3q_1$ is $(2,1,-2)$, which has the length $3$ again. The factorisation solves
the least squares problem for $Ax=b$. For $b=(6,3,3)$ one has $Q^{\mathsf T}b=(6,3)$, and the solution of the
triangular system $3x_1+3x_2=6$, $3x_2=3$ is $x=(1,1)$. So no vector of the form $Ax$ is closer to $b$ than $(4,5,2)$, and the distance is $3$.

In practice the columns are not orthogonalised one after another. Instead $A$ is multiplied by reflections or rotations that make it triangular.
These do not change lengths, and therefore rounding errors do not grow.

This page contains the following statements.

* {prf:ref}`def-qr-factorisation` and {prf:ref}`thm-existence-and-uniqueness-of-the-qr-factorisation`: QR factorisations, their
  existence, and their uniqueness.
* {prf:ref}`prop-qr-factorisation-gram-schmidt-and-cholesky`: the relation with the Gram–Schmidt process and with the
  Cholesky factorisation.
* {prf:ref}`def-householder-reflection` and {prf:ref}`prop-properties-of-householder-reflections`: Householder
  reflections.
* {prf:ref}`thm-qr-factorisation-by-reflections`: the computation by reflections, and the number of operations.
* {prf:ref}`prop-givens-rotations`: the computation by rotations, and Hessenberg matrices.
* {prf:ref}`thm-unitary-matrices-as-products-of-reflections`: unitary matrices as products of reflections.
* {prf:ref}`thm-least-squares-by-qr-factorisation` and {prf:ref}`thm-perturbation-of-least-squares-solutions`: the least squares
  problem, and the change of its solution.
* {prf:ref}`thm-qr-factorisation-with-column-pivoting`: pivoting of columns, rank, and singular values.
* {prf:ref}`lem-rounding-errors-of-a-reflection` and {prf:ref}`thm-backward-error-of-qr-by-reflections`: rounding errors of the
  computation by reflections.
* {prf:ref}`thm-modified-gram-schmidt`: the modified Gram–Schmidt process, and its rounding errors.
* {prf:ref}`ex-loss-of-orthogonality`: a matrix for which the Gram–Schmidt process fails.
* {prf:ref}`thm-sensitivity-of-the-qr-factorisation`: the derivatives of $Q$ and $R$.

**Conventions.** $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $m,n\geq1$. On $\mathbb{F}^n$ we use the inner product
$\langle x,y\rangle=y^*x$ and the Euclidean norm $\|x\|$, and $\|A\|$ is the operator norm of a matrix for these norms, that is, its greatest
singular value $s_1(A)$. The Frobenius norm is $\|A\|_F=(\sum_{i,j}|a_{ij}|^2)^{1/2}$, and $\|A\|\leq\|A\|_F\leq\sqrt n\,\|A\|$ for a matrix with $n$
columns. The unit matrix is $1_n$, and $e_1,\dots,e_n$ are its columns. So $Ae_j$ is the column $j$ of $A$. A matrix $R\in M_{m,n}(\mathbb{F})$ is *upper trapezoidal*
if $r_{ij}=0$ for $i>j$. For $m=n$ this means upper triangular. If $A\in M_{m,n}(\mathbb{F})$ has the rank $n$, let
$\kappa(A)=s_1(A)/s_n(A)$. For $m=n$ this is the condition number $\kappa_2(A)$
({prf:ref}`prop-properties-of-the-condition-number`(3)). An *operation* is an addition, subtraction, multiplication, or division of
two numbers, or a square root. Changes of sign and comparisons are not counted.

(sec-qr-existence-and-uniqueness)=
## Existence and uniqueness

:::{prf:definition} QR factorisation
:label: def-qr-factorisation

Let $A\in M_{m,n}(\mathbb{F})$. A *QR factorisation* of $A$ is a pair of a unitary matrix $Q\in M_m(\mathbb{F})$ and an upper trapezoidal
matrix $R\in M_{m,n}(\mathbb{F})$ with $A=QR$. If $m\geq n$, a *reduced QR factorisation* of $A$ is a pair of a matrix
$Q\in M_{m,n}(\mathbb{F})$ with $Q^*Q=1_n$ and an upper triangular matrix $R\in M_n(\mathbb{F})$ with $A=QR$.
:::

The condition $Q^*Q=1_n$ says that the columns of $Q$ are orthonormal. For $m=n$ the two notions agree.

:::{prf:theorem} Existence and uniqueness
:label: thm-existence-and-uniqueness-of-the-qr-factorisation

Let $A\in M_{m,n}(\mathbb{F})$.

1. $A$ has a QR factorisation in which all entries $r_{ii}$ with $i\leq\min(m,n)$ are nonnegative real numbers. If $m\geq n$, the first $n$
   columns of $Q$ and the first $n$ rows of $R$ form a reduced QR factorisation, and every reduced QR factorisation is obtained in this way
   from a QR factorisation.
1. Let $m\geq n$, and let $A=QR$ be a reduced QR factorisation. Then $A$ and $R$ have the same rank. So $A$ has the rank $n$ if and only if
   $r_{ii}\neq0$ for all $i$. In this case the first $k$ columns of $A$ and the first $k$ columns of $Q$ span the same subspace for $1\leq k\leq n$.
1. If $A$ has the rank $n$, there is exactly one reduced QR factorisation $A=QR$ in which all $r_{ii}$ are positive real numbers. The
   other reduced QR factorisations are $A=(QD)(D^*R)$ with the diagonal unitary matrices $D\neq1_n$.
:::

:::{prf:proof}
(1) Let $a_1,\dots,a_n$ be the columns of $A$. There are subspaces $W_0\subseteq W_1\subseteq\dots\subseteq W_m=\mathbb{F}^m$ with
$\dim W_k=k$ such that $a_1,\dots,a_k\in W_k$ for $k\leq\min(m,n)$. In fact, if $W_{k-1}$ has been found, the dimension of
$W_{k-1}+\mathbb{F}a_k$ is at most $k$, and $W_k$ can be any subspace of dimension $k$ that contains it. We choose a unit vector $q_k\in W_k$
that is orthogonal to $W_{k-1}$. Then $q_1,\dots,q_k$ is an orthonormal basis of $W_k$, and $a_j=\sum_{i\leq\min(j,m)}r_{ij}q_i$ with numbers
$r_{ij}$. This is $A=QR$. If $q_i$ is multiplied by a number $c$ with $|c|=1$ and the row $i$ of $R$ by $\overline c$, the product does not change,
and so we can have $r_{ii}\geq0$.

Let $m\geq n$. In a QR factorisation the rows of $R$ below the row $n$ are $0$, and so the first $n$ columns of $Q$ and the first $n$ rows of $R$
have the product $A$. Conversely, the columns of the matrix $Q$ of a reduced factorisation can be extended to an orthonormal basis of
$\mathbb{F}^m$ ({prf:ref}`prop-finite-orthonormal-bases`(3)), and $R$ can be extended by rows that are $0$.

(2) The map $y\mapsto Qy$ is injective, because $\|Qy\|=\|y\|$. So the rank of $QR$ is the rank of $R$, and $R$ is invertible if and only if its diagonal
entries are not $0$. Since $a_j=\sum_{i\leq j}r_{ij}q_i$, the span of $a_1,\dots,a_k$ is contained in that of $q_1,\dots,q_k$. If $A$ has the rank
$n$, both have the dimension $k$.

(3) By (1) there is a reduced factorisation with $r_{ii}\geq0$, and $r_{ii}>0$ by (2). In every such factorisation $A^*A=R^*Q^*QR=R^*R$, and $R^*$ is
lower triangular with a positive diagonal. So $R^*$ is the factor in the Cholesky factorisation of $A^*A$
({prf:ref}`thm-cholesky-factorisation`), which is unique, and $Q=AR^{-1}$. Let $A=Q'R'$ be another reduced factorisation, and let $D$ be the diagonal matrix with the entries
$\overline{r'_{ii}}/|r'_{ii}|$. Then $A=(Q'D^*)(DR')$ has a positive diagonal. So $Q'=QD$ and $R'=D^*R$. For $D\neq1_n$ this is different from $(Q,R)$.
:::

If the rank of $A$ is smaller than $n$, the factors are not unique even if $r_{ii}\geq0$ is required, and the columns of $Q$ need not contain an
orthonormal basis of the image of $A$. For example,

$$
\begin{pmatrix}0&1\\0&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}\begin{pmatrix}0&1\\0&1\end{pmatrix}.
$$

This is repaired by an exchange of columns ({prf:ref}`thm-qr-factorisation-with-column-pivoting`).

:::{prf:proposition} Gram–Schmidt process and Cholesky factorisation
:label: prop-qr-factorisation-gram-schmidt-and-cholesky

Let $A\in M_{m,n}(\mathbb{F})$ have the rank $n$, let $A=QR$ be the reduced QR factorisation with positive diagonal entries $r_{ii}$, and let $a_j$ and
$q_j$ be the columns of $A$ and $Q$.

1. The Gram–Schmidt process for $a_1,\dots,a_n$ gives the orthonormal vectors $q_1,\dots,q_n$. We have $r_{ij}=q_i^*a_j$ for $i\leq j$,
   and $r_{jj}$ is the distance of $a_j$ from the span of $a_1,\dots,a_{j-1}$. In particular $r_{jj}\leq\|a_j\|$.
1. The Cholesky factorisation of $A^*A$ is $A^*A=LL^*$ with $L=R^*$.
1. If $m=n$, then $|\det A|=r_{11}r_{22}\cdots r_{nn}$.
:::

:::{prf:proof}
(1) The formula for $r_{ij}$ is $R=Q^*A$. Let $V$ be the span of $a_1,\dots,a_{j-1}$. This is also the span of $q_1,\dots,q_{j-1}$
({prf:ref}`thm-existence-and-uniqueness-of-the-qr-factorisation`(2)). In
$a_j=\sum_{i<j}r_{ij}q_i+r_{jj}q_j$ the sum is in $V$, and $r_{jj}q_j$ is orthogonal to $V$. So $r_{jj}q_j$ is the difference of $a_j$ and its orthogonal
projection to $V$, and its norm $r_{jj}$ is the distance of $a_j$ from $V$. The vector $u_j$ of {prf:ref}`thm-gram-schmidt` is also orthogonal to $V$,
and $a_j-u_j\in V$. So $u_j=r_{jj}q_j$, and $u_j/\|u_j\|=q_j$.

(2) This was shown in the proof of {prf:ref}`thm-existence-and-uniqueness-of-the-qr-factorisation`(3).

(3) $|\det Q|=1$ because $Q^*Q=1_n$, and $\det R=r_{11}\cdots r_{nn}$.
:::

Items (1) and (3) give $|\det A|\leq\|a_1\|\cdots\|a_n\|$. This is Hadamard's inequality
({prf:ref}`thm-hadamard-determinant-inequality`).

(sec-qr-reflections-and-rotations)=
## Reflections and rotations

:::{prf:definition} Householder reflection
:label: def-householder-reflection

Let $v\in\mathbb{F}^m$ with $v\neq0$. The matrix

$$
H_v=1_m-\frac2{v^*v}\,vv^*
$$

is the *Householder reflection* for $v$.
:::

For $c\neq0$ we have $H_{cv}=H_v$, and for $\|v\|=1$ this is the reflection $1_m-2vv^*$ of {prf:ref}`thm-reduction-to-bidiagonal-form`. The matrix $H_v$ is never
formed. The product $H_vb=b-\frac{2v^*b}{v^*v}\,v$ needs only one inner product and the subtraction of a multiple of $v$.

:::{prf:proposition} Properties of Householder reflections
:label: prop-properties-of-householder-reflections

Let $m\geq1$.

1. Every Householder reflection $H_v$ is unitary and Hermitian, $H_v^2=1_m$, and $\det H_v=-1$. We have $H_vv=-v$, and $H_vx=x$ if and only if $v^*x=0$.
1. Let $x,y\in\mathbb{F}^m$ with $x\neq y$. There is a Householder reflection $H_v$ with $H_vx=y$ if and only if $\|x\|=\|y\|$ and $y^*x$ is real. In
   this case $v=x-y$ has this property, and it is the only vector up to multiplication by non-zero numbers.
1. Let $x\in\mathbb{F}^m$ with $x\neq0$, let $\omega\in\mathbb{F}$ with $|\omega|=1$ and $x_1=\omega|x_1|$, and let $v=x+\omega\|x\|e_1$. Then

   $$
   H_vx=-\omega\|x\|e_1,\qquad v_1=\omega\bigl(|x_1|+\|x\|\bigr),\qquad\tfrac12v^*v=\|x\|\,|v_1| .
   $$
:::

:::{prf:proof}
(1) $H_v$ is Hermitian, and $H_v^2=1_m-\frac4{v^*v}vv^*+\frac4{(v^*v)^2}v(v^*v)v^*=1_m$. So $H_v$ is unitary. We have $H_vv=v-2v=-v$, and
$x-H_vx=\frac{2v^*x}{v^*v}v$ is $0$ if and only if $v^*x=0$. So $H_v$ has the eigenvalue $-1$ once and the eigenvalue $1$ with multiplicity $m-1$, and
$\det H_v=-1$.

(2) If $H_vx=y$, then $\|y\|=\|x\|$, the number $y^*x=x^*H_vx$ is real because $H_v$ is Hermitian, and $x-y=\frac{2v^*x}{v^*v}v$ is a multiple of $v$, which is
not $0$. Conversely, let $\|x\|=\|y\|$, let $y^*x$ be real, and let $v=x-y$. Then $v^*v=2\|x\|^2-2y^*x$ and $v^*x=\|x\|^2-y^*x$. So
$2v^*x=v^*v$ and $H_vx=x-v=y$.

(3) Let $y=-\omega\|x\|e_1$. Then $\|y\|=\|x\|$, and $y^*x=-\overline\omega\|x\|x_1=-\|x\|\,|x_1|$ is real. Since $v=x-y$ has the first component
$\omega(|x_1|+\|x\|)\neq0$, we have $x\neq y$, and (2) gives $H_vx=y$. By the calculation in (2), $\frac12v^*v=\|x\|^2+\|x\|\,|x_1|=\|x\|\,|v_1|$.
:::

The choice of $\omega$ in (3) matters for rounded numbers. In $v_1$ two nonnegative numbers are added, and no digits are lost. The vector
$x-\omega\|x\|e_1$ would also give a multiple of $e_1$ if it is not $0$, but its first component $\omega(|x_1|-\|x\|)$ can be the difference of two numbers that are nearly equal.

:::{prf:theorem} QR factorisation by reflections
:label: thm-qr-factorisation-by-reflections

Let $A\in M_{m,n}(\mathbb{F})$ and $p=\min(m-1,n)$. Let $A_1=A$, and for $k=1,\dots,p$ let $x_k\in\mathbb{F}^{m-k+1}$ be the part of the column
$k$ of $A_k$ that begins with the row $k$. If $x_k=0$, let $H_k=1_m$. Otherwise let $v_k$ be the vector of
{prf:ref}`prop-properties-of-householder-reflections`(3) for $x_k$, and let $H_k$ be the matrix with the diagonal blocks $1_{k-1}$ and $H_{v_k}$. Let
$A_{k+1}=H_kA_k$.

1. $R=A_{p+1}$ is upper trapezoidal, the matrix $Q=H_1H_2\cdots H_p$ is unitary, and $A=QR$.
1. Let $A$ be real and $m\geq n$. Then $R$, the vectors $v_k$, and the numbers $h_k=\frac12v_k^*v_k$ are computed with at most

   $$
   2mn^2-\tfrac23n^3+n^2+\tfrac53n
   $$

   operations, if $H_{v_k}b$ is computed as $b-\bigl((v_k^*b)/h_k\bigr)v_k$. For $b\in\mathbb{R}^m$ each of the products $Q^{\mathsf T}b$ and $Qb$ needs at most
   $4mn-2n^2+2n$ further operations.
:::

:::{prf:proof}
(1) We show by induction that the first $k-1$ columns of $A_k$ have only zeros below the diagonal. Let this be true for $k\leq p$. The multiplication by $H_k$ does not change the
first $k-1$ rows. In the other rows, the first $k-1$ columns contain only zeros and are not changed either, and the part $x_k$ of the column $k$ becomes a
multiple of the first unit vector, or is $0$. So the claim is true for $k+1$. If $p=n$, all columns of $A_{p+1}$ have been treated. If $p=m-1$, there are no entries below the diagonal
in the later columns. So $R$ is upper trapezoidal. Since $H_k^2=1_m$, we get $A=H_1\cdots H_pR$.

(2) Let $l=m-k+1$. The calculation of $\|x_k\|$ needs $2l-1$ operations and a square root, and $v_k$ and $h_k=\|x_k\|\,|(v_k)_1|$ need one operation each. The new
entry on the diagonal is $-\omega\|x_k\|$. For each of the $n-k$ later columns the inner product needs $2l-1$ operations, the division by $h_k$ one, and the
subtraction of the multiple of $v_k$ needs $2l$. Together the step $k$ has $2l+2+4l(n-k)$ operations. The sum over $k=1,\dots,n$ is

$$
\sum_{k=1}^n\bigl(2(m-k+1)+2\bigr)+4\sum_{j=0}^{n-1}j(m-n+1+j),
$$

where $j=n-k$. The first sum is $2mn-n^2+3n$, and the second term is $2(m-n+1)n(n-1)+\frac23n(n-1)(2n-1)$. Together this is the number in the theorem. For $m=n$ the step $n$ is omitted. The product $Q^{\mathsf T}b=H_p\cdots H_1b$ needs at most
$\sum_{k=1}^n4(m-k+1)=4mn-2n^2+2n$ operations, and so does $Qb=H_1\cdots H_pb$.
:::

The matrix $Q$ is not computed, since the vectors $v_k$ are sufficient for the products. They are stored in the places of the zeros below the
diagonal, and one further number for each column is needed. For $m=n$ the number of operations is about $\frac43n^3$, twice as many as in Gaussian elimination
({prf:ref}`thm-gaussian-elimination-and-the-lu-factorisation`). In exchange no pivoting is needed.

:::{prf:proposition} Givens rotations
:label: prop-givens-rotations

For $i<j\leq m$, a *Givens rotation* in the rows $i$ and $j$ is a unitary matrix in $M_m(\mathbb{F})$ that differs from $1_m$ only in the four entries whose row and column are $i$ or
$j$, and whose determinant is $1$.

1. Let $a,b\in\mathbb{F}$ not both be $0$, and let $r=(|a|^2+|b|^2)^{1/2}$. The matrix
   $G=\frac1r\begin{pmatrix}\overline a&\overline b\\-b&a\end{pmatrix}$ is unitary, $\det G=1$, and $G\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}r\\0\end{pmatrix}$.
1. Let $A\in M_{m,n}(\mathbb{F})$ and $p=\min(m-1,n)$. There is a product $G$ of at most $\sum_{k=1}^p(m-k)$ Givens rotations in neighbouring rows such that $GA$ is upper trapezoidal. So
   $A=G^*(GA)$ is a QR factorisation.
1. Let $n\geq2$, and let $A\in M_n(\mathbb{F})$ be an upper Hessenberg matrix. Then $n-1$ Givens rotations in the rows $k$ and $k+1$, for $k=1,\dots,n-1$ in this order, are
   sufficient in (2). For a real matrix they and the matrix $R$ are computed with at most $3n^2+3n-6$ operations.
:::

:::{prf:proof}
(1) This is an immediate calculation.

(2) We treat the columns $k=1,\dots,p$ one after another, and in the column $k$ the entries in the rows $i=m,m-1,\dots,k+1$. If the entry at $(i,k)$ is not $0$, a
rotation in the rows $i-1$ and $i$ as in (1) makes it $0$. In the columns before $k$ both rows have only zeros, and the zeros below the row $i$ in the column $k$ are not
changed. So all zeros are kept.

(3) In the step $k$ the only entry below the diagonal in the column $k$ is at $(k+1,k)$. The rotation changes only the rows $k$ and $k+1$, and so no new entries
below the diagonal appear in later columns other than those at $(j+1,j)$ with $j>k$. The calculation of $r$ and of $a/r$ and $b/r$ needs $6$ operations, and the multiplication with
each of the $n-k$ later columns needs $6$. The sum is $6(n-1)+3n(n-1)=3n^2+3n-6$.
:::

For a matrix without zeros the rotations need more operations than the reflections. They are useful if only few entries have to be removed. The third item is
used in the QR algorithm for eigenvalues ([](#sec-power-iteration)).

:::{prf:theorem} Unitary matrices as products of reflections
:label: thm-unitary-matrices-as-products-of-reflections

Let $U\in M_n(\mathbb{C})$ be unitary.

1. $U$ is the product of at most $n-1$ Householder reflections and a diagonal unitary matrix.
1. $U$ is a product of Householder reflections if and only if $\det U$ is $1$ or $-1$. In this case at most $3n-2$ Householder reflections are needed.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-qr-factorisation-by-reflections`, $U=H_1\cdots H_{n-1}R$ with an upper triangular matrix $R$, where each $H_k$ is the unit matrix or a Householder reflection, whose vector is
$v_k$ with $k-1$ zeros in front. The matrix $R$ is unitary. So $R^{-1}=R^*$ is both upper and lower triangular, and $R$ is diagonal.

(2) A product of reflections has the determinant $\pm1$. Conversely, let $\det U=\pm1$. In (1) the diagonal matrix $R$ has the determinant $\pm1$ too. If $\det R=-1$, we replace $R$
by $H_{e_n}R$ and use $R=H_{e_n}(H_{e_n}R)$. So let $R=\operatorname{diag}(d_1,\dots,d_n)$ with $d_1\cdots d_n=1$, and let $c_k=d_1\cdots d_k$. Then $R$ is the product of the
matrices $D_1,\dots,D_{n-1}$, where $D_k$ is diagonal with the entries $c_k$ and $\overline{c_k}$ at the places $k$ and $k+1$ and $1$ elsewhere. In the coordinates $k$ and $k+1$ we have

$$
\begin{pmatrix}c&0\\0&\overline c\end{pmatrix}=\begin{pmatrix}0&c\\\overline c&0\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\begin{pmatrix}0&c\\\overline c&0\end{pmatrix}=1_2-2ww^*,\quad w=\frac1{\sqrt2}\begin{pmatrix}1\\-\overline c\end{pmatrix}
$$

for $|c|=1$. So each $D_k$ is a product of two Householder reflections. Together these are at most $(n-1)+1+2(n-1)=3n-2$.
:::

For a real orthogonal matrix the reflections can be taken real, and $n$ of them are always sufficient. This is {prf:ref}`thm-cartan-dieudonne`(1) for the quadratic form
$x_1^2+\dots+x_n^2$.

(sec-least-squares-by-qr)=
## Least squares

If $m>n$, the system $Ax=b$ usually has no solution, and one looks for the vectors $x$ for which $\|Ax-b\|$ is as small as possible. They are the solutions of the *normal equations*
$A^*Ax=A^*b$ ({prf:ref}`prop-least-squares`). For a matrix of any rank they are described by the Moore–Penrose inverse ({prf:ref}`thm-linear-systems-and-the-moore-penrose-inverse`).

:::{prf:theorem} Least squares by QR factorisation
:label: thm-least-squares-by-qr-factorisation

Let $m\geq n$, let $A\in M_{m,n}(\mathbb{F})$ have the rank $n$, and let $b\in\mathbb{F}^m$. Let $A=QR$ be a QR factorisation, let $R_1\in M_n(\mathbb{F})$ consist of the first $n$ rows of $R$, and let
$Q^*b=\begin{pmatrix}c\\d\end{pmatrix}$ with $c\in\mathbb{F}^n$ and $d\in\mathbb{F}^{m-n}$.

1. There is exactly one $x\in\mathbb{F}^n$ for which $\|Ax-b\|$ is minimal. It is the solution of $R_1x=c$, and the minimum is $\|d\|$.
1. $\kappa(R_1)=\kappa(A)$ and $\kappa(A^*A)=\kappa(A)^2$.
:::

:::{prf:proof}
(1) Since $Q^*$ preserves the norm, $\|Ax-b\|^2=\|Rx-Q^*b\|^2=\|R_1x-c\|^2+\|d\|^2$, and $R_1$ is invertible by
{prf:ref}`thm-existence-and-uniqueness-of-the-qr-factorisation`(2).

(2) Since $A^*A=R_1^*R_1$, the matrices $A$ and $R_1$ have the same singular values. The eigenvalues of the positive definite matrix $A^*A$ are its singular values, and they are
the squares of the singular values of $A$.
:::

For $c$ only the first $n$ columns of $Q$ are needed. The normal equations are solved by a Cholesky factorisation of $A^*A$. For real matrices with $m$ much greater than $n$ this needs about
$mn^2$ operations, because $A^*A$ is Hermitian, and the computation by reflections needs about $2mn^2$. But by (2) the condition number of the
normal equations is the square, and information can be lost in the calculation of $A^*A$ ({prf:ref}`ex-loss-of-orthogonality`). Whether the square of $\kappa(A)$ is
relevant for the problem itself depends on the residual, as the following theorem shows.

:::{prf:theorem} Perturbation of least squares solutions
:label: thm-perturbation-of-least-squares-solutions

Let $m\geq n$, let $A\in M_{m,n}(\mathbb{F})$ have the rank $n$, let $b\in\mathbb{F}^m$, let $x$ be the vector for which $\|Ax-b\|$ is minimal, and let $r=b-Ax$. Let $E\in M_{m,n}(\mathbb{F})$ with
$\|A^+\|\,\|E\|<1$ and $f\in\mathbb{F}^m$, and let $\rho=\|A^+\|/(1-\|A^+\|\,\|E\|)$.

1. $A+E$ has the rank $n$, and the vector $y$ for which $\|(A+E)y-(b+f)\|$ is minimal satisfies

   $$
   \|y-x\|\leq\rho\bigl(\|f\|+\|E\|\,\|x\|\bigr)+\rho^2\|E\|\,\|r\| .
   $$

1. If $x\neq0$, $\|E\|\leq\varepsilon\|A\|$, $\|f\|\leq\varepsilon\|b\|$, and $\varepsilon\kappa(A)<1$, then

   $$
   \frac{\|y-x\|}{\|x\|}\leq\frac{\varepsilon\kappa(A)}{1-\varepsilon\kappa(A)}\left(1+\frac{\|b\|}{\|A\|\,\|x\|}\right)
   +\frac{\varepsilon\kappa(A)^2}{(1-\varepsilon\kappa(A))^2}\,\frac{\|r\|}{\|A\|\,\|x\|} .
   $$
:::

:::{prf:proof}
(1) Let $B=A+E$. Since $A^+=(A^*A)^{-1}A^*$ ({prf:ref}`prop-full-rank-factorisation`(1)), $A^+(A^+)^*=(A^*A)^{-1}$ and $\|A^+\|=1/s_n(A)$. So
$s_n(B)\geq s_n(A)-\|E\|=1/\rho>0$ by {prf:ref}`thm-perturbation-of-singular-values`(1). Hence $B$ has the rank $n$, $\|B^+\|=1/s_n(B)\leq\rho$, and
$\|(B^*B)^{-1}\|=1/s_n(B)^2\leq\rho^2$. The vector $y$ is the solution $B^+(b+f)$ of the normal equations. Since $B^+B=1_n$,

$$
y-x=B^+(b+f-Bx)=B^+(f-Ex)+(B^*B)^{-1}B^*r .
$$

By {prf:ref}`prop-least-squares`, $A^*r=0$, and so $B^*r=E^*r$. This gives (1).

(2) Here $\|A^+\|\,\|E\|\leq\varepsilon\kappa(A)$, and $\rho\|A\|\leq\kappa(A)/(1-\varepsilon\kappa(A))$.
:::

If the residual $r$ is small, the relevant number is $\kappa(A)$. In general the term with $\kappa(A)^2$ cannot be omitted. Let

$$
A=\begin{pmatrix}1&0\\0&\delta\\0&0\end{pmatrix},\qquad E=\begin{pmatrix}0&0\\0&0\\0&\varepsilon\end{pmatrix},\qquad b=\begin{pmatrix}1\\0\\1\end{pmatrix}
$$

with $0<\varepsilon<\delta\leq1$. Then $x=(1,0)$, $r=(0,0,1)$, $\kappa(A)=1/\delta$, and $y=(1,\varepsilon/(\delta^2+\varepsilon^2))$. So
$\|y-x\|=\varepsilon/(\delta^2+\varepsilon^2)\geq\frac12\varepsilon\kappa(A)^2$.

:::{prf:theorem} QR factorisation with column pivoting
:label: thm-qr-factorisation-with-column-pivoting

Let $A\in M_{m,n}(\mathbb{F})$ have the rank $r$, and let $p=\min(m,n)$.

1. There are a permutation matrix $P$ and a QR factorisation $AP=QR$ with

   $$
   |r_{kk}|^2\geq\sum_{i=k}^{\min(j,m)}|r_{ij}|^2\qquad(1\leq k\leq p,\ k<j\leq n).
   $$

   It is obtained if before the step $k$ of the computation by reflections, for $k=1,\dots,p$, the column $k$ is exchanged with a column $j\geq k$ whose part from the row $k$ on has the
   greatest norm.
1. For every factorisation as in (1) we have $|r_{11}|\geq|r_{22}|\geq\dots\geq|r_{pp}|$. The entries $r_{kk}$ with $k\leq r$ are not $0$, and the rows of $R$ below the row $r$ are $0$.
1. For every factorisation as in (1) and $0\leq k<p$ let $R_k$ be the block of the entries $r_{ij}$ with $i>k$ and $j>k$. Then

   $$
   s_{k+1}(A)\leq\|R_k\|\leq\sqrt{n-k}\,|r_{k+1,k+1}| .
   $$

1. Let $r\geq1$, let $AP=QR$ be as in (1), let $R_{11}$ be the block of the entries $r_{ij}$ with $i,j\leq r$, let $b\in\mathbb{F}^m$, and let $c$ consist of the first $r$ entries of $Q^*b$. Then $\|Ax-b\|$ is minimal for
   $x=P\begin{pmatrix}R_{11}^{-1}c\\0\end{pmatrix}$.
:::

:::{prf:proof}
(1) After the exchange before the step $k$, the part of the column $k$ from the row $k$ on has at least the norm of the corresponding part of each later column. The step $k$ is the
multiplication by a unitary matrix that acts only on the rows from $k$ on, so these norms are not changed, and then $|r_{kk}|$ is the norm for the column $k$. For $k=m$ no reflection is needed. The later
steps act only on the rows below the row $k$ and exchange only columns after the column $k$. So they permute the norms of the later columns from the row $k$ on, and the inequality holds at the end.
The exchanges of columns form the matrix $P$.

(2) The case $j=k+1$ of the inequality gives $|r_{kk}|\geq|r_{k+1,k+1}|$. Let $t$ be the number of the $k$ with $r_{kk}\neq0$. So $r_{kk}\neq0$ for $k\leq t$. We claim that the rows below the row $t$ are
$0$. This is clear if $t=p$, because then $t=m$, or $t=n$ and $R$ is upper trapezoidal. If $t<p$, then $r_{t+1,t+1}=0$, and the inequality for $k=t+1$ gives $r_{ij}=0$ for
$i\geq t+1$ and $j>t+1$. For $j\leq t+1$ these entries are $0$ because $R$ is upper trapezoidal. The first $t$ rows of $R$ are linearly independent. So $t$ is the rank of $R$, which is the rank of
$A$.

(3) $A$ and $R$ have the same singular values. If $R_k$ is replaced by $0$, only the first $k$ rows of $R$ remain, because the other entries below the row $k$ are $0$. This is a matrix of rank at most $k$,
and the difference has the norm $\|R_k\|$. So $s_{k+1}(A)\leq\|R_k\|$ by {prf:ref}`thm-best-approximation-by-matrices-of-rank-k`(2). By the inequality in (1), each of the $n-k$ columns of $R_k$ has at most the norm $|r_{k+1,k+1}|$. So
$\|R_k\|\leq\|R_k\|_F\leq\sqrt{n-k}\,|r_{k+1,k+1}|$.

(4) Let $x=P\begin{pmatrix}z\\w\end{pmatrix}$ with $z\in\mathbb{F}^r$, let $R_{12}$ be the block of the entries $r_{ij}$ with $i\leq r<j$, and let $d$ consist of the other entries of $Q^*b$. By (2),
$\|Ax-b\|^2=\|R_{11}z+R_{12}w-c\|^2+\|d\|^2$. For $w=0$ and $z=R_{11}^{-1}c$ the first term is $0$.
:::

So a small number $|r_{k+1,k+1}|$ shows that $A$ is close to a matrix of rank $k$. But $s_{k+1}(A)$ can be much smaller than $|r_{k+1,k+1}|$. Let $c,s>0$ with $c^2+s^2=1$, let
$n\geq2$, and let $T\in M_n(\mathbb{R})$ have the entries $1$ on the diagonal, $-c$ above it, and $0$ below it. *Kahan's matrix* is $K=\operatorname{diag}(1,s,\dots,s^{n-1})\,T$. For $l<j$ we have

$$
\sum_{i=l}^j|k_{ij}|^2=\sum_{i=l}^{j-1}c^2s^{2(i-1)}+s^{2(j-1)}=s^{2(l-1)}=|k_{ll}|^2 ,
$$

so $K=1_nK$ is a factorisation as in the theorem with $P=1_n$. The entries of $T^{-1}$ above the diagonal are $c(1+c)^{j-i-1}$, because $1+\sum_{i<l<j}c(1+c)^{j-l-1}=(1+c)^{j-i-1}$. So
$\|K^{-1}\|\geq c(1+c)^{n-2}s^{1-n}$ and

$$
s_n(K)\leq\frac{k_{nn}}{c(1+c)^{n-2}} .
$$

For $c=\frac12$ and $n=30$ the last diagonal entry is more than $4\cdot10^4$ times as great as the least singular value.

(sec-rounding-errors-of-qr)=
## Rounding errors

All matrices are real in this part. The computations are carried out in the standard model with the unit roundoff $u$ ({prf:ref}`def-standard-model-of-rounded-arithmetic`), computed values have a hat,
$\gamma_k=ku/(1-ku)$ for $ku<1$, and $|A|$ is the matrix of the absolute values of the entries of $A$. We say that a number $\rho$ has the *order* $k\in\mathbb{N}$ if $(1-u)^k\leq\rho\leq(1-u)^{-k}$. If
$|\delta|\leq u$, then $1+\delta$ has the order $1$. The product of numbers of the orders $j$ and $k$ has the order $j+k$. Inverses and square roots of numbers of the order $k$, and means of such numbers with nonnegative
weights, have the order $k$. If $\rho$ has the order $k$ and $ku<1$, then $|\rho-1|\leq\gamma_k$, because $(1-u)^k\geq1-ku$.

:::{prf:lemma} Rounding errors of a reflection
:label: lem-rounding-errors-of-a-reflection

Let $m\geq2$ and $33mu<1$, let $x\in\mathbb{R}^m$ with $x\neq0$, let $\omega=1$ if $x_1\geq0$ and $\omega=-1$ if $x_1<0$, let $v=x+\omega\|x\|e_1$, and let $h=\frac12v^{\mathsf T}v$. Suppose that $\|x\|$, $v_1=x_1+\omega\|x\|$, and $h=\|x\|\,|v_1|$ are
computed in the standard model, that $b\in\mathbb{R}^m$, and that $b-\bigl((v^{\mathsf T}b)/h\bigr)v$ is computed from them. Then the computed vector $\hat y$ satisfies

$$
\|\hat y-H_vb\|\leq\gamma_{33m}\|b\| .
$$

The difference of $\|x\|$ and its computed value is at most $\gamma_{33m}\|x\|$.
:::

:::{prf:proof}
In the computed value of $\sum_ix_i^2$ each term $x_i^2$ has a factor of the order $m$. The terms are nonnegative, so the computed value is $\|x\|^2$ times a number of the order $m$. Hence the computed value of
$\|x\|$ is $\|x\|$ times a number of the order $m+1$, which also proves the last claim. Since $x_1$ and $\omega\|x\|$ do not have opposite signs, $\hat v_1$ is $v_1$ times a number of the order $m+2$. Then $\hat h$ is
$h$ times a number of the order $2m+4$. The computed value of $v^{\mathsf T}b$ is $\sum_iv_ib_i\rho_i$ with $\rho_i$ of the order $2m+2$, and after the division by $\hat h$ the factors have the order $4m+7$. So

$$
\hat y_j=b_j\rho'_j-\frac{v_j}h\sum_iv_ib_i\rho_{ij}
$$

with $\rho_j'$ of the order $1$ and $\rho_{ij}$ of the order $(m+2)+(4m+7)+1+1=5m+11$. This gives
$|\hat y-H_vb|\leq\gamma_{5m+11}\bigl(|b|+\frac1h|v||v|^{\mathsf T}|b|\bigr)$, where the inequality holds for each component. The norm of the right side is at most $\gamma_{5m+11}(1+\|v\|^2/h)\|b\|=3\gamma_{5m+11}\|b\|$. Since
$3(5m+11)\leq33m$ for $m\geq2$, this is at most $\gamma_{33m}\|b\|$ by {prf:ref}`lem-products-of-rounding-factors`(2).
:::

:::{prf:theorem} Backward error of the computation by reflections
:label: thm-backward-error-of-qr-by-reflections

Let $m\geq n$, let $A\in M_{m,n}(\mathbb{R})$ and $b\in\mathbb{R}^m$, and let $34mnu<1$. Suppose that the matrix $R$ of {prf:ref}`thm-qr-factorisation-by-reflections` and the vector $c=Q^{\mathsf T}b$ are computed in the
standard model, where the entries below the diagonal that are $0$ in exact arithmetic are set to $0$. Let $\hat R$ and $\hat c$ be the computed values.

1. There are an orthogonal matrix $Q\in M_m(\mathbb{R})$, a matrix $E$, and a vector $f$ with

   $$
   A+E=Q\hat R,\qquad b+f=Q\hat c,
   $$

   $\|Ee_j\|\leq\gamma_{33mn}\|Ae_j\|$ for $1\leq j\leq n$, and $\|f\|\leq\gamma_{33mn}\|b\|$. In particular $\|E\|_F\leq\gamma_{33mn}\|A\|_F$.
1. Suppose that no diagonal entry of $\hat R$ is $0$, and let $\hat x$ be computed from the first $n$ equations of $\hat Rx=\hat c$ by substitution. Then there is a matrix $F$ with $\|Fe_j\|\leq\gamma_{34mn}\|Ae_j\|$ for all
   $j$ such that $\hat x$ is the only vector $x$ for which $\|(A+F)x-(b+f)\|$ is minimal. If $m=n$, then $(A+F)\hat x=b+f$.
:::

:::{prf:proof}
(1) Let $p=\min(m-1,n)$ and $\eta=\gamma_{33m}$. In the step $k\leq p$ the vector $v_k$ is determined by a part of a column of the matrix that has been computed before. Let $H_k$ be the exact orthogonal matrix for this vector, or $1_m$ if the
part is $0$. Let $z_1$ be a column of $A$ or the vector $b$, and let $z_{k+1}$ be the computed value of $H_kz_k$. Then

$$
z_{k+1}=H_kz_k+g_k\qquad\text{with}\qquad\|g_k\|\leq\eta\|z_k\| .
$$

For the columns after the column $k$ and for $b$ this is {prf:ref}`lem-rounding-errors-of-a-reflection` for vectors of the length $m-k+1\geq2$. The column $k$ gets the computed value of $-\omega\|x\|$ on the diagonal and zeros below it, and
this is the last claim of the lemma. The columns before the column $k$ are not changed, and neither are they by $H_k$, and $g_k=0$. So $\|z_{k+1}\|\leq(1+\eta)\|z_k\|$, and with $Q=H_1\cdots H_p$
we get $z_{p+1}=Q^{\mathsf T}(z_1+g)$ for $g=\sum_{k=1}^pH_1\cdots H_kg_k$, and

$$
\|g\|\leq\sum_{k=1}^p\eta(1+\eta)^{k-1}\|z_1\|=\bigl((1+\eta)^p-1\bigr)\|z_1\| .
$$

By {prf:ref}`lem-products-of-rounding-factors`(2), $(1+\eta)^p\leq1+\gamma_{33mp}$. The matrices $H_k$ are the same for all columns and for $b$, and this proves (1).

(2) Let $\hat R_1$ be the matrix of the first $n$ rows of $\hat R$, and let $\hat c_1$ consist of the first $n$ entries of $\hat c$. By {prf:ref}`thm-backward-error-of-substitution`, $(\hat R_1+G)\hat x=\hat c_1$ with $|G|\leq\gamma_n|\hat R_1|$. Here
$\gamma_n<1$, and so the upper triangular matrix $\hat R_1+G$ has no zeros on the diagonal. Let

$$
F=E+Q\begin{pmatrix}G\\0\end{pmatrix}.
$$

Then $A+F=Q\left(\hat R+\begin{pmatrix}G\\0\end{pmatrix}\right)$ is a QR factorisation, and $Q^{\mathsf T}(b+f)=\hat c$. So $\hat x$ is the only vector with the minimal property, by
{prf:ref}`thm-least-squares-by-qr-factorisation`(1). Further $\|Fe_j\|\leq\|Ee_j\|+\gamma_n\|\hat Re_j\|$ and $\|\hat Re_j\|=\|(A+E)e_j\|\leq(1+\gamma_{33mn})\|Ae_j\|$. By {prf:ref}`lem-products-of-rounding-factors`(2),
$\gamma_{33mn}+\gamma_n(1+\gamma_{33mn})\leq\gamma_{33mn+n}\leq\gamma_{34mn}$.
:::

The constants are much greater than the errors that occur, but the form of the bound is important. There is no growth factor as in {prf:ref}`thm-growth-factor`, and the bound holds for each column separately. If $A$ is invertible, the
relative error of the computed solution of $Ax=b$ is at most of the order of $\kappa(A)u$ with a factor that depends on $n$, by {prf:ref}`thm-perturbation-of-linear-systems`.

The Gram–Schmidt process computes the factor $Q$ itself. In rounded arithmetic the order of the operations is important. In the *classical* process the numbers $r_{ij}=q_i^*a_j$ are computed from the original column. In the
*modified* process every new vector $q_k$ is used at once to change all later columns.

:::{prf:theorem} Modified Gram–Schmidt process
:label: thm-modified-gram-schmidt

Let $A\in M_{m,n}(\mathbb{F})$ have the rank $n$, and let $a_j^{(1)}$ be the columns of $A$. For $k=1,\dots,n$ let

$$
r_{kk}=\|a_k^{(k)}\|,\qquad q_k=\frac1{r_{kk}}a_k^{(k)},
$$

and for $j>k$ let

$$
r_{kj}=q_k^*a_j^{(k)},\qquad a_j^{(k+1)}=a_j^{(k)}-r_{kj}q_k .
$$

1. These are the vectors $q_k$ and the numbers $r_{kj}$ of the reduced QR factorisation $A=QR$ with positive diagonal. For a real matrix they are computed with $2mn^2+mn-\frac12n(n-1)$ operations.
1. For $v_k=\begin{pmatrix}-e_k\\q_k\end{pmatrix}\in\mathbb{F}^{n+m}$ we have

   $$
   H_{v_n}\cdots H_{v_1}\begin{pmatrix}0\\A\end{pmatrix}=\begin{pmatrix}R\\0\end{pmatrix}.
   $$

1. Let $A$ be real, let $30mnu<1$ and $\varepsilon=\gamma_{30mn}$, and let $\hat Q$ and $\hat R$ be computed in the standard model by these formulas, where no computed number $\hat r_{kk}$ is $0$. Then
   $\hat Q\hat R=A+F$ with $\|Fe_j\|\leq\sqrt{2n}\,\varepsilon\|Ae_j\|$ for all $j$. Moreover, there is a matrix $Q'\in M_{m,n}(\mathbb{R})$ with orthonormal columns such that $Q'\hat R=A+G$ with
   $\|Ge_j\|\leq\sqrt2\,\varepsilon\|Ae_j\|$ for all $j$.
1. If in (3) also $\tau=\sqrt n\,\varepsilon\,\kappa(A)<\frac12$, then

   $$
   \|\hat Q^{\mathsf T}\hat Q-1_n\|\leq\frac{3\tau}{1-2\tau} .
   $$
:::

:::{prf:proof}
(1) We have $a_j=\sum_{i<k}r_{ij}q_i+a_j^{(k)}$ for $j\geq k$. By induction on $k$ the vectors $q_1,\dots,q_{k-1}$ are orthonormal and $a_j^{(k)}$ is orthogonal to them for $j\geq k$. In fact, if this is true for $k$, then $a_k^{(k)}\neq0$, because
$a_1,\dots,a_k$ are linearly independent and $q_1,\dots,q_{k-1}$ are linear combinations of $a_1,\dots,a_{k-1}$. So $q_k$ is a unit vector orthogonal to $q_1,\dots,q_{k-1}$, and $a_j^{(k+1)}$ is orthogonal to these and to $q_k$. For $j=k$ we get
$a_j=\sum_{i\leq j}r_{ij}q_i$. This is $A=QR$ with $r_{jj}>0$, and the factorisation is unique
({prf:ref}`thm-existence-and-uniqueness-of-the-qr-factorisation`(3)). The step $k$ needs $2m$ operations for $r_{kk}$, $m$ for $q_k$, and $4m-1$ for each $j>k$. The sum is $3mn+\frac12(4m-1)n(n-1)$.

(2) Since $v_k^*v_k=2$, $H_{v_k}z=z-(v_k^*z)v_k$. For $j\geq k$ let $z_j^{(k)}$ be the vector with the first $n$ components $r_{1j},\dots,r_{k-1,j},0,\dots,0$ and the last $m$ components $a_j^{(k)}$. Then
$v_k^*z_j^{(k)}=q_k^*a_j^{(k)}=r_{kj}$, also for $j=k$, and $H_{v_k}z_j^{(k)}=z_j^{(k)}+r_{kj}\begin{pmatrix}e_k\\-q_k\end{pmatrix}$. For $j>k$ this is $z_j^{(k+1)}$, and for $j=k$ it is the column $k$ of the right side. This vector is not changed by
$H_{v_i}$ for $i>k$, because it is orthogonal to $v_i$.

(3) For the computed vectors $\hat a_k^{(k)}$ let $\tilde q_k=\hat a_k^{(k)}/\|\hat a_k^{(k)}\|$, $v_k=\begin{pmatrix}-e_k\\\tilde q_k\end{pmatrix}$, and $H_k=H_{v_k}\in M_{n+m}(\mathbb{R})$. As in the proof of {prf:ref}`lem-rounding-errors-of-a-reflection`,
$\hat r_{kk}$ is $\|\hat a_k^{(k)}\|$ times a number of the order $m+1$, and each component of $\hat q_k$ is that of $\tilde q_k$ times a number of the order $m+2$. For $j>k$ we have
$\hat r_{kj}=\sum_i\tilde q_{ik}\hat a_{ij}^{(k)}\rho_i$ with $\rho_i$ of the order $2m+2$, and the components of $\hat a_j^{(k+1)}$ are
$\hat a_{lj}^{(k)}\rho'_l-\tilde q_{lk}\sum_i\tilde q_{ik}\hat a_{ij}^{(k)}\rho_{il}$ with $\rho'_l$ of the order $1$ and $\rho_{il}$ of the order $3m+6\leq9m$. Let $\hat z_j^{(k)}$ be the vector with the components
$\hat r_{1j},\dots,\hat r_{k-1,j},0,\dots,0$ and $\hat a_j^{(k)}$, and let $\hat z_j^{(j+1)}$ have the first components $\hat r_{1j},\dots,\hat r_{jj}$ and zeros elsewhere. Then $\hat z_j^{(k+1)}$ and
$H_k\hat z_j^{(k)}$ differ by at most $\gamma_{9m}\|\hat a_j^{(k)}\|$ in the component $k$, and by a vector of norm at most $2\gamma_{9m}\|\hat a_j^{(k)}\|$ in the last $m$ components. So

$$
\|\hat z_j^{(k+1)}-H_k\hat z_j^{(k)}\|\leq\gamma_{27m}\|\hat z_j^{(k)}\|\qquad(j\geq k).
$$

For $i>j$ the vector $\hat z_j^{(j+1)}$ is orthogonal to $v_i$ and is not changed by $H_i$.
As in the proof of {prf:ref}`thm-backward-error-of-qr-by-reflections`(1) it follows with $P=H_1\cdots H_n$ and $\varepsilon_0=\gamma_{27mn}$ that

$$
\begin{pmatrix}E_1\\A+E_2\end{pmatrix}=P\begin{pmatrix}\hat R\\0\end{pmatrix},\qquad\|E_1e_j\|^2+\|E_2e_j\|^2\leq\varepsilon_0^2\|Ae_j\|^2 .
$$

Let $N\in M_n(\mathbb{R})$ and $B\in M_{m,n}(\mathbb{R})$ be the blocks of the first $n$ columns of $P$. So $N^{\mathsf T}N+B^{\mathsf T}B=1_n$, $E_1=N\hat R$, and $A+E_2=B\hat R$.

We compute the column $k\leq n$ of $P$. The vector $e_k\in\mathbb{R}^{n+m}$ is orthogonal to $v_i$ for $i\neq k$, and $H_ke_k=\begin{pmatrix}0\\\tilde q_k\end{pmatrix}$. Each of the matrices $H_{k-1},\dots,H_1$ adds to a vector a multiple
$t_i\begin{pmatrix}e_i\\-\tilde q_i\end{pmatrix}$. Hence the column $k$ of $P$ is

$$
\begin{pmatrix}\sum_{i<k}t_ie_i\\\tilde q_k-\sum_{i<k}t_i\tilde q_i\end{pmatrix}.
$$

This means that $N$ is strictly upper triangular and $B=\tilde Q(1_n-N)$, where $\tilde Q$ has the columns $\tilde q_1,\dots,\tilde q_n$.

Let $B=USV^{\mathsf T}$ be a real singular value decomposition, let $U_1$ consist of the first $n$ columns of $U$ and $S_1$ of the first $n$ rows of $S$, and let $Q'=U_1V^{\mathsf T}$ and $C=VS_1V^{\mathsf T}$. Then $Q'$ has orthonormal columns, $C$ is positive
semidefinite, $B=Q'C$, and $C^2=B^{\mathsf T}B=1_n-N^{\mathsf T}N$. So $Q'-B=Q'(1_n-C)=Q'(1_n+C)^{-1}N^{\mathsf T}N$ and

$$
Q'\hat R=B\hat R+Q'(1_n+C)^{-1}N^{\mathsf T}N\hat R=A+E_2+Q'(1_n+C)^{-1}N^{\mathsf T}E_1 .
$$

Since $\|N\|\leq1$ and $\|(1_n+C)^{-1}\|\leq1$, the matrix $G=Q'\hat R-A$ satisfies $\|Ge_j\|\leq\|E_2e_j\|+\|E_1e_j\|\leq\sqrt2\,\varepsilon_0\|Ae_j\|$.

Next, $A+E_2=\tilde Q(1_n-N)\hat R=\tilde Q\hat R-\tilde QE_1$. So $F=\hat Q\hat R-A=E_2+\tilde QE_1+(\hat Q-\tilde Q)\hat R$. We have $|\hat Q-\tilde Q|\leq\gamma_{3m}|\tilde Q|$, and the norms of $\tilde Q$ and $|\tilde Q|$ are at most
$\|\tilde Q\|_F=\sqrt n$. Further $\|\hat Re_j\|\leq(1+\varepsilon_0)\|Ae_j\|$. Hence

$$
\|Fe_j\|\leq\bigl(\sqrt{1+n}\,\varepsilon_0+\sqrt n\,\gamma_{3m}(1+\varepsilon_0)\bigr)\|Ae_j\|\leq\sqrt{2n}\,\bigl(\varepsilon_0+\gamma_{3m}(1+\varepsilon_0)\bigr)\|Ae_j\| ,
$$

and the number in brackets is at most $\gamma_{27mn+3m}\leq\varepsilon$.

(4) The matrix $E'=\begin{pmatrix}E_1\\E_2\end{pmatrix}$ satisfies $\|E'\|\leq\|E'\|_F\leq\varepsilon_0\|A\|_F\leq\varepsilon_0\sqrt n\,\|A\|$. By {prf:ref}`thm-perturbation-of-singular-values`(1),
$s_n(\hat R)\geq s_n(A)-\|E'\|\geq(1-\tau)s_n(A)$. So $\|N\|=\|E_1\hat R^{-1}\|\leq\tau/(1-\tau)<1$. Since $N^{\mathsf T}N+(1_n-N)^{\mathsf T}\tilde Q^{\mathsf T}\tilde Q(1_n-N)=1_n$,

$$
\tilde Q^{\mathsf T}\tilde Q-1_n=(1_n-N)^{-\mathsf T}M(1_n-N)^{-1}
=(1_n-N)^{-\mathsf T}N^{\mathsf T}+N(1_n-N)^{-1},
$$

where $M=1_n-N^{\mathsf T}N-(1_n-N)^{\mathsf T}(1_n-N)=N^{\mathsf T}(1_n-N)+(1_n-N)^{\mathsf T}N$. Therefore $\|\tilde Q^{\mathsf T}\tilde Q-1_n\|\leq2\|N\|/(1-\|N\|)\leq2\tau/(1-2\tau)$. The entries of $\hat Q^{\mathsf T}\hat Q-\tilde Q^{\mathsf T}\tilde Q$ have absolute
values of at most $\gamma_{6m}$, since products of two components get a factor of the order $2m+4\leq6m$ and $|\tilde q_i|^{\mathsf T}|\tilde q_j|\leq1$. So its norm is at most $n\gamma_{6m}\leq\gamma_{6mn}\leq\varepsilon\leq\tau$. The sum is at most
$3\tau/(1-2\tau)$.
:::

So the triangular factor of the modified process is as good as that of the computation by reflections, and the product of the computed factors is close to $A$ in all cases. But the computed columns $\hat q_k$ are nearly
orthogonal only if $\kappa(A)u$ is small. For the classical process there is no bound of the kind of (4), as the following example shows.

:::{prf:example} Loss of orthogonality
:label: ex-loss-of-orthogonality

Let $0<\varepsilon<1$ with $\varepsilon^2\leq u$. *Läuchli's matrix* is

$$
A=\begin{pmatrix}1&1&1\\\varepsilon&0&0\\0&\varepsilon&0\\0&0&\varepsilon\end{pmatrix},\qquad
A^{\mathsf T}A=\begin{pmatrix}1+\varepsilon^2&1&1\\1&1+\varepsilon^2&1\\1&1&1+\varepsilon^2\end{pmatrix}.
$$

The eigenvalues of $A^{\mathsf T}A$ are $3+\varepsilon^2$, $\varepsilon^2$, and $\varepsilon^2$, so $A$ has the rank $3$ and $\kappa(A)=\sqrt{3+\varepsilon^2}/\varepsilon$. In the standard model it is permitted to round $1+\varepsilon^2$ to $1$. We do
this, and all other operations are exact.

1. *Normal equations.* All entries of the computed matrix $A^{\mathsf T}A$ are $1$. It has the rank $1$, and the normal equations cannot be used.
1. *Classical process.* We get $\hat q_1=(1,\varepsilon,0,0)$ and $\hat r_{12}=\hat r_{13}=1$. So $\hat q_2$ is a multiple of $(0,-\varepsilon,\varepsilon,0)$. The third number is $\hat r_{23}=\hat q_2^{\mathsf T}a_3=0$. So $\hat q_3$ is a multiple of
   $(0,-\varepsilon,0,\varepsilon)$, and

   $$
   \hat q_2=\tfrac1{\sqrt2}(0,-1,1,0),\qquad\hat q_3=\tfrac1{\sqrt2}(0,-1,0,1),\qquad\hat q_2^{\mathsf T}\hat q_3=\tfrac12 .
   $$

   The angle between these vectors is $60^\circ$, for every small $\varepsilon$.
1. *Modified process.* The vectors $\hat q_1$ and $\hat q_2$ are the same. But now $\hat r_{23}=\hat q_2^{\mathsf T}(0,-\varepsilon,0,\varepsilon)=\varepsilon/\sqrt2$, and $\hat q_3$ is a multiple of
   $(0,-\frac\varepsilon2,-\frac\varepsilon2,\varepsilon)$. So

   $$
   \hat q_3=\tfrac1{\sqrt6}(0,-1,-1,2),\qquad\hat q_2^{\mathsf T}\hat q_3=0,\qquad\hat q_1^{\mathsf T}\hat q_2=-\tfrac\varepsilon{\sqrt2},\qquad\hat q_1^{\mathsf T}\hat q_3=-\tfrac\varepsilon{\sqrt6} .
   $$

   For $\varepsilon^2=u$ the deviation from orthogonality is of the order of $\kappa(A)u$, which is the order of the bound in {prf:ref}`thm-modified-gram-schmidt`(4).
:::

(sec-sensitivity-of-qr)=
## Sensitivity

For $X\in M_n(\mathbb{F})$ let $\operatorname{up}(X)$ be the upper triangular matrix with the entries $x_{ij}$ for $i<j$ and $\frac12x_{ii}$ on the diagonal. So $X=\operatorname{up}(X)+\operatorname{up}(X)^*$ if $X$ is Hermitian.

:::{prf:theorem} Derivatives of the factors
:label: thm-sensitivity-of-the-qr-factorisation

Let $m\geq n$, let $\Omega$ be the open set of the matrices of rank $n$ in $M_{m,n}(\mathbb{F})$, and for $A\in\Omega$ let $A=Q(A)R(A)$ be the reduced QR factorisation with positive diagonal.

1. The maps $Q$ and $R$ are infinitely differentiable on $\Omega$ as functions of real variables. Let $A=QR\in\Omega$, $B\in M_{m,n}(\mathbb{F})$, and $W=Q^*BR^{-1}$. The derivatives at $A$ in the direction $B$ are

   $$
   R'=\operatorname{up}(W+W^*)R,\qquad Q'=BR^{-1}-Q\operatorname{up}(W+W^*),
   $$

   and $\|R'\|_F\leq\sqrt2\,\kappa(A)\|B\|_F$ and $\|Q'\|_F\leq\sqrt2\,\|A^+\|\,\|B\|_F$.
1. Let $A\in\Omega$ and $E\in M_{m,n}(\mathbb{F})$ with $\eta=\|A^+\|\,\|E\|<1$. Then $A+E\in\Omega$, and
   \begin{align*}
   \|Q(A+E)-Q(A)\|_F&\leq\frac{\sqrt2\,\|A^+\|\,\|E\|_F}{1-\eta},\\
   \|R(A+E)-R(A)\|_F&\leq\frac{2\sqrt2\,\kappa(A)\|E\|_F}{1-\eta} .
   \end{align*}
:::

:::{prf:proof}
(1) $\Omega$ is the set of the matrices with $\det(A^*A)\neq0$. The matrix $R(A)^*$ is the factor in the Cholesky factorisation of $A^*A$, and by {prf:ref}`thm-cholesky-factorisation` its entries are computed from the entries of $A^*A$ by rational operations
and square roots of positive numbers. So $R$ is infinitely differentiable, and so is $Q=AR^{-1}$. The derivative of $A^*A=R^*R$ is $B^*A+A^*B=R'^*R+R^*R'$. With $A=QR$ we multiply by $(R^*)^{-1}$ from the left and by $R^{-1}$ from the right and get

$$
W^*+W=(R'R^{-1})^*+R'R^{-1} .
$$

The matrix $R'R^{-1}$ is upper triangular, and its diagonal entries $r_{ii}'/r_{ii}$ are real. So $R'R^{-1}=\operatorname{up}(W+W^*)$. The derivative of $A=QR$ is $B=Q'R+QR'$, and this gives $Q'$.

For a Hermitian matrix $X$ we have $\|\operatorname{up}(X)\|_F^2=\sum_{i<j}|x_{ij}|^2+\frac14\sum_i|x_{ii}|^2\leq\frac12\|X\|_F^2$. So $\|\operatorname{up}(W+W^*)\|_F\leq\sqrt2\,\|W\|_F\leq\sqrt2\,\|BR^{-1}\|_F\leq\sqrt2\,\|B\|_F\|R^{-1}\|$, and
$\|R^{-1}\|=1/s_n(A)=\|A^+\|$ and $\|R\|=\|A\|$. This is the bound for $R'$. Further

$$
Q'=(1_m-QQ^*)BR^{-1}+Q\bigl(W-\operatorname{up}(W+W^*)\bigr).
$$

The matrix in brackets has the entries $w_{ij}$ below the diagonal, $-\overline{w_{ji}}$ above it, and $w_{ii}-\operatorname{Re}w_{ii}$ on it. So the square of its Frobenius norm is at most $2\|W\|_F^2$. The columns of the two terms are orthogonal to each other, and $W=Q^*BR^{-1}$. Hence

$$
\|Q'\|_F^2\leq\|(1_m-QQ^*)BR^{-1}\|_F^2+2\|QQ^*BR^{-1}\|_F^2\leq2\|BR^{-1}\|_F^2 .
$$

(2) For $0\leq t\leq1$ we have $s_n(A+tE)\geq s_n(A)-\|E\|=(1-\eta)/\|A^+\|>0$ by {prf:ref}`thm-perturbation-of-singular-values`(1). So $A+tE\in\Omega$ and $\|(A+tE)^+\|\leq\|A^+\|/(1-\eta)$. By (1) the derivative of $t\mapsto Q(A+tE)$ has at most the norm
$\sqrt2\,\|A^+\|\,\|E\|_F/(1-\eta)$, and an integration over $[0,1]$ gives the first inequality. In the same way the second one follows with $\|A+tE\|\leq\|A\|+\|E\|\leq2\|A\|$, where we used $\|E\|<s_n(A)\leq\|A\|$.
:::

% history

Matrices of the form $1_m-2vv^*/v^*v$ are in the book of Turnbull and Aitken of 1932 on canonical
matrices, and Householder used them for the computation of a triangular form in a paper of 1958
(p. 383 of {cite}`Higham1996`). In the same decade Givens used rotations, which Jacobi had
introduced for the symmetric eigenvalue problem in 1846 (p. 223 of {cite}`GolubVanLoan1996`; p.
619 of {cite}`Atkinson1989`). Golub's note of 1965 on least squares problems contains the example
of Läuchli and the solution by reflections (pp. 213–215 of {cite}`Golub1965LeastSquares`).
Pivoting of columns is attributed to a paper of Businger and Golub of the same year (p. 249 of
{cite}`GolubVanLoan1996`). Kahan's matrix is from a paper of 1966 (p. 161 of {cite}`Higham1996`).

Rice noticed in 1966 that the modified Gram–Schmidt process gives vectors that are closer to
orthogonal ones than those of the classical process, and Björck proved the bounds for it in 1967.
The proof through reflections of the larger matrix is due to Björck and Paige (pp. 379–381 and 385
of {cite}`Higham1996`). For the classical process with another formula for the diagonal entries of
$R$, Smoktunowicz, Barlow, and Langou proved a bound with the square of the condition number
(Theorem 1 of {cite}`SmoktunowiczBarlowLangou2006`). The theorem on the perturbation of least
squares solutions is attributed to Wedin (Theorem 19.1, p. 392 of {cite}`Higham1996`), and the
first bounds for the change of $Q$ and $R$ to Stewart (Section 18.8, pp. 381–382 of
{cite}`Higham1996`). Higham's book states bounds as in
{prf:ref}`thm-sensitivity-of-the-qr-factorisation`(2) there, with constants that are not explicit
and without proof. It also leaves the proof of a bound as in
{prf:ref}`thm-backward-error-of-qr-by-reflections`(2) as an exercise (Theorem 19.3, p. 395 of
{cite}`Higham1996`).

The factorisation and its computation are in the textbooks (Sections 5.1 to 5.4, pp. 208–250 of
{cite}`GolubVanLoan1996`; Theorem 3.1, p. 107 of {cite}`Demmel1997`; Section 3.4.3 and Theorem
3.8, pp. 82–84 and 113 of {cite}`QuarteroniSaccoSaleri2000`; pp. 613–615 of {cite}`Atkinson1989`),
and Sections 5-5 and 5-6, pp. 208–223 of {cite}`Hager1988`. The analysis of the rounding errors
above follows Higham's book (Chapters 18 and 19 of {cite}`Higham1996`), with explicit constants.
The factorisation of a unitary matrix into reflections and a diagonal matrix is used in quantum
physics for the construction of given unitary transformations {cite:p}`IvanovKyosevaVitanov2006`.

% formalisation-note

Mathlib contains the Gram–Schmidt process and the fact that it gives an upper triangular matrix of
coefficients, in the file `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`. A QR
factorisation of matrices was not found in Mathlib at this commit. It is in the file
`TauCeti/Analysis/Matrix/QR.lean` of Tau Ceti (by the Tau Ceti contributors), with existence and
uniqueness. Householder reflections are in the directory
`TauCeti/LinearAlgebra/Matrix/UnitaryGroup`, and least squares by QR factorisation is in
`TauCeti/Analysis/InnerProductSpace/LeastSquares/QR.lean`. No declaration was found for the
computation by successive reflections or rotations, the numbers of operations, pivoting of
columns, the modified Gram–Schmidt process, the perturbation of least squares solutions, or the
bounds for rounding errors.
