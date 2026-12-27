(sec-positive-definite-matrices)=
# Hermitian and positive definite matrices

A square matrix $A$ with real or complex entries is positive definite if it is Hermitian, that is, equal to its conjugate transpose, and if
the number $x^*Ax$ is positive for every column $x\neq0$. It is positive semidefinite if these numbers are only required to be $\geq0$.
For example, the matrix

$$
A=\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}
$$

is positive definite, since for a real column $x$ with the entries $x_1$, $x_2$, $x_3$

$$
x^{\mathsf T}Ax=2x_1^2-2x_1x_2+2x_2^2-2x_2x_3+2x_3^2=x_1^2+(x_1-x_2)^2+(x_2-x_3)^2+x_3^2,
$$

and this sum of squares is $0$ only for $x=0$. Such a sum of squares exists for every positive semidefinite matrix: they are the matrices
$B^*B$. The same matrices arise as the matrices of the inner products of finitely many vectors.

This page contains the definition of Hermitian matrices over a ring with an involution ({prf:ref}`def-hermitian-matrix`) and rules
for them ({prf:ref}`prop-rules-for-hermitian-matrices`); positive semidefinite and positive definite matrices
({prf:ref}`def-positive-definite-matrix`) and their rules, among them two forms of the Cauchy–Schwarz inequality
({prf:ref}`prop-rules-for-positive-semidefinite-matrices`); characterisations of positive semidefinite matrices
({prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`) and of positive definite matrices, together with the Gram matrices
of linearly independent vectors ({prf:ref}`thm-characterisations-of-positive-definite-matrices`); the square root
({prf:ref}`thm-square-root-of-a-positive-semidefinite-matrix`); block matrices and Schur complements
({prf:ref}`thm-positive-semidefinite-block-matrices`); the criteria with principal minors ({prf:ref}`thm-sylvester-criterion`);
Kronecker products and Hadamard products ({prf:ref}`thm-schur-product-theorem`); Hadamard's inequality for determinants
({prf:ref}`thm-hadamard-determinant-inequality`); and an example in which all this is computed
({prf:ref}`ex-matrices-with-equal-entries-off-the-diagonal`).

**Conventions.** The letters $I$, $J$, and $K$ stand for finite sets, which may be empty, and $M_{I,J}(S)$, $M_I(S)$, $1_I$, and
$A^{\mathsf T}$ have the same meaning as on the page Kronecker products and Hadamard products of matrices
([](#sec-kronecker-products)). If the elements of $I$ are numbered, the matrices in $M_I(S)$ become the matrices in $M_n(S)$ with
$n=|I|$. Another numbering permutes the rows and the columns in the same way, and this changes neither the determinant nor the rank nor the
eigenvalues of a matrix. So the results on numbered matrices apply. For $J\subseteq I$ and $A\in M_I(S)$, the *principal submatrix*
$A[J]\in M_J(S)$ is the matrix of the entries $a_{ij}$ with $i,j\in J$, and its determinant, for a commutative ring $S$, is a
*principal minor* of $A$. For $A\in M_n(S)$ the determinants of $A[\{1,\dots,k\}]$, for $k=1,\dots,n$, are the *leading minors* of
$A$. The determinant of the matrix with no rows and no columns is $1$.

The field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $z\geq0$ means that $z$ is a nonnegative real number. The columns in
$\mathbb{F}^I$ have the inner product $\langle x,y\rangle=y^*x=\sum_{i\in I}x_i\overline{y_i}$ and the norm $\|x\|=(x^*x)^{1/2}$, where
$y^*$ is the row with the entries $\overline{y_i}$. The columns of the unit matrix are the unit vectors $e_i$, for $i\in I$. All inner
products are linear in the first variable ({prf:ref}`def-hilbert-space`).

(sec-hermitian-matrices)=
## Hermitian matrices

An *involution* of a ring $S$ with unit element is a map $s\mapsto\bar s$ of $S$ into itself with $\overline{s+t}=\bar s+\bar t$,
$\overline{st}=\bar t\,\bar s$, and $\bar{\bar s}=s$ for all $s,t\in S$. Then $\bar1=1$. Examples are the complex conjugation of
$\mathbb{C}$ and, for a commutative ring, the identity.

:::{prf:definition} Hermitian matrices
:label: def-hermitian-matrix

Let $S$ be a ring with an involution $s\mapsto\bar s$, and let $I$ and $J$ be finite sets. The *conjugate transpose* of a matrix
$A=(a_{ij})\in M_{I,J}(S)$ is the matrix $A^*\in M_{J,I}(S)$ whose entry in the row $j$ and the column $i$ is $\overline{a_{ij}}$. A matrix
$A\in M_I(S)$ is *Hermitian* if $A^*=A$, that is, if $a_{ji}=\overline{a_{ij}}$ for all $i,j\in I$. If $S$ is commutative and the
involution is the identity, a Hermitian matrix is also called *symmetric*.
:::

For $\mathbb{F}=\mathbb{R}$ the involution is always the identity, and for $\mathbb{F}=\mathbb{C}$ it is the complex conjugation. The
diagonal entries of a Hermitian matrix over $\mathbb{C}$ are real. For matrices over $\mathbb{F}$ the conjugate transpose is that of
{prf:ref}`def-unitary-matrix`.

:::{prf:proposition} Rules for Hermitian matrices
:label: prop-rules-for-hermitian-matrices

Let $S$ be a ring with an involution, and let $A,B\in M_I(S)$ be Hermitian.

1. We have $(C+C')^*=C^*+C'^*$, $(CD)^*=D^*C^*$, and $C^{**}=C$ for all $C,C'\in M_{I,J}(S)$ and $D\in M_{J,K}(S)$.
1. The matrices $A+B$, $-A$, and $1_I$ are Hermitian. If $c\in S$ commutes with all entries of $A$ and $\bar c=c$, then $cA$ is
   Hermitian. The matrix $AB$ is Hermitian if and only if $AB=BA$.
1. For every $C\in M_{I,J}(S)$ the matrix $C^*AC\in M_J(S)$ is Hermitian. In particular $C^*C$ and $CC^*$ are Hermitian, and so is
   $A[J]$ for every $J\subseteq I$.
1. If $A$ is invertible, then $A^{-1}$ is Hermitian. If $S$ is commutative, then $\overline{\det A}=\det A$.
1. A matrix $C\in M_I(\mathbb{C})$ is Hermitian if and only if $x^*Cx$ is real for every $x\in\mathbb{C}^I$. For
   $C\in M_I(\mathbb{R})$ and $x\in\mathbb{R}^I$ we have $x^{\mathsf T}Cx=x^{\mathsf T}C_{\mathrm s}x$ with the symmetric matrix
   $C_{\mathrm s}=\frac12(C+C^{\mathsf T})$.
1. Let $S=\mathbb{F}$. Then there are an orthonormal basis $(u_i)_{i\in I}$ of $\mathbb{F}^I$ and real numbers $\lambda_i$ with
   $Au_i=\lambda_iu_i$ for all $i\in I$, and

   $$
   A=\sum_{i\in I}\lambda_iu_iu_i^*.
   $$

   The eigenvalues of $A$ are the numbers $\lambda_i$, we have $\det A=\prod_{i\in I}\lambda_i$, and $\operatorname{rank}A$ is the number of
   the $i\in I$ with $\lambda_i\neq0$.
:::

:::{prf:proof}
(1) The first and the third rule hold for each entry. The entry of $(CD)^*$ in the row $k$ and the column $i$ is
$\overline{\sum_jc_{ij}d_{jk}}=\sum_j\overline{d_{jk}}\,\overline{c_{ij}}$, which is the entry of $D^*C^*$ in this place.

(2) The statements on $A+B$, $-A$, and $1_I$ follow from (1) and $\bar1=1$. The entry of $(cA)^*$ in the row $j$ and the column $i$ is
$\overline{ca_{ij}}=\overline{a_{ij}}\,\bar c=a_{ji}c=ca_{ji}$. Finally $(AB)^*=B^*A^*=BA$ by (1).

(3) By (1) we have $(C^*AC)^*=C^*A^*C^{**}=C^*AC$. For $A=1_I$ this is the statement on $C^*C$, and with $C^*$ in place of $C$ it is the
statement on $CC^*$. For $A[J]$ the condition of the definition is a part of the condition for $A$.

(4) From $AA^{-1}=A^{-1}A=1_I$ and (1) we get $(A^{-1})^*A=A(A^{-1})^*=1_I$. So $(A^{-1})^*$ is the inverse of $A$. If $S$ is commutative,
the involution is a homomorphism of rings. Hence $\det A^*=\overline{\det A^{\mathsf T}}=\overline{\det A}$ by
{prf:ref}`prop-determinant-rules`(2) and {prf:ref}`prop-determinant-transpose`, and $A^*=A$.

(5) Let $T$ be the linear map $x\mapsto Cx$ of $\mathbb{F}^I$ into itself. For $x,y\in\mathbb{F}^I$ we have $\langle Tx,y\rangle=y^*Cx$ and
$\langle x,Ty\rangle=(Cy)^*x=y^*C^*x$. For the unit vectors $x=e_j$ and $y=e_i$ these numbers are the entries of $C$ and of $C^*$ in the
row $i$ and the column $j$. So $T$ is symmetric ({prf:ref}`def-self-adjoint-operator`(1)) if and only if $C$ is Hermitian. For
$\mathbb{F}=\mathbb{C}$, {prf:ref}`prop-quadratic-form`(4) says that $T$ is symmetric if and only if $\langle Tx,x\rangle=x^*Cx$ is
real for every $x$. For real $C$ and $x$ the number $x^{\mathsf T}Cx$ is equal to its transpose $x^{\mathsf T}C^{\mathsf T}x$. This gives
the second statement.

(6) By the proof of (5) the map $T\colon x\mapsto Ax$ is symmetric. By {prf:ref}`thm-finite-dimensional-spectral-theorem`(2) there are
an orthonormal basis $(u_i)_{i\in I}$ of $\mathbb{F}^I$ and real numbers $\lambda_i$ with $Au_i=\lambda_iu_i$, the eigenvalues of $T$ are
the numbers $\lambda_i$, and $Ax=\sum_i\lambda_i\langle x,u_i\rangle u_i=\sum_i\lambda_iu_iu_i^*x$ for all $x$. This is the formula for
$A$. As $A$ is the matrix of $T$ with respect to the unit vectors, $\det A=\det T=\prod_i\lambda_i$ by
{prf:ref}`cor-spectral-invariants`(1). The image of $T$ is spanned by the vectors $Au_i=\lambda_iu_i$, and so it has the basis of all
$u_i$ with $\lambda_i\neq0$.
:::

(sec-positive-semidefinite-matrices)=
## Positive semidefinite and positive definite matrices

:::{prf:definition} Positive semidefinite and positive definite matrices
:label: def-positive-definite-matrix

Let $\mathbb{F}$ be $\mathbb{R}$ or $\mathbb{C}$, let $I$ be a finite set, and let $A\in M_I(\mathbb{F})$. The matrix $A$ is
*positive semidefinite* if it is Hermitian and $x^*Ax\geq0$ for every $x\in\mathbb{F}^I$. It is *positive definite* if it is
Hermitian and $x^*Ax>0$ for every $x\in\mathbb{F}^I$ with $x\neq0$.
:::

So the condition $A^*=A$ is a part of both definitions. For $\mathbb{F}=\mathbb{C}$ it follows from the condition on the numbers $x^*Ax$,
since these numbers are then real ({prf:ref}`prop-rules-for-hermitian-matrices`(5)). For $\mathbb{F}=\mathbb{R}$ it does not
follow: the matrix

$$
C=\begin{pmatrix}1&1\\-1&1\end{pmatrix}
$$

is not symmetric, and $x^{\mathsf T}Cx=x_1^2+x_2^2>0$ for every real $x\neq0$. Its eigenvalues are the numbers $1+i$ and $1-i$. By the same
proposition, the numbers $x^{\mathsf T}Cx$ of a real matrix $C$ depend only on its symmetric part.

By the proof of {prf:ref}`prop-rules-for-hermitian-matrices`(5), a matrix $A\in M_I(\mathbb{F})$ is positive semidefinite if and
only if the linear map $x\mapsto Ax$ of $\mathbb{F}^I$ into itself is positive in the sense of {prf:ref}`def-positive-operator`.
Rules for positive operators are in {prf:ref}`prop-hilbert-positive-operators`, and for matrices with entries in a C*-algebra the
corresponding characterisations are in {prf:ref}`thm-positive-matrices`.

The matrix with no rows and no columns is positive definite, because there is no $x\neq0$. A $1\times1$ matrix $(a)$ is positive
semidefinite if and only if $a\geq0$, and positive definite if and only if $a>0$. A diagonal matrix with the diagonal entries $d_i$ is
positive semidefinite if and only if all $d_i$ are $\geq0$, and positive definite if and only if all $d_i$ are positive, since
$x^*Ax=\sum_id_i|x_i|^2$.

Such matrices also occur on other pages: the covariance matrix of random variables is positive semidefinite
([](#sec-variance-and-covariance)), a kernel with values in $\mathbb{F}$ is positive semidefinite if all its finite matrices are
({prf:ref}`def-positive-semidefinite-kernel`), and the Cartan matrix of a root system becomes positive definite if its columns are
multiplied by suitable positive numbers ({prf:ref}`prop-root-system-cartan-matrix`(2)).

:::{prf:proposition} Rules for positive semidefinite matrices
:label: prop-rules-for-positive-semidefinite-matrices

Let $A=(a_{ij})$ and $B$ be positive semidefinite matrices in $M_I(\mathbb{F})$.

1. The matrix $A+B$ is positive semidefinite, and so is $cA$ for every real $c\geq0$. If $A$ is positive definite, then $A+B$ is
   positive definite, and so is $cA$ for every real $c>0$.
1. For every $C\in M_{I,J}(\mathbb{F})$ the matrix $C^*AC\in M_J(\mathbb{F})$ is positive semidefinite. If $A$ is positive definite,
   then $C^*AC$ is positive definite if and only if the columns of $C$ are linearly independent. In particular this holds for $C^*C$.
   Moreover all principal submatrices $A[J]$ are positive semidefinite, and they are positive definite if $A$ is.
1. We have $a_{ii}\geq0$ for every $i\in I$, and $a_{ii}>0$ if $A$ is positive definite.
1. For all $x,y\in\mathbb{F}^I$ we have $|x^*Ay|^2\leq(x^*Ax)(y^*Ay)$. In particular $|a_{ij}|^2\leq a_{ii}a_{jj}$ for all $i,j\in I$. So
   if $a_{ii}=0$, then all entries in the row $i$ and in the column $i$ are $0$.
1. For $x\in\mathbb{F}^I$ we have $x^*Ax=0$ if and only if $Ax=0$.
1. The matrix $A$ is positive definite if and only if it is invertible. Then $A^{-1}$ is positive definite, and

   $$
   |x^*y|^2\leq(x^*Ax)(y^*A^{-1}y)\qquad\text{for all }x,y\in\mathbb{F}^I,
   $$

   with equality if and only if $Ax$ and $y$ are linearly dependent.
1. A real matrix is positive semidefinite as an element of $M_I(\mathbb{R})$ if and only if it is so as an element of
   $M_I(\mathbb{C})$. The same holds for positive definite.
:::

:::{prf:proof}
All matrices in the statement are Hermitian by {prf:ref}`prop-rules-for-hermitian-matrices`(2), (3), and (4).

(1) We have $x^*(A+B)x=x^*Ax+x^*Bx$ and $x^*(cA)x=c\,x^*Ax$.

(2) For $x\in\mathbb{F}^J$ we have $x^*C^*ACx=(Cx)^*A(Cx)\geq0$. If $A$ is positive definite, this number is $0$ if and only if $Cx=0$. So
$C^*AC$ is positive definite if and only if $Cx=0$ implies $x=0$, and this means that the columns of $C$ are linearly independent. The
matrix $1_I$ is positive definite, because $x^*x=\sum_i|x_i|^2$. The matrix $A[J]$ is $C^*AC$ for the matrix $C\in M_{I,J}(\mathbb{F})$
with the columns $e_j$ for $j\in J$, and these columns are linearly independent.

(3) We have $a_{ii}=e_i^*Ae_i$.

(4) Put $\langle x,y\rangle_A=y^*Ax$. This expression is linear in $x$, and $\overline{y^*Ax}=(y^*Ax)^*=x^*Ay$. So
$\langle\cdot,\cdot\rangle_A$ is a semi-inner product on $\mathbb{F}^I$ ({prf:ref}`def-hilbert-space`), and the first statement is
the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`) for it. The second one is the case $x=e_i$, $y=e_j$. If $a_{ii}=0$,
then $a_{ij}=0$ and $a_{ji}=\overline{a_{ij}}=0$ for every $j$.

(5) If $x^*Ax=0$, then (4) with $y=Ax$ gives $x^*A(Ax)=0$. As $A^*=A$, this number is $(Ax)^*(Ax)=\|Ax\|^2$. So $Ax=0$. The other direction
holds because $x^*Ax=x^*(Ax)$.

(6) By {prf:ref}`cor-invertible-matrices` the matrix $A$ is invertible if and only if $Ax\neq0$ for every $x\neq0$. By (5) this means
that $x^*Ax\neq0$ for every $x\neq0$, that is, that $A$ is positive definite. In this case $A^{-1}=(A^{-1})^*AA^{-1}$, since $A^{-1}$ is
Hermitian. The columns of $A^{-1}$ are linearly independent, so $A^{-1}$ is positive definite by (2). Moreover
$\langle\cdot,\cdot\rangle_A$ in the proof of (4) is now an inner product. For the vectors $x$ and $z=A^{-1}y$ we have

$$
\langle x,z\rangle_A=y^*A^{-1}Ax=y^*x\qquad\text{and}\qquad\langle z,z\rangle_A=y^*A^{-1}AA^{-1}y=y^*A^{-1}y.
$$

So the inequality is the Cauchy–Schwarz inequality for $x$ and $z$. Equality holds if and only if $x$ and $A^{-1}y$ are linearly dependent.
As $A$ is invertible, this is the case if and only if $Ax$ and $y$ are linearly dependent.

(7) Let $A\in M_I(\mathbb{R})$ be symmetric, and let $z=u+iv$ with $u,v\in\mathbb{R}^I$. Then

$$
z^*Az=(u-iv)^{\mathsf T}A(u+iv)=u^{\mathsf T}Au+v^{\mathsf T}Av,
$$

since $u^{\mathsf T}Av=v^{\mathsf T}Au$. If $u^{\mathsf T}Au\geq0$ for all $u\in\mathbb{R}^I$, then $z^*Az\geq0$ for all
$z\in\mathbb{C}^I$. If moreover $u^{\mathsf T}Au>0$ for all $u\neq0$, then $z^*Az>0$ for all $z\neq0$. The other directions hold because
$\mathbb{R}^I\subseteq\mathbb{C}^I$.
:::

Item (6) says that a positive semidefinite matrix with a determinant different from $0$ is positive definite. The zero matrix in
$M_I(\mathbb{F})$ is positive semidefinite, and for $I\neq\emptyset$ it is not positive definite. The product $AB$ of two positive
semidefinite matrices need not be Hermitian. An example is given by the matrices with the rows $(1,0)$, $(0,0)$ and $(1,1)$, $(1,1)$, whose
product has the rows $(1,1)$, $(0,0)$.

(sec-characterisations-of-positive-matrices)=
## Characterisations

:::{prf:theorem} Characterisations of positive semidefinite matrices
:label: thm-characterisations-of-positive-semidefinite-matrices

Let $A=(a_{ij})\in M_I(\mathbb{F})$ be Hermitian, and let $r=\operatorname{rank}A$. The following are equivalent.

1. The matrix $A$ is positive semidefinite.
1. Every eigenvalue of $A$ is $\geq0$.
1. There are a finite set $J$ and a matrix $B\in M_{J,I}(\mathbb{F})$ with $A=B^*B$.
1. There are an inner product space $E$ over $\mathbb{F}$ and vectors $v_i\in E$, for $i\in I$, with $a_{ij}=\langle v_j,v_i\rangle$ for
   all $i,j\in I$.
1. There are an integer $k\geq0$ and columns $w_1,\dots,w_k\in\mathbb{F}^I$ with $A=w_1w_1^*+\dots+w_kw_k^*$.

If they hold, then for a given finite set $J$ there is a matrix $B$ as in (3) if and only if $|J|\geq r$, and the least possible integer
$k$ in (5) is $r$.
:::

:::{prf:proof}
(1) implies (2): Let $Ax=\lambda x$ with $x\neq0$. Then $\lambda\|x\|^2=x^*Ax\geq0$, and so $\lambda\geq0$.

(2) implies (5), with $k=r$: Let $u_i$ and $\lambda_i$ be as in {prf:ref}`prop-rules-for-hermitian-matrices`(6). By (2) the numbers
$\lambda_i$ are $\geq0$, and exactly $r$ of them are not $0$. So $A$ is the sum of the $r$ matrices $w_iw_i^*$ with
$w_i=\sqrt{\lambda_i}\,u_i$ and $\lambda_i\neq0$.

(5) implies (3), with $|J|=k$: Let $W$ be the matrix with the columns $w_1,\dots,w_k$. The entry of $WW^*$ in the row $i$ and the column
$j$ is $\sum_l(w_l)_i\overline{(w_l)_j}$, so $WW^*=\sum_lw_lw_l^*=A$. Hence $A=B^*B$ for $B=W^*$.

(3) implies (4): Let $E=\mathbb{F}^J$, and let $v_i$ be the column $i$ of $B$. The entry of $B^*B$ in the row $i$ and the column $j$ is
$v_i^*v_j=\langle v_j,v_i\rangle$.

(4) implies (1): For $x\in\mathbb{F}^I$ we have

$$
x^*Ax=\sum_{i,j\in I}\overline{x_i}x_j\langle v_j,v_i\rangle=\Bigl\langle\sum_{j\in I}x_jv_j,\sum_{i\in I}x_iv_i\Bigr\rangle\geq0.
$$

Now let the conditions hold. If $A=B^*B$ with $B\in M_{J,I}(\mathbb{F})$, then $r=\operatorname{rank}B\leq|J|$ by
{prf:ref}`prop-rank-of-gram-matrices` and {prf:ref}`prop-rank-inequalities`(1). A sum as in (5) gives such a matrix with $|J|=k$, and
so $k\geq r$. A sum with $k=r$ exists by the step from (2) to (5). If $|J|\geq r$, we add $|J|-r$ columns $0$ to this sum. The step from
(5) to (3) then gives a matrix $B$ with $|J|$ rows.
:::

The bound for $|J|$ says that $A$ is the matrix of the inner products of vectors in $\mathbb{F}^k$ if and only if $k\geq r$. For $J=I$ it
shows that $B$ can always be a square matrix.

The proof uses the square roots of nonnegative real numbers and the spectral theorem. {prf:ref}`def-positive-definite-matrix` makes
sense for symmetric matrices over every ordered field, but there the theorem fails in general. Over $\mathbb{Q}$ the matrix $(2)$ is
positive semidefinite of rank $1$ and $2=1^2+1^2$, but $2$ is not of the form $b^2$, so that $|J|=1$ is not possible. In the ordered field
$\mathbb{Q}(\sqrt2)\subseteq\mathbb{R}$ the positive number $\sqrt2$ is not even a sum of squares, since the automorphism with
$\sqrt2\mapsto-\sqrt2$ would give squares with the sum $-\sqrt2$. Square roots are not needed for the rules (1) to (6) in
{prf:ref}`prop-rules-for-positive-semidefinite-matrices`: they hold for symmetric matrices over every ordered field.

The matrix $G=(\langle v_j,v_i\rangle)_{i,j\in I}$ in (4) is called the *Gram matrix* of the family $(v_i)_{i\in I}$. If
$\mathbb{F}=\mathbb{R}$ and the $v_i$ are a basis of $E\neq\{0\}$, it is the matrix of the inner product as a bilinear form
({prf:ref}`def-bilinear-form`), and $\det G$ is the square of the volume of the parallelepiped that the $v_i$ span
({prf:ref}`prop-volume-in-euclidean-vector-spaces`(3)).

:::{prf:theorem} Positive definite matrices and linear independence
:label: thm-characterisations-of-positive-definite-matrices

1. Let $(v_i)_{i\in I}$ be a finite family of vectors in an inner product space $E$ over $\mathbb{F}$, and let $G$ be its Gram matrix,
   with the entries $\langle v_j,v_i\rangle$. Then $x^*Gx=\bigl\|\sum_{i\in I}x_iv_i\bigr\|^2$ for every $x\in\mathbb{F}^I$. The rank of
   $G$ is the dimension of the subspace of $E$ that is spanned by the vectors $v_i$. The following are equivalent: the vectors $v_i$, for
   $i\in I$, are linearly independent; $G$ is positive definite; $\det G\neq0$.
1. Let $A\in M_I(\mathbb{F})$ be Hermitian. The following are equivalent: $A$ is positive definite; every eigenvalue of $A$ is positive;
   $A$ is positive semidefinite and $\det A\neq0$; $A=B^*B$ with an invertible matrix $B\in M_I(\mathbb{F})$; $A$ is the Gram matrix of a
   linearly independent family in an inner product space over $\mathbb{F}$. If they hold, then $\det A>0$.
:::

:::{prf:proof}
(1) The formula for $x^*Gx$ is the computation in the step from (4) to (1) of
{prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`. The matrix $G$ is Hermitian, since
$\overline{\langle v_j,v_i\rangle}=\langle v_i,v_j\rangle$, and so it is positive semidefinite by this theorem. Let
$L\colon\mathbb{F}^I\to E$ be the linear map with $Lx=\sum_ix_iv_i$. By {prf:ref}`prop-rules-for-positive-semidefinite-matrices`(5)
we have $Gx=0$ if and only if $x^*Gx=\|Lx\|^2=0$, that is, if and only if $Lx=0$. So $x\mapsto Gx$ and $L$ have the same kernel, and by
{prf:ref}`thm-rank-nullity` the ranks of $G$ and of $L$ are equal. The image of $L$ is spanned by the vectors $v_i$. These vectors are
linearly independent if and only if $\|Lx\|^2=x^*Gx$ is positive for every $x\neq0$, that is, if and only if $G$ is positive definite. By
{prf:ref}`prop-rules-for-positive-semidefinite-matrices`(6) and {prf:ref}`cor-invertible-matrices`(1) this is the case if and
only if $\det G\neq0$.

(2) If $A$ is positive definite and $Ax=\lambda x$ with $x\neq0$, then $\lambda\|x\|^2=x^*Ax>0$, and so $\lambda>0$. If all eigenvalues
are positive, then $A$ is positive semidefinite by {prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`, and $\det A>0$ by
{prf:ref}`prop-rules-for-hermitian-matrices`(6). Let $A$ be positive semidefinite with $\det A\neq0$. By
{prf:ref}`thm-characterisations-of-positive-semidefinite-matrices` with $J=I$ there is $B\in M_I(\mathbb{F})$ with $A=B^*B$, and
$\det(B^*)\det(B)=\det A\neq0$ by {prf:ref}`thm-determinant-product`. So $B$ is invertible. If $A=B^*B$ and $B$ is invertible, then
$A$ is the Gram matrix of the columns of $B$ in $\mathbb{F}^I$, which are linearly independent. By (1) the Gram matrix of a linearly
independent family is positive definite.
:::

A positive definite matrix $A$ is itself the Gram matrix of a basis: the unit vectors have the Gram matrix $A$ with respect to the inner
product $\langle x,y\rangle_A=y^*Ax$ on $\mathbb{F}^I$. Every inner product on $\mathbb{F}^I$ is of this form.

:::{prf:theorem} Square root of a positive semidefinite matrix
:label: thm-square-root-of-a-positive-semidefinite-matrix

Let $A\in M_I(\mathbb{F})$ be positive semidefinite. There is exactly one positive semidefinite matrix $R\in M_I(\mathbb{F})$ with
$R^2=A$. It is called the *square root* of $A$ and written $\sqrt A$. It has the following properties.

1. If $p$ is a polynomial with real coefficients such that $p(\lambda)=\sqrt\lambda$ for every eigenvalue $\lambda$ of $A$, then
   $\sqrt A=p(A)$. Such polynomials exist. So $\sqrt A$ commutes with every matrix in $M_I(\mathbb{F})$ that commutes with $A$, and if
   $A$ is real, then the square roots of $A$ in $M_I(\mathbb{R})$ and in $M_I(\mathbb{C})$ are the same matrix.
1. For $x\in\mathbb{F}^I$ we have $\sqrt A\,x=0$ if and only if $Ax=0$. The matrices $\sqrt A$ and $A$ have the same rank, and
   $\sqrt A$ is positive definite if and only if $A$ is.
:::

:::{prf:proof}
Let $u_i$ and $\lambda_i$, for $i\in I$, be as in {prf:ref}`prop-rules-for-hermitian-matrices`(6). Since $A$ has only finitely many
eigenvalues, and they are $\geq0$ ({prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`), there is a real polynomial $p$
with $p(\lambda)=\sqrt\lambda$ for every eigenvalue $\lambda$ of $A$ ({prf:ref}`thm-lagrange-interpolation`). Let $p$ be any such
polynomial, and let $R=p(A)$. Then $Ru_i=p(\lambda_i)u_i=\sqrt{\lambda_i}\,u_i$ for all $i$. Therefore
$R=\sum_i\sqrt{\lambda_i}\,u_iu_i^*=\sum_iw_iw_i^*$ with $w_i=\sqrt[4]{\lambda_i}\,u_i$, since both sides have the same product with each
$u_i$. So $R$ is Hermitian, it is positive semidefinite by the characterisation (5) in
{prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`, and $R^2=A$, because $R^2u_i=\lambda_iu_i=Au_i$ for all $i$.

Let $T\in M_I(\mathbb{F})$ be another positive semidefinite matrix with $T^2=A$. By
{prf:ref}`prop-rules-for-hermitian-matrices`(6) there are a basis $(v_i)_{i\in I}$ of $\mathbb{F}^I$ and real numbers $\mu_i$ with
$Tv_i=\mu_iv_i$, and $\mu_i\geq0$. Then $Av_i=T^2v_i=\mu_i^2v_i$. So $\mu_i^2$ is an eigenvalue of $A$, and
$p(A)v_i=p(\mu_i^2)v_i=\mu_iv_i=Tv_i$. Hence $T=p(A)=R$. This proves the uniqueness and the first two sentences in (1). A matrix that
commutes with $A$ commutes with $p(A)$. If $A$ is real, then $p(A)$ is real. An orthonormal basis of $\mathbb{R}^I$ that consists of
eigenvectors of $A$ is also an orthonormal basis of $\mathbb{C}^I$, so $A$ has the same eigenvalues in both cases, and the same $p$ can be
used.

(2) We have $A=R^*R$. So $R$ and $A$ have the same kernel and the same rank ({prf:ref}`prop-rank-of-gram-matrices`). By
{prf:ref}`prop-rules-for-positive-semidefinite-matrices`(6) and {prf:ref}`prop-rank-and-surjectivity`(3), a positive semidefinite matrix
in $M_I(\mathbb{F})$ is positive definite if and only if its rank is $|I|$.
:::

For $\mathbb{F}=\mathbb{C}$ the existence and the uniqueness are a special case of {prf:ref}`cor-square-root` on positive elements of
C*-algebras. Without the condition that $R$ is positive semidefinite there are other solutions of $R^2=A$: for every real number $t$ the
symmetric matrix with the rows $(\cos t,\sin t)$ and $(\sin t,-\cos t)$ has the square $1$.

(sec-positive-block-matrices)=
## Block matrices and principal minors

Let $I$ and $J$ be disjoint finite sets. A Hermitian matrix $M\in M_{I\cup J}(\mathbb{F})$ consists of the blocks $A=M[I]$ and $D=M[J]$,
which are Hermitian, a block $B\in M_{I,J}(\mathbb{F})$, and its conjugate transpose. If $A$ is positive definite, then $M$ is related to
the Schur complement $M/A=D-B^*A^{-1}B$ of {prf:ref}`def-schur-complement` by the factorisation in
{prf:ref}`thm-block-factorisation`. If $A$ is only positive semidefinite, the inverse does not exist, and its place is taken by a
solution $X$ of the equation $AX=B$.

:::{prf:theorem} Positive semidefinite block matrices
:label: thm-positive-semidefinite-block-matrices

Let $I$ and $J$ be disjoint finite sets, let $A\in M_I(\mathbb{F})$ and $D\in M_J(\mathbb{F})$ be Hermitian, let
$B\in M_{I,J}(\mathbb{F})$, and let $M\in M_{I\cup J}(\mathbb{F})$ be the matrix

$$
M=\begin{pmatrix}A&B\\B^*&D\end{pmatrix}.
$$

1. The matrix $M$ is positive semidefinite if and only if $A$ is positive semidefinite, there is a matrix $X\in M_{I,J}(\mathbb{F})$ with
   $AX=B$, and $D-X^*AX$ is positive semidefinite. The matrix $X^*AX=B^*X$ is the same for all solutions $X$ of $AX=B$.
1. If $A$ is positive definite, then $M$ is positive semidefinite if and only if $M/A=D-B^*A^{-1}B$ is positive semidefinite.
1. The matrix $M$ is positive definite if and only if $A$ is positive definite and $M/A$ is positive definite.
:::

:::{prf:proof}
Suppose first that $AX=B$. Then $B^*=X^*A$, and

$$
M=L^*NL\qquad\text{with}\qquad L=\begin{pmatrix}1_I&X\\0&1_J\end{pmatrix},\qquad N=\begin{pmatrix}A&0\\0&D-X^*AX\end{pmatrix},
$$

because $NL$ has the rows of blocks $(A,AX)$ and $(0,D-X^*AX)$, and the product with $L^*$ from the left adds $X^*$ times the first one to
the second one. The matrix $L$ is invertible, since the matrix with $-X$ in place of $X$ is its inverse, and $N=(L^{-1})^*ML^{-1}$. So by
{prf:ref}`prop-rules-for-positive-semidefinite-matrices`(2) the matrix $M$ is positive semidefinite (positive definite) if and only
if $N$ is. For a column with the parts $x\in\mathbb{F}^I$ and $y\in\mathbb{F}^J$, the number belonging to $N$ is
$x^*Ax+y^*(D-X^*AX)y$. Hence $N$ is positive semidefinite (positive definite) if and only if both $A$ and $D-X^*AX$ are.

(1) If the three conditions hold, then $M$ is positive semidefinite by this argument. Conversely, let $M$ be positive semidefinite. Then
$A=M[I]$ is positive semidefinite. Let $x\in\mathbb{F}^I$ with $Ax=0$, and let $z$ be the column with the parts $x$ and $0$. Then
$z^*Mz=x^*Ax=0$, and so $Mz=0$ by {prf:ref}`prop-rules-for-positive-semidefinite-matrices`(5). The second part of $Mz$ is $B^*x$, so
that $B^*x=0$. This means that every column of $B$ is orthogonal to every $x$ in the kernel of $A$. By
{prf:ref}`prop-adjoint-finite-dimensional`(2) and (3) and $A^*=A$, the orthogonal complement of the kernel of $A$ is the image of
$A$. So every column of $B$ has the form $Ax$, and there is a matrix $X$ with $AX=B$. By the first part of the proof, $D-X^*AX$ is positive
semidefinite. If also $AY=B$, then $X^*AX=B^*X=(AY)^*X=Y^*AX=Y^*B=Y^*AY$.

(2) The matrix $A$ is invertible, and $X=A^{-1}B$ is the only solution of $AX=B$. Here $X^*AX=B^*A^{-1}B$, since $A^{-1}$ is Hermitian. So
(2) follows from (1).

(3) If $M$ is positive definite, then so is $A=M[I]$. So in both directions $A$ is positive definite, the matrix $X=A^{-1}B$ solves
$AX=B$, and $D-X^*AX=M/A$. The statement now follows from the first part of the proof.
:::

The condition $AX=B$ in (1) cannot be omitted. For every real $d$ the matrix with the rows $(0,1)$ and $(1,d)$ has the determinant $-1$, so
it is not positive semidefinite, although $A=(0)$ and, for $d\geq0$, $D=(d)$ are. By symmetry the theorem also holds with the roles of $A$
and $D$ exchanged, for the Schur complement $M/D=A-BD^{-1}B^*$.

:::{prf:theorem} Sylvester's criterion
:label: thm-sylvester-criterion

Let $A\in M_n(\mathbb{F})$ be Hermitian. Then all principal minors of $A$ are real numbers.

1. The matrix $A$ is positive definite if and only if $\det A[\{1,\dots,k\}]>0$ for $k=1,\dots,n$.
1. The following are equivalent: $A$ is positive semidefinite; $\det A[J]\geq0$ for every nonempty subset $J$ of $\{1,\dots,n\}$; for
   $k=1,\dots,n$ the sum of the numbers $\det A[J]$ over all $J\subseteq\{1,\dots,n\}$ with $|J|=k$ is $\geq0$.
:::

:::{prf:proof}
The matrices $A[J]$ are Hermitian, and so their determinants are real ({prf:ref}`prop-rules-for-hermitian-matrices`(3) and (4)).

(1) If $A$ is positive definite, then so are its principal submatrices ({prf:ref}`prop-rules-for-positive-semidefinite-matrices`(2)),
and their determinants are positive ({prf:ref}`thm-characterisations-of-positive-definite-matrices`(2)). We prove the converse by
induction on $n$. For $n=0$ the matrix is positive definite, and for $n=1$ the statement holds because $A=(\det A)$. Let $n\geq2$, let the
$n$ leading minors be positive, and let $A'=A[\{1,\dots,n-1\}]$. By induction $A'$ is positive definite. The Schur complement $A/A'$ is a
$1\times1$ matrix, and by {prf:ref}`thm-schur-determinant-formula` its entry is $\det(A)/\det(A')>0$. So $A'$ and $A/A'$ are positive
definite, and $A$ is positive definite by {prf:ref}`thm-positive-semidefinite-block-matrices`(3).

(2) If $A$ is positive semidefinite, then so is $A[J]$, and its determinant is the product of its eigenvalues, which are $\geq0$
({prf:ref}`prop-rules-for-hermitian-matrices`(6) and {prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`). The
second condition implies the third one. Now let $c_k$ be the sum of the $\det A[J]$ with $|J|=k$, so that $c_0=1$, and let $c_k\geq0$ for
$k=1,\dots,n$. By {prf:ref}`prop-characteristic-polynomial`(1) the characteristic polynomial of $A$ is
$\sum_{k=0}^n(-1)^kc_kt^{n-k}$. For a real number $t>0$ its value at $-t$ is

$$
(-1)^n\sum_{k=0}^nc_kt^{n-k},
$$

and this is not $0$, since the sum is at least $t^n>0$. So $A$ has no negative eigenvalue ({prf:ref}`thm-eigenvalues-as-zeros`(1)). All
eigenvalues of $A$ are real by {prf:ref}`prop-rules-for-hermitian-matrices`(6), and so they are $\geq0$. Hence $A$ is positive
semidefinite.
:::

For semidefinite matrices the leading minors are not sufficient. The diagonal matrix with the diagonal entries $0$ and $-1$ is not positive
semidefinite, but its leading minors are $0$ and $0$. In (1) the sums of the principal minors can be used too: if all of them are positive,
then $A$ is positive semidefinite by (2), and it is positive definite because the last one is $\det A\neq0$. The number of the positive and
of the negative eigenvalues of a real symmetric matrix is the subject of Sylvester's law of inertia
({prf:ref}`thm-sylvester-law-of-inertia`).

(sec-products-of-positive-matrices)=
## Kronecker products and Hadamard products

The Kronecker product and the product of entries behave better than the product $AB$.

:::{prf:theorem} Schur product theorem
:label: thm-schur-product-theorem

Let $A=(a_{ij})\in M_I(\mathbb{F})$ and $B=(b_{ij})\in M_K(\mathbb{F})$ be positive semidefinite.

1. The Kronecker product $A\otimes B\in M_{I\times K}(\mathbb{F})$ is positive semidefinite. If $A$ and $B$ are positive definite, then
   $A\otimes B$ is positive definite.
1. If $K=I$, then the Hadamard product $A\circ B\in M_I(\mathbb{F})$, with the entries $a_{ij}b_{ij}$, is positive semidefinite. If $A$
   and $B$ are positive definite, then $A\circ B$ is positive definite.
1. Let $K=I\neq\emptyset$, let $\alpha$ and $\alpha'$ be the least and the greatest eigenvalue of $A$, and let $\beta$ and $\beta'$ be
   the least and the greatest of the numbers $b_{ii}$. Then

   $$
   \alpha\beta\leq\lambda\leq\alpha'\beta'\qquad\text{for every eigenvalue }\lambda\text{ of }A\circ B.
   $$

   In particular $A\circ B$ is positive definite if $A$ is positive definite and all diagonal entries of $B$ are positive.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-characterisations-of-positive-semidefinite-matrices` there are matrices $C$ and $D$ with $A=C^*C$ and $B=D^*D$.
Items (3) and (5) of {prf:ref}`prop-properties-of-kronecker-products` give

$$
A\otimes B=(C^*C)\otimes(D^*D)=(C^*\otimes D^*)(C\otimes D)=(C\otimes D)^*(C\otimes D),
$$

and this matrix is positive semidefinite. If $A$ and $B$ are positive definite, then they are invertible, so $A\otimes B$ is invertible by
{prf:ref}`prop-properties-of-kronecker-products`(6), and it is positive definite by
{prf:ref}`prop-rules-for-positive-semidefinite-matrices`(6).

(2) By {prf:ref}`prop-properties-of-hadamard-products`(2) the matrix $A\circ B$ is the principal submatrix of $A\otimes B$ that
belongs to the set of the pairs $(i,i)$ with $i\in I$. So (2) follows from (1) and
{prf:ref}`prop-rules-for-positive-semidefinite-matrices`(2).

(3) For $y\in\mathbb{F}^I$ we have

$$
\alpha\|y\|^2\leq y^*Ay\leq\alpha'\|y\|^2,
$$

since $y^*Ay=\sum_i\lambda_i|\langle y,u_i\rangle|^2$ and $\|y\|^2=\sum_i|\langle y,u_i\rangle|^2$ with $u_i$ and $\lambda_i$ as in
{prf:ref}`prop-rules-for-hermitian-matrices`(6) ({prf:ref}`prop-orthonormal-coordinates`(1)). Let $B=D^*D$ with
$D=(d_{li})\in M_I(\mathbb{F})$, so that $b_{ij}=\sum_l\overline{d_{li}}\,d_{lj}$. For $x\in\mathbb{F}^I$ let $y_l\in\mathbb{F}^I$ be the
column with the entries $d_{li}x_i$, for $i\in I$. Then

$$
x^*(A\circ B)x=\sum_{i,j,l\in I}\overline{x_i}a_{ij}\overline{d_{li}}\,d_{lj}x_j=\sum_{l\in I}y_l^*Ay_l
\qquad\text{and}\qquad\sum_{l\in I}\|y_l\|^2=\sum_{i,l\in I}|d_{li}|^2|x_i|^2=\sum_{i\in I}b_{ii}|x_i|^2.
$$

The last sum lies between $\beta\|x\|^2$ and $\beta'\|x\|^2$, and $\alpha,\beta\geq0$. So $x^*(A\circ B)x$ lies between
$\alpha\beta\|x\|^2$ and $\alpha'\beta'\|x\|^2$. If $x$ is an eigenvector of $A\circ B$ for $\lambda$, then
$x^*(A\circ B)x=\lambda\|x\|^2$. This proves the inequalities. If $A$ is positive definite and all $b_{ii}$ are positive, then
$\alpha\beta>0$, so all eigenvalues of $A\circ B$ are positive, and $A\circ B$ is positive definite by
{prf:ref}`thm-characterisations-of-positive-definite-matrices`(2).
:::

By (2) all matrices $(a_{ij}^m)_{i,j\in I}$ with $m\geq1$ are positive semidefinite if $A=(a_{ij})$ is. In (3) the roles of $A$ and $B$ can
be exchanged, and this gives other bounds. If some diagonal entry $b_{ii}$ is $0$, then the row $i$ of $B$ is $0$
({prf:ref}`prop-rules-for-positive-semidefinite-matrices`(4)), and $A\circ B$ is not positive definite.

(sec-hadamard-inequality)=
## Hadamard's inequality

The absolute value of the determinant of a real matrix is the volume of the parallelepiped that is spanned by its columns
({prf:ref}`thm-linear-images-of-lebesgue-measure`). The next theorem says that for given lengths of the edges this volume is largest if
the edges are orthogonal.

:::{prf:theorem} Hadamard's inequality for determinants
:label: thm-hadamard-determinant-inequality

1. Let $A=(a_{ij})\in M_I(\mathbb{F})$ be positive semidefinite. Then

   $$
   0\leq\det A\leq\prod_{i\in I}a_{ii},
   $$

   and $\det A=\prod_{i\in I}a_{ii}$ if and only if $A$ is a diagonal matrix or $a_{ii}=0$ for some $i\in I$.
1. Let $C\in M_I(\mathbb{F})$ be a matrix with the columns $c_j$, for $j\in I$. Then

   $$
   |\det C|\leq\prod_{j\in I}\|c_j\|,
   $$

   with equality if and only if the columns are pairwise orthogonal or one of them is $0$.
:::

:::{prf:proof}
(1) The determinant is the product of the eigenvalues, which are $\geq0$ ({prf:ref}`prop-rules-for-hermitian-matrices`(6) and
{prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`). If $a_{ii}=0$ for some $i$, then the row $i$ is $0$ by
{prf:ref}`prop-rules-for-positive-semidefinite-matrices`(4), and both sides of the inequality are $0$. So let all $a_{ii}$ be
positive. If $A$ is diagonal, then equality holds. If $A$ is not positive definite, then $\det A=0$
({prf:ref}`thm-characterisations-of-positive-definite-matrices`(2)), so the inequality is strict, and $A$ is not diagonal, because a
diagonal matrix with positive diagonal entries is positive definite.

It remains to show for positive definite $A\in M_n(\mathbb{F})$ that $\det A\leq a_{11}\cdots a_{nn}$, and that $A$ is diagonal if equality
holds. For $n\leq1$ this is true. Let $n\geq2$, and write

$$
A=\begin{pmatrix}A'&b\\b^*&d\end{pmatrix}\qquad\text{with}\qquad A'\in M_{n-1}(\mathbb{F}),\quad b\in\mathbb{F}^{n-1},\quad d=a_{nn}>0.
$$

The matrices $A'$ and $A'^{-1}$ are positive definite, so $\det A'>0$ and $b^*A'^{-1}b\geq0$, with equality only for $b=0$. By
{prf:ref}`thm-schur-determinant-formula` and by induction

$$
\det A=\det(A')(d-b^*A'^{-1}b)\leq\det(A')d\leq a_{11}\cdots a_{nn}.
$$

If $\det A=a_{11}\cdots a_{nn}$, then both inequalities are equalities. The first one gives $b=0$, and the second one, by induction, that
$A'$ is diagonal. So $A$ is diagonal.

(2) The matrix $A=C^*C$ is positive semidefinite and has the entries $a_{ij}=c_i^*c_j=\langle c_j,c_i\rangle$. In particular
$a_{jj}=\|c_j\|^2$. {prf:ref}`prop-determinant-transpose` and {prf:ref}`prop-determinant-rules`(2) give $\det C^*=\overline{\det C}$, and
so $\det A=|\det C|^2$ by {prf:ref}`thm-determinant-product`. The matrix $A$ is diagonal if and only if the columns are pairwise
orthogonal. So (2) follows from (1).
:::

By (2) for the transpose, the same inequality holds with the rows of $C$. If the entries of a complex matrix with $n$ rows and $n$ columns
have absolute values at most $1$, then its columns have norms at most $\sqrt n$, so that by (2) its determinant has absolute value at most
$n^{n/2}$, and by {prf:ref}`thm-determinant-of-hadamard-matrices`(2) on the page Circulant matrices and Hadamard matrices
([](#sec-circulant-and-hadamard-matrices)) equality holds exactly for the complex Hadamard matrices.

(sec-example-of-positive-definite-matrices)=
## An example

:::{prf:example} Matrices with equal entries off the diagonal
:label: ex-matrices-with-equal-entries-off-the-diagonal

Let $n\geq2$, let $c$ be a real number, and let $E_c\in M_n(\mathbb{R})$ be the matrix with the entries $1$ on the diagonal and $c$ off the
diagonal. Let $e$ be the column with all entries $1$. Then $E_c=(1-c)1_n+c\,ee^{\mathsf T}$.

1. We have $E_ce=(1+(n-1)c)e$, and $E_cx=(1-c)x$ for every $x$ that is orthogonal to $e$. So the eigenvalues are $1+(n-1)c$ and, $n-1$
   times, $1-c$, and $\det E_c=(1-c)^{n-1}(1+(n-1)c)$. Hence $E_c$ is positive semidefinite if and only if $-\frac1{n-1}\leq c\leq1$, and
   positive definite if and only if $-\frac1{n-1}<c<1$.
1. The leading minors are $(1-c)^{k-1}(1+(k-1)c)$ for $k=1,\dots,n$, since they are the determinants of matrices of the same kind. They
   are all positive if and only if $-\frac1{n-1}<c<1$, as {prf:ref}`thm-sylvester-criterion`(1) says.
1. By {prf:ref}`thm-characterisations-of-positive-semidefinite-matrices` there are $n$ unit vectors $v_1,\dots,v_n$ in a real inner
   product space with $\langle v_i,v_j\rangle=c$ for all $i\neq j$ if and only if $-\frac1{n-1}\leq c\leq1$. The dimension of the space that
   they span is the rank of $E_c$ ({prf:ref}`thm-characterisations-of-positive-definite-matrices`(1)): it is $1$ for $c=1$, $n-1$ for
   $c=-\frac1{n-1}$, and $n$ in the other cases. For $n=3$ and $c=-\frac12$ these are three unit vectors in a plane with the angles $2\pi/3$
   between them.
1. If $-\frac1{n-1}\leq c\leq1$, then

   $$
   \sqrt{E_c}=\sqrt{1-c}\;1_n+\frac{\sqrt{1+(n-1)c}-\sqrt{1-c}}{n}\,ee^{\mathsf T}.
   $$

   This matrix is symmetric, it has the eigenvectors in (1) with the eigenvalues $\sqrt{1+(n-1)c}$ and $\sqrt{1-c}$, and so it is positive
   semidefinite and its square is $E_c$.
1. We have $E_c\circ E_d=E_{cd}$. By {prf:ref}`thm-schur-product-theorem`(3) the eigenvalues of $E_{cd}$ lie between the least
   and the greatest eigenvalue of $E_c$, if $E_c$ and $E_d$ are positive semidefinite.
1. Hadamard's inequality says that $(1-c)^{n-1}(1+(n-1)c)\leq1$ for $-\frac1{n-1}\leq c\leq1$, with equality only for $c=0$.
:::

% history

Sylvester showed in 1853 how the number of the positive squares in a representation of a real quadratic form as a sum of squares with
coefficients can be found from the leading minors $D_1,\dots,D_n$ of its matrix: it is the number of the continuations of sign in the
series $1,D_1,\dots,D_n$. The rule needs that no $D_k$ is $0$. If all $D_k$ are positive, then all squares are positive, and this is
one half of {prf:ref}`thm-sylvester-criterion`(1). According to Sylvester, a part of his rule was given by Cauchy many years before
(Section IV, Articles 44 and 45 of {cite}`Sylvester1853`). Gallier and Quaintance prove the criterion with leading minors for real matrices,
state it also for complex matrices, and call it Sylvester's criterion
(p. 295 and Proposition 8.11, pp. 300–301 of {cite}`GallierQuaintance2026`).

Gram studied in 1883 the approximation of functions by the method of least squares. For functions $X_i$ of a variable $x$ and positive
weights $v_x$ he used the numbers $p_{ik}=\sum_xv_xX_iX_k$ and the symmetric determinants of these numbers (pp. 42–44 of {cite}`Gram1883`).
These are inner products of functions. In the book of Gallier and Quaintance the determinant of the inner products of finitely many
vectors is called their Gram determinant (Problem 12.9, p. 499 of {cite}`GallierQuaintance2026`).

Hadamard proved his inequality in 1893. For $p$ rows of a complex matrix with a determinant different from $0$ he considered the matrix of
the products of one row with the conjugate of another one, and he showed that its determinant is at most the product of its diagonal
elements, with equality only if all other elements are $0$. For all rows of the matrix this gives the inequality for its determinant
(Nos. 2–4, pp. 240–242 of {cite}`Hadamard1893`). Axler proves the inequality for the columns of a matrix with a factorisation into a unitary
and a triangular matrix, and the inequality for the diagonal entries is one of his exercises (Result 9.66, p. 365, and Exercises 18 and 19 of Section 9C, p. 368 of {cite}`Axler2024`).

The theorem on the product of the entries was published by Schur in 1911, with the remark that it seems not to be known in spite of its
simplicity. He writes the second form as a sum of squares of absolute values, and this gives both the positivity and the bounds for the
eigenvalues in {prf:ref}`thm-schur-product-theorem`(3) (Section 4, Theorem VII, pp. 14–15 of {cite}`Schur1911`). Marcus and Khan observed in
1959 that the Hadamard product is a principal submatrix of the Kronecker product, and they derived the positivity and inequalities for all
eigenvalues from this (pp. 81–82 of {cite}`MarcusKhan1959`). The proof of {prf:ref}`thm-schur-product-theorem`(2) follows them.

The characterisations of positive semidefinite matrices and the square root are given here as in the book of Axler, who treats operators on
finite-dimensional inner product spaces (Definition 7.7 and Results 7.12 to 7.62, pp. 231–266, with the exercises on pp. 255–256 of {cite}`Axler2024`). The criterion for block matrices is in the book of Boyd and Vandenberghe for real matrices; if the block $A$ is
not invertible, they use its pseudo-inverse (Appendix A.5.2, p. 647, and Appendix A.5.5, pp. 650–651 of {cite}`BoydVandenberghe2004`). Hermitian
matrices and the criterion with the eigenvalues are also in the book of Gallier and Quaintance, a manuscript that has not been refereed
(Section 8.9, p. 292, and Proposition 22.3, p. 752 of {cite}`GallierQuaintance2026`).

% formalisation-note

In Mathlib, Hermitian matrices are in `Mathlib/LinearAlgebra/Matrix/Hermitian.lean` (by Alexander Bentkamp), with the conjugate
transpose from `Mathlib/LinearAlgebra/Matrix/ConjTranspose.lean` (by Ellen Arlt, Blair Shi, Sean Leather, Mario Carneiro, Johan
Commelin, and Lu-Ming Zhang) and `Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean` (by Kenny Lau, Chris Hughes, and Anne
Baanen). Positive semidefinite and positive definite matrices are in `Mathlib/LinearAlgebra/Matrix/PosDef.lean` (by Alexander
Bentkamp and Mohanad Ahmed). Being Hermitian is a part of both definitions there too. The entries are in a ring with an involution and a
partial order. The index type may be infinite, and then the condition is stated for vectors with finitely many entries different from $0$.
Inner products are conjugate linear in the first variable, so the entry of the Gram matrix in the row $i$ and the column $j$ is written
with $v_i$ before $v_j$; it is the same number as here. The other files are for real and complex matrices, for operators, or for
C*-algebras: `Mathlib/Analysis/Matrix/Hermitian.lean` and `Mathlib/Analysis/Matrix/Spectrum.lean` (both by Alexander
Bentkamp), `Mathlib/Analysis/Matrix/PosDef.lean` (by Alexander Bentkamp and Mohanad Ahmed),
`Mathlib/Analysis/Matrix/Order.lean` (by Monica Omar), `Mathlib/Analysis/InnerProductSpace/GramMatrix.lean` (by Peter
Pfaffelhuber), `Mathlib/Analysis/InnerProductSpace/Positive.lean` (by Anatole Dedecker),
`Mathlib/Analysis/InnerProductSpace/Symmetric.lean` (by Moritz Doll, Frédéric Dupuis, and Heather Macbeth),
`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Basic.lean` (by Frédéric Dupuis), and
`Mathlib/Analysis/CStarAlgebra/ContinuousFunctionalCalculus/Commute.lean` (by Jireh Loreaux). The files of Tau Ceti are by the Tau
Ceti contributors if no other author is named: `TauCeti/LinearAlgebra/Matrix/OfReal.lean`,
`TauCeti/LinearAlgebra/Matrix/PosDef/Rank.lean`, `TauCeti/LinearAlgebra/Matrix/PosDef/Sylvester.lean` (by Codex),
`TauCeti/LinearAlgebra/Matrix/SchurComplement.lean` (by Claude), `TauCeti/Analysis/Matrix/GramFactorization.lean`,
`TauCeti/Analysis/Matrix/Sqrt.lean`, `TauCeti/Analysis/Matrix/PosSemidef/Basic.lean`,
`TauCeti/Analysis/Matrix/PosSemidef/Block.lean`, `TauCeti/Analysis/Matrix/PosSemidef/FinTwo.lean`,
`TauCeti/Analysis/Matrix/PosSemidef/Oppenheim.lean`, `TauCeti/Analysis/InnerProductSpace/Gram/Rank.lean`,
`TauCeti/Analysis/InnerProductSpace/Gram/Hadamard.lean`, and
`TauCeti/Analysis/InnerProductSpace/Positive/SquareRoot.lean`. The criterion for semidefinite matrices with all principal minors,
for more than two rows, the bounds for the eigenvalues of a Hadamard product, and the example have no link.
