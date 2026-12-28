(sec-gaussian-elimination)=
# Gaussian elimination and linear equations

A system of linear equations is solved by adding multiples of one equation to another until the unknowns can be read off one after the
other. In terms of the matrix of the system, this transforms a matrix by operations on its rows into a staircase form, the row echelon
form. For example,

$$
A=\begin{pmatrix}1&2&1\\2&4&5\end{pmatrix}\ \longrightarrow\ \begin{pmatrix}1&2&1\\0&0&3\end{pmatrix}\ \longrightarrow\ \begin{pmatrix}1&2&1\\0&0&1\end{pmatrix}\ \longrightarrow\ \begin{pmatrix}1&2&0\\0&0&1\end{pmatrix}.
$$

Many questions can be answered in this way: whether a system has a solution, how many parameters the solutions have, what the rank of a
matrix is, and whether a matrix is invertible. Every step is the multiplication by an invertible matrix of a simple kind, so elimination
also gives theorems on the generation of groups of matrices.

This page contains the elementary matrices ({prf:ref}`def-elementary-matrices` and
{prf:ref}`prop-elementary-row-operations`); the echelon forms ({prf:ref}`def-row-echelon-form`), which exist
({prf:ref}`thm-existence-of-reduced-row-echelon-form`), show the rank ({prf:ref}`prop-pivots-and-rank`), and are unique if they
are reduced ({prf:ref}`thm-uniqueness-of-reduced-row-echelon-form`); criteria for invertible matrices
({prf:ref}`thm-invertible-and-elementary-matrices`) and for matrices that differ by row operations
({prf:ref}`prop-row-equivalence`); the solutions of systems of linear equations ({prf:ref}`thm-solutions-of-linear-systems`);
and the reduction of square matrices to diagonal form by transvections ({prf:ref}`thm-reduction-by-transvections`), with its
consequences for the special linear group ({prf:ref}`thm-special-linear-group-transvections`) and for scalar matrices
({prf:ref}`prop-commuting-with-transvections`).

**Conventions.** On this page $K$ is a field and $R$ is a commutative ring with unit element. Matrices and their rank are those of
the page Matrices of linear maps and the rank ([](#sec-matrices-of-linear-maps)). For a matrix with $n$ rows, $e_{ij}\in M_n(R)$ is
the matrix whose entry in the $i$-th row and the $j$-th column is $1$ and whose other entries are $0$. So $e_{ij}A$ has the $j$-th row of
$A$ as its $i$-th row, and its other rows are $0$.

(sec-elementary-row-operations)=
## Elementary row operations

:::{prf:definition} Elementary matrices
:label: def-elementary-matrices

Let $n\geq1$. The *elementary matrices* in $M_n(R)$ are the following matrices, where $i,j\in\{1,\dots,n\}$.

1. $E_{ij}(c)=1_n+c\,e_{ij}$ for $i\neq j$ and $c\in R$. These matrices are called *transvections*.
1. $D_i(c)$ for a unit $c$ of $R$: the diagonal matrix with the entry $c$ in the $i$-th place and the entries $1$ in the other places.
1. $S_{ij}$ for $i\neq j$: the matrix that arises from $1_n$ by exchanging the $i$-th and the $j$-th row.

The *elementary row operations* on matrices with $n$ rows are the addition of a multiple of one row to another row, the
multiplication of a row by a unit of $R$, and the exchange of two rows.
:::

:::{prf:proposition} Row operations as multiplications
:label: prop-elementary-row-operations

Let $i\neq j$, $c,d\in R$, and let $u$ be a unit of $R$.

1. Let $A$ be a matrix with $n$ rows. The matrix $E_{ij}(c)A$ arises from $A$ by adding $c$ times the $j$-th row to the $i$-th row,
   $D_i(u)A$ by multiplying the $i$-th row by $u$, and $S_{ij}A$ by exchanging the $i$-th and the $j$-th row. If $A$ is a matrix with $n$
   columns, then $AE_{ij}(c)$ arises from $A$ by adding $c$ times the $i$-th column to the $j$-th column.
1. We have $E_{ij}(c)E_{ij}(d)=E_{ij}(c+d)$. The elementary matrices are invertible, with $E_{ij}(c)^{-1}=E_{ij}(-c)$,
   $D_i(u)^{-1}=D_i(u^{-1})$, and $S_{ij}^{-1}=S_{ij}$.
1. We have $\det E_{ij}(c)=1$, $\det D_i(u)=u$, and $\det S_{ij}=-1$.
:::

:::{prf:proof}
(1) We have $E_{ij}(c)A=A+c\,e_{ij}A$, and $e_{ij}A$ has the $j$-th row of $A$ as its $i$-th row and zeros elsewhere. The other cases are
similar; for the columns, $Ae_{ij}$ has the $i$-th column of $A$ as its $j$-th column and zeros elsewhere.

(2) follows from (1), applied to $A=E_{ij}(d)$, $D_i(u^{-1})$, and $S_{ij}$.

(3) By (1) the three matrices arise from $1_n$ by row operations, so {prf:ref}`prop-determinant-rules`(1) gives their determinants.
:::

(sec-echelon-forms)=
## Echelon forms

:::{prf:definition} Row echelon form and row equivalence
:label: def-row-echelon-form

Let $A=(a_{ij})\in M_{m,n}(K)$.

1. If the $i$-th row of $A$ is not $0$, then its first entry $a_{ij}\neq0$ is the *pivot* of the row.
1. The matrix $A$ is in *row echelon form* if there are a number $r$ with $0\leq r\leq m$ and columns $j_1<j_2<\dots<j_r$ such
   that, for $i\leq r$, the $i$-th row is not $0$ and has its pivot in the column $j_i$, and the rows with the numbers $i>r$ are $0$.
1. The matrix $A$ is in *reduced row echelon form* if, in addition, every pivot is $1$ and is the only entry of its column that is
   not $0$.
1. Matrices $A,B\in M_{m,n}(K)$ are *row equivalent* if $B=QA$ with an invertible matrix $Q\in M_m(K)$.
:::

A matrix with the entries $a_{ij}$ is in row echelon form if and only if the following holds for $i<i'$ and every column $j$: if the
entries of the $i$-th row to the left of the column $j$ are $0$, then $a_{i'j}=0$.

:::{prf:theorem} Gaussian elimination
:label: thm-existence-of-reduced-row-echelon-form

Every matrix $A\in M_{m,n}(K)$ can be transformed into a matrix in reduced row echelon form by finitely many elementary row operations.
:::

:::{prf:proof}
We use induction on the number $n$ of columns. For $n=0$ there is nothing to prove. Let $n\geq1$, and let $A'$ be the matrix of the first
$n-1$ columns of $A$. By induction, row operations transform $A'$ into a matrix in reduced row echelon form with $r$ rows that are not
$0$. The same operations transform $A$ into a matrix $B=(b_{ij})$. If $b_{in}=0$ for every $i>r$, then $B$ is in reduced row echelon form,
with the same pivots.

Otherwise let $i>r$ with $b_{in}\neq0$. We exchange the $i$-th and the $(r+1)$-th row, multiply the new $(r+1)$-th row by the inverse of
its last entry, and add multiples of this row to the other rows such that all other entries of the last column become $0$. The rows of $B$
with numbers greater than $r$ have the entries $0$ in the first $n-1$ columns, so the first $n-1$ columns do not change. The result is in
reduced row echelon form, with one more pivot in the row $r+1$ and the last column.
:::

:::{prf:proposition} Pivots and the rank
:label: prop-pivots-and-rank

Let $A\in M_{m,n}(K)$ be in row echelon form with the pivots in the columns $j_1<\dots<j_r$.

1. The first $r$ rows of $A$ form a basis of the row space, and the columns of $A$ with the numbers $j_1,\dots,j_r$ form a basis of the
   column space. In particular $\operatorname{rank}A=r$.
1. If $C$ is row equivalent to $A$, then $C$ and $A$ have the same row space, $\operatorname{rank}C=r$, and the columns of $C$ with the
   numbers $j_1,\dots,j_r$ form a basis of the column space of $C$.
:::

:::{prf:proof}
(1) The other rows are $0$, so the first $r$ rows span the row space. Suppose that a linear combination of them with the coefficients
$c_1,\dots,c_r$, not all $0$, is $0$, and let $i$ be the least number with $c_i\neq0$. The entry of the combination in the column $j_i$ is
$c_ia_{ij_i}$, because the rows after the $i$-th have their pivots to the right of this column. So $c_ia_{ij_i}=0$, a contradiction. Hence
the row space has the dimension $r$, and $\operatorname{rank}A=r$ by {prf:ref}`thm-row-rank-column-rank`. Now suppose that a linear
combination of the columns with the numbers $j_1,\dots,j_r$ and the coefficients $d_1,\dots,d_r$ is $0$, and let $k$ be the greatest
number with $d_k\neq0$. The entry of the combination in the $k$-th row is $d_ka_{kj_k}$, because the $k$-th row has the entries $0$ to the
left of its pivot. This is again a contradiction. So the $r$ columns are linearly independent, and they form a basis of the column space,
which has the dimension $r$.

(2) Let $C=QA$. The rows of $C$ are linear combinations of the rows of $A$, and conversely since $A=Q^{-1}C$. The bijective linear map
$x\mapsto Qx$ takes the $j$-th column of $A$ to the $j$-th column of $C$ for every $j$, and hence the column space of $A$ to that of $C$.
:::

:::{prf:theorem} Invertible matrices and elementary matrices
:label: thm-invertible-and-elementary-matrices

For $A\in M_n(K)$ the following are equivalent.

1. The matrix $A$ is invertible.
1. The equation $Ax=0$ has only the solution $x=0$ in $K^n$.
1. Elementary row operations transform $A$ into $1_n$.
1. The matrix $A$ is a product of elementary matrices.

If elementary row operations transform the matrix $(A\mid1_n)$ with $2n$ columns into $(1_n\mid B)$, then $B=A^{-1}$.
:::

:::{prf:proof}
(1) and (2) are equivalent by {prf:ref}`prop-rank-and-surjectivity`. Suppose that (1) holds. By
{prf:ref}`thm-existence-of-reduced-row-echelon-form` row operations transform $A$ into a matrix $C$ in reduced row echelon form. By
{prf:ref}`prop-elementary-row-operations` $C=QA$ with an invertible matrix $Q$, so $C$ is invertible and has the rank $n$. By
{prf:ref}`prop-pivots-and-rank` $C$ has $n$ pivots in its $n$ columns. So the $j$-th column of $C$ has the entry $1$ in the $j$-th
row and the entries $0$ in the other rows, and $C=1_n$. This is (3). If (3) holds, then $1_n=E_k\cdots E_1A$ with elementary matrices
$E_1,\dots,E_k$, so $A=E_1^{-1}\cdots E_k^{-1}$, and these inverses are elementary matrices. Finally, (4) implies (1), since elementary
matrices are invertible.

For the last statement, the row operations multiply $(A\mid1_n)$ from the left by a matrix $Q$, and the result is $(QA\mid Q)$. So
$QA=1_n$ and $B=Q=A^{-1}$.
:::

:::{prf:proposition} Row equivalence
:label: prop-row-equivalence

For $A,B\in M_{m,n}(K)$ the following are equivalent.

1. The matrices $A$ and $B$ are row equivalent.
1. Elementary row operations transform $A$ into $B$.
1. The matrices $A$ and $B$ have the same row space.
1. The equations $Ax=0$ and $Bx=0$ have the same solutions in $K^n$.
:::

:::{prf:proof}
An elementary row operation is the multiplication by an elementary matrix ({prf:ref}`prop-elementary-row-operations`), and the
products of elementary matrices are the invertible matrices ({prf:ref}`thm-invertible-and-elementary-matrices`). So (1) and (2) are
equivalent, and (1) implies (3) by the argument for {prf:ref}`prop-pivots-and-rank`(2). If (3) holds, then so does (4), because
$Ax=0$ if and only if $yx=0$ for every row $y$ in the row space of $A$.

Suppose that (4) holds, and let $U$ and $W$ be the images of the linear maps $x\mapsto Ax$ and $x\mapsto Bx$ from $K^n$ to $K^m$. Since
the two maps have the same kernel, there is a well-defined bijective linear map $g\colon U\to W$ with $g(Ax)=Bx$ for every $x\in K^n$.
Extend a basis of $U$ and its image under $g$ to bases of $K^m$. Both extensions add $m-\dim U$ elements, so $g$ extends to a bijective
linear map $K^m\to K^m$. Its matrix $Q$ is invertible, and $QAx=Bx$ for every $x$. So $B=QA$, which is (1).
:::

:::{prf:theorem} Uniqueness of the reduced row echelon form
:label: thm-uniqueness-of-reduced-row-echelon-form

For every $A\in M_{m,n}(K)$ there is exactly one matrix in reduced row echelon form that is row equivalent to $A$. So every sequence of
elementary row operations that transforms $A$ into a matrix in reduced row echelon form has the same result.
:::

:::{prf:proof}
{prf:ref}`thm-existence-of-reduced-row-echelon-form` and {prf:ref}`prop-elementary-row-operations` give the existence. Let
$C=(c_{ij})$ be in reduced row echelon form and row equivalent to $A$, with the pivots in the columns $j_1<\dots<j_r$. We show that $A$
determines $C$.

The column $j_k$ of $C$ is the $k$-th standard basis vector of $K^m$. It is not a linear combination of the columns to its left, since
these have the entry $0$ in the $k$-th row. A column $j$ that contains no pivot is the linear combination of the columns $j_k$ with the
coefficients $c_{kj}$ $(k=1,\dots,r)$, and $c_{kj}=0$ if $j_k>j$. So it is a linear combination of the columns to its left. Now $A=QC$
with an invertible matrix $Q$, and $x\mapsto Qx$ is bijective. Hence the numbers $j_1,\dots,j_r$ are exactly the numbers of the columns of
$A$ that are not linear combinations of the columns to their left. For every $j$ the entries $c_{1j},\dots,c_{rj}$ are the coefficients of
the $j$-th column of $A$ in the basis of the column space that consists of the columns of $A$ with the numbers $j_1,\dots,j_r$
({prf:ref}`prop-pivots-and-rank`(2)). The other rows of $C$ are $0$. So $C$ is determined by $A$. The last statement follows from
this and from {prf:ref}`prop-elementary-row-operations`.
:::

A row echelon form that is not reduced is not unique, but the number of its pivots and their columns are, by the same proof.

(sec-systems-of-linear-equations)=
## Systems of linear equations

For $A\in M_{m,n}(K)$ and $b\in K^m$ let $(A\mid b)$ be the matrix with $n+1$ columns that arises from $A$ by adding $b$ as the last
column.

:::{prf:theorem} Solutions of systems of linear equations
:label: thm-solutions-of-linear-systems

Let $A\in M_{m,n}(K)$ have the rank $r$, let $b\in K^m$, and let $N=\{x\in K^n\mid Ax=0\}$.

1. The equation $Ax=b$ has a solution $x\in K^n$ if and only if $\operatorname{rank}(A\mid b)=\operatorname{rank}A$.
1. If $x_0$ is a solution of $Ax=b$, then $x_0+N$ is the set of all solutions. The dimension of $N$ is $n-r$. So there is at most one
   solution if and only if $r=n$.
1. The equation $Ax=b$ has a solution for every $b\in K^m$ if and only if $r=m$.
1. If $m<n$, then $Ax=0$ has a solution $x\neq0$. If $m=n$ and $Ax=0$ has only the solution $x=0$, then $Ax=b$ has exactly one solution
   for every $b\in K^n$.
1. Let $(C\mid d)$ be in reduced row echelon form and row equivalent to $(A\mid b)$, with $C=(c_{ij})\in M_{m,n}(K)$ and $d\in K^m$. If
   the last column contains a pivot, then $Ax=b$ has no solution. Otherwise let $j_1<\dots<j_r$ be the columns of the pivots, and let $F$
   be the set of the other numbers in $\{1,\dots,n\}$. For every choice of elements $x_j\in K$ for $j\in F$ there is exactly one solution
   of $Ax=b$ with these coordinates, and it is given by

   $$
   x_{j_k}=d_k-\sum_{j\in F}c_{kj}x_j\qquad(k=1,\dots,r).
   $$
:::

:::{prf:proof}
(1) The equation has a solution if and only if $b$ is in the column space of $A$, that is, if and only if the column spaces of $A$ and of
$(A\mid b)$ are equal. The first is contained in the second, so this holds if and only if their dimensions are equal.

(2) If $Ax_0=b$, then $Ax=b$ is equivalent to $A(x-x_0)=0$. The dimension of $N$ is given by {prf:ref}`thm-rank-nullity`.

(3) This is contained in {prf:ref}`prop-rank-and-surjectivity`(2).

(4) We have $r\leq m$. If $m<n$, then $\dim N=n-r>0$. If $m=n$ and $N=0$, then $r=n=m$, and (2) and (3) give the statement.

(5) If $(C\mid d)=Q(A\mid b)$ with an invertible matrix $Q$, then $Ax=b$ is equivalent to $Cx=d$. If the last column contains a pivot, one
of the equations of the system $Cx=d$ is $0=1$. Otherwise the pivots of $(C\mid d)$ are those of $C$. So $C$ is in reduced row echelon
form, and there are $r$ pivots by {prf:ref}`prop-pivots-and-rank`. The first $r$ equations are
$x_{j_k}+\sum_{j\in F}c_{kj}x_j=d_k$, and the other equations are $0=0$.
:::

(sec-matrix-transvections)=
## Transvections

:::{prf:theorem} Reduction to diagonal form by transvections
:label: thm-reduction-by-transvections

For every matrix $A\in M_n(K)$ there are products $P$ and $Q$ of transvections and a diagonal matrix $D\in M_n(K)$ such that $A=PDQ$.
:::

:::{prf:proof}
The inverse of a transvection is a transvection. So it suffices to find products $P$ and $Q$ of transvections such that $PAQ$ is diagonal.
For $n\leq1$ and for $A=0$ there is nothing to prove. Let $n\geq2$, let $A\neq0$, and suppose that the statement holds for $n-1$.

First, transvections transform $A$ into a matrix with an entry $a_{11}\neq0$. Let $a_{ij}\neq0$. If $a_{1j}=0$, add the $i$-th row to the
first row; so we can suppose that $a_{1j}\neq0$. If $a_{11}=0$, add the $j$-th column to the first column. If now $a_{11}\neq0$, add
multiples of the first row to the other rows and multiples of the first column to the other columns such that all other entries of the
first column and of the first row become $0$. The result is a matrix

$$
\begin{pmatrix}a_{11}&0\\0&A'\end{pmatrix}\qquad\text{with }A'\in M_{n-1}(K).
$$

By induction there are products $P'$ and $Q'$ of transvections in $M_{n-1}(K)$ such that $P'A'Q'$ is diagonal. If $E'$ is a transvection
in $M_{n-1}(K)$, then the matrix with the blocks $1$ and $E'$ on the diagonal and zeros elsewhere is a transvection in $M_n(K)$. So $P'$
and $Q'$ extend to products of transvections in $M_n(K)$, which complete the reduction.
:::

Let $\operatorname{GL}_n(R)$ be the group of the invertible matrices in $M_n(R)$, and let $\operatorname{SL}_n(R)$ be the subgroup of the
matrices with determinant $1$.

:::{prf:theorem} The special linear group is generated by transvections
:label: thm-special-linear-group-transvections

Let $n\geq1$.

1. The group $\operatorname{SL}_n(K)$ is generated by the transvections.
1. Every $A\in\operatorname{GL}_n(K)$ is a product $A=S\,D_n(\det A)$ with $S\in\operatorname{SL}_n(K)$.
:::

:::{prf:proof}
We show that every $A\in\operatorname{GL}_n(K)$ is a product $S\,D_n(\det A)$ where $S$ is a product of transvections. This gives (2), and
it gives (1) for $\det A=1$, since transvections have the determinant $1$. For $n=1$ the statement is clear. Let $n\geq2$, and let
$\Gamma$ be the group generated by the transvections.

For $i\neq j$ and $c\in K$ with $c\neq0$ let $W_{ij}(c)=E_{ij}(c)E_{ji}(-c^{-1})E_{ij}(c)$ and $H_{ij}(c)=W_{ij}(c)W_{ij}(-1)$. A
computation with matrices in $M_2(K)$ gives

$$
W_{12}(c)=\begin{pmatrix}0&c\\-c^{-1}&0\end{pmatrix},\qquad H_{12}(c)=\begin{pmatrix}0&c\\-c^{-1}&0\end{pmatrix}\begin{pmatrix}0&-1\\1&0\end{pmatrix}=\begin{pmatrix}c&0\\0&c^{-1}\end{pmatrix}.
$$

The matrices with the indices $i$ and $j$ differ from $1_n$ only in the rows and columns $i$ and $j$, where they have the same entries. So
$H_{ij}(c)\in\Gamma$ is the diagonal matrix with $c$ in the $i$-th place, $c^{-1}$ in the $j$-th place, and $1$ in the other places.

By {prf:ref}`thm-reduction-by-transvections` $A=PDQ$ with $P,Q\in\Gamma$ and a diagonal matrix $D$ with the entries $d_1,\dots,d_n$,
which are not $0$. Let $d=d_1\cdots d_n=\det A$. Then

$$
D=H_{1n}(d_1)\cdots H_{n-1,n}(d_{n-1})D_n(d),
$$

and $D_n(d)QD_n(d)^{-1}\in\Gamma$, because $D_n(d)E_{ij}(c)D_n(d)^{-1}$ is a transvection $E_{ij}(c')$ for all $i\neq j$ and $c$. So
$A=S\,D_n(d)$ with $S\in\Gamma$.
:::

:::{prf:proposition} Matrices that commute with transvections
:label: prop-commuting-with-transvections

For $A\in M_n(R)$ the following are equivalent: $A=c1_n$ for some $c\in R$; $A$ commutes with every transvection in $M_n(R)$. In
particular the centre of the ring $M_n(R)$ consists of the matrices $c1_n$ with $c\in R$, and the centres of the groups
$\operatorname{GL}_n(R)$ and $\operatorname{SL}_n(R)$ consist of the matrices $c1_n$ that they contain.
:::

:::{prf:proof}
The matrices $c1_n$ commute with all matrices, and for $n=1$ every matrix has this form. Let $n\geq2$, let $A=(a_{ij})$ commute with every
transvection, and let $i\neq j$. Then $A$ commutes with $E_{ij}(1)-1_n=e_{ij}$. The $i$-th row of $e_{ij}A$ is the $j$-th row of $A$. The
$j$-th column of $Ae_{ij}$ is the $i$-th column of $A$, and its other columns are $0$. If we compare the entries of the $i$-th row, we get
$a_{jj}=a_{ii}$ and $a_{jk}=0$ for every $k\neq j$. So $A=a_{11}1_n$. Transvections are elements of $\operatorname{SL}_n(R)$, which gives
the statements on the centres.
:::

% history

Grcar has written the history of the method in Europe up to the invention of electronic computers {cite:p}`Grcar2011`. Grcar finds
elimination in the eighth chapter of the *Nine Chapters of the Mathematical Art*, a Chinese book by unknown authors, and
independently of it in a few books of the sixteenth and seventeenth centuries. Notes of Newton described a process for the solution of
simultaneous equations, which became a lesson of the textbooks of algebra. Gauss, who called the method the common one, devised a special
notation for the elimination in his computations with least squares. Professional computers adopted this notation, and so the name of
Gauss became connected with the method (Abstract and Sections 1 and 2 of {cite}`Grcar2011`). Grcar also reports that the use of the method for
the inversion of matrices, known as the Gauss–Jordan algorithm, is attributed to Wilhelm Jordan, the author of a reference work on
geodesy.

Knapp develops the theory of vector spaces from row reduction (Chapters I and II of {cite}`Knapp2016a`). Artin derives the theorems on the
solutions of linear equations from the duality of vector spaces, and remarks that an actual solution is still best found by successive
elimination (pp. 23–26 of {cite}`Artin1957`). In Weibel's book on algebraic $K$-theory only the transvections are called elementary matrices,
over any ring $R$. The set of the cosets in $\operatorname{GL}_n(R)$ of the subgroup that they generate measures the obstruction to the
reduction of a matrix to the unit matrix by row operations of the first kind, and over a field this obstruction is the determinant
(Chapter III, Definition 1.2 and 1.2.2 of {cite}`Weibel2013`).

% formalisation-note

The formalisation links to Mathlib on this page point, with one exception, to the directory `Mathlib/LinearAlgebra/Matrix`.
Transvections and the reduction to diagonal form are in `Transvection.lean` (by Sébastien Gouëzel); the other row operations and
row equivalence in `ElementaryRowOperations.lean` (by Junye Ji, Joseph Qian, Veer Shukla, Dhruv Bhatia, and Zheng Wu) and
`Swap.lean` (by Judith Ludwig and Christian Merten); the special linear group and its centre in
`SpecialLinearGroup.lean` (by Anne Baanen, Wen Yang, and Nicola Falciola), and the centre of the general linear group in
`GeneralLinearGroup/Basic.lean` (by Chris Birkbeck); echelon forms, pivots, and the rank in `Echelon/Basic.lean`,
`Echelon/Pivot.lean`, and `Echelon/Decomposition.lean` (by Rao Xiaojia). Mathlib records the columns of the pivots by
a function with values in the set of columns with an additional greatest element, which stands for a row that is $0$. The centre of the
ring of matrices is in `Mathlib/Data/Matrix/Basis.lean` (by Jalex Stark, Kim Morrison, Eric Wieser, Oliver Nash, and Wen Yang).
The existence and the uniqueness of the reduced row echelon form are not linked. That the transvections generate the special linear
group, and a decomposition as in {prf:ref}`thm-special-linear-group-transvections`(2), are also in Tau Ceti, in the files
`SpecialLinearGroup/Transvection.lean` (by Chris Birkbeck) and `GeneralLinearGroup/DieudonneDeterminant.lean` (by the
Tau Ceti contributors) of the folder `TauCeti/LinearAlgebra/Matrix`.
