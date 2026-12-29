(sec-eigenvalue-inequalities)=
# Eigenvalue inequalities

Eigenvalue inequalities compare the eigenvalues of a matrix with those of its submatrices, of sums, and of nearby matrices. For Hermitian
matrices they follow from a description of the eigenvalues as maxima and minima of the function $x^*Ax$ on spheres. For example, the
symmetric matrix with the rows $(2,-1,0)$, $(-1,2,-1)$, and $(0,-1,2)$ has the eigenvalues $2+\sqrt2$, $2$, and $2-\sqrt2$, and its
submatrix with the rows $(2,-1)$ and $(-1,2)$ has the eigenvalues $3$ and $1$, which lie between them. If all entries of a Hermitian matrix
are changed a little, then the eigenvalues change by at most the norm of the change. For other matrices this is false, and the bounds
depend on the eigenvectors.

This page contains the following statements.

- {prf:ref}`thm-schur-triangular-form`: every complex matrix is unitarily similar to a triangular matrix, and to a diagonal one if
  and only if it is normal.
- {prf:ref}`thm-min-max-eigenvalues`: the eigenvalues of a Hermitian matrix as maxima of minima and as minima of maxima.
- {prf:ref}`thm-weyl-eigenvalue-inequalities`: Weyl's inequalities for the eigenvalues of a sum.
- {prf:ref}`thm-cauchy-interlacing`: the eigenvalues of a principal submatrix.
- {prf:ref}`cor-low-rank-eigenvalue-interlacing`: the eigenvalues after the addition of a matrix of small rank.
- {prf:ref}`thm-hoffman-wielandt`: the Hoffman–Wielandt inequality for normal matrices.
- {prf:ref}`thm-bauer-fike`: the Bauer–Fike theorem for diagonalisable matrices.
- {prf:ref}`thm-residual-bounds-for-eigenvalues`: the distance from an approximate eigenvalue to the eigenvalues.
- {prf:ref}`thm-simple-eigenvalues-are-holomorphic`: simple eigenvalues as functions of the matrix, and their derivatives.
- {prf:ref}`thm-sums-of-largest-eigenvalues`: sums of the largest eigenvalues, and Schur's theorem on the diagonal.
- {prf:ref}`thm-eigenvalues-of-congruent-matrices`: the eigenvalues of $S^*AS$.
- {prf:ref}`ex-eigenvalue-inequalities`: eigenvalues that move far under small changes.

**Conventions.** Let $n\geq1$. All matrices have complex entries. The space $\mathbb{C}^n$ of columns has the inner product
$\langle x,y\rangle=y^*x$ and the norm $\|x\|=(x^*x)^{1/2}$, where $y^*$ is the conjugate transpose. For a matrix $A$ let $\|A\|$ be the
operator norm for these norms, and let $\|A\|_F=\big(\sum_{i,j}|a_{ij}|^2\big)^{1/2}=\operatorname{tr}(A^*A)^{1/2}$ be the *Frobenius
norm*. A square matrix $U$ is *unitary* if $U^*U=1_n$, that is, if its columns form an orthonormal basis. Then
$\|UA\|=\|A\|$ and $\|UA\|_F=\|A\|_F$, and similarly for multiplication from the right. A square matrix $A$ is *normal* if
$A^*A=AA^*$. The eigenvalues of a Hermitian matrix $A\in M_n(\mathbb{C})$ are real, and

$$
\lambda_1(A)\geq\lambda_2(A)\geq\dots\geq\lambda_n(A)
$$

are these eigenvalues, each as often as its multiplicity says. There is an orthonormal basis $u_1,\dots,u_n$ with $Au_i=\lambda_i(A)u_i$
({prf:ref}`thm-finite-dimensional-spectral-theorem`). For $x=\sum_i\xi_iu_i$ we have $x^*x=\sum_i|\xi_i|^2$ and
$x^*Ax=\sum_i\lambda_i(A)|\xi_i|^2$. For Hermitian matrices, $A\leq B$ means that $B-A$ is positive semidefinite
({prf:ref}`def-positive-definite-matrix`). A real symmetric matrix is a Hermitian matrix, so all results contain the real case.

(sec-schur-triangular-form)=
## Triangular form

:::{prf:theorem} Triangular form under unitary similarity
:label: thm-schur-triangular-form

Let $A\in M_n(\mathbb{C})$, and let $\lambda_1,\dots,\lambda_n$ be the zeros of the characteristic polynomial $\chi_A$, each as often as its
multiplicity says, in any order.

1. There are a unitary matrix $U$ and an upper triangular matrix $T$ with the diagonal entries $\lambda_1,\dots,\lambda_n$ such that
   $A=UTU^*$.
1. We have $\sum_i|\lambda_i|^2\leq\|A\|_F^2$. The following are equivalent: $A$ is normal; $\sum_i|\lambda_i|^2=\|A\|_F^2$; in every
   representation as in (1) the matrix $T$ is diagonal; $\mathbb{C}^n$ has an orthonormal basis of eigenvectors of $A$.
:::

:::{prf:proof}
(1) We use induction on $n$. For $n=1$ there is nothing to prove. Let $n\geq2$, and let $u_1$ be a unit vector with $Au_1=\lambda_1u_1$. By
{prf:ref}`thm-gram-schmidt` there is an orthonormal basis that begins with $u_1$. Let $V$ be the unitary matrix with these columns. Then

$$
V^*AV=\begin{pmatrix}\lambda_1&b\\0&A'\end{pmatrix}
$$

with $A'\in M_{n-1}(\mathbb{C})$, and $\chi_A=(t-\lambda_1)\chi_{A'}$ ({prf:ref}`prop-characteristic-polynomial`(3)). So
$\lambda_2,\dots,\lambda_n$ are the zeros of $\chi_{A'}$ with their multiplicities. By induction $A'=U'T'U'^*$ with a triangular matrix
$T'$ that has these diagonal entries. Now let $U$ be the product of $V$ and the block diagonal matrix with the blocks $1$ and $U'$.

(2) Let $A=UTU^*$ as in (1). Then $\|A\|_F^2=\|T\|_F^2=\sum_{i\leq j}|t_{ij}|^2\geq\sum_i|\lambda_i|^2$, with equality if and only if $T$ is
diagonal. This holds for every such representation, so the second and the third condition are equivalent. If $T$ is diagonal, then the
columns of $U$ are an orthonormal basis of eigenvectors. If there is such a basis, then $A=UDU^*$ with a unitary matrix $U$ and a diagonal
matrix $D$, and $A^*A=UD^*DU^*=UDD^*U^*=AA^*$. It remains to show that $T$ is diagonal if $A$ is normal. In this case $T^*T=TT^*$. The first
diagonal entries of these matrices are $|t_{11}|^2$ and $\sum_j|t_{1j}|^2$. So $t_{1j}=0$ for $j>1$. Then the second diagonal entries are
$|t_{22}|^2$ and $\sum_{j\geq2}|t_{2j}|^2$, so $t_{2j}=0$ for $j>2$, and so on.
:::

(sec-eigenvalues-of-hermitian-matrices)=
## Hermitian matrices

:::{prf:theorem} Min-max theorem for eigenvalues
:label: thm-min-max-eigenvalues

Let $A\in M_n(\mathbb{C})$ be Hermitian, and let $1\leq k\leq n$. Then

$$
\lambda_k(A)=\max_{\dim M=k}\ \min_{x\in M,\ \|x\|=1}x^*Ax=\min_{\dim M=n-k+1}\ \max_{x\in M,\ \|x\|=1}x^*Ax,
$$

where $M$ runs through the linear subspaces of $\mathbb{C}^n$ of the given dimension. In particular $\lambda_1(A)$ and $\lambda_n(A)$ are
the greatest and the least value of $x^*Ax$ for $\|x\|=1$.
:::

:::{prf:proof}
Let $\lambda_i=\lambda_i(A)$, let $u_1,\dots,u_n$ be an orthonormal basis with $Au_i=\lambda_iu_i$, and let $P_k$ and $Q_k$ be the spans of
$u_1,\dots,u_k$ and of $u_k,\dots,u_n$. By the formula $x^*Ax=\sum_i\lambda_i|\xi_i|^2$, the least value of $x^*Ax$ for unit vectors
$x\in P_k$ is $\lambda_k$, and so is the greatest value for unit vectors $x\in Q_k$. If $\dim M=k$, then $\dim M+\dim Q_k=n+1$. So there is
a unit vector $x\in M\cap Q_k$, and $x^*Ax\leq\lambda_k$. This proves the first formula, with the maximum attained at $M=P_k$. If
$\dim M=n-k+1$, then $\dim M+\dim P_k=n+1$, so there is a unit vector $x\in M\cap P_k$, and $x^*Ax\geq\lambda_k$. This proves the second
one.
:::

The statement on $\lambda_1(A)$ follows from {prf:ref}`thm-rayleigh-quotient`. For singular values there are similar formulas
({prf:ref}`thm-singular-values-min-max`).

:::{prf:theorem} Weyl's inequalities
:label: thm-weyl-eigenvalue-inequalities

Let $A,B\in M_n(\mathbb{C})$ be Hermitian, and let $1\leq i,j,k\leq n$.

1. If $i+j\leq n+1$, then $\lambda_{i+j-1}(A+B)\leq\lambda_i(A)+\lambda_j(B)$.
1. If $i+j\geq n+1$, then $\lambda_{i+j-n}(A+B)\geq\lambda_i(A)+\lambda_j(B)$.
1. We have $\lambda_k(A)+\lambda_n(B)\leq\lambda_k(A+B)\leq\lambda_k(A)+\lambda_1(B)$ and $|\lambda_k(A)-\lambda_k(B)|\leq\|A-B\|$.
1. If $A\leq B$, then $\lambda_k(A)\leq\lambda_k(B)$.
:::

:::{prf:proof}
(1) Let $u_1,\dots,u_n$, $v_1,\dots,v_n$, and $w_1,\dots,w_n$ be orthonormal bases of eigenvectors of $A$, $B$, and $A+B$ for the
eigenvalues in decreasing order. The spans of $u_i,\dots,u_n$, of $v_j,\dots,v_n$, and of $w_1,\dots,w_{i+j-1}$ have dimensions with the sum
$(n-i+1)+(n-j+1)+(i+j-1)=2n+1$. So there is a unit vector $x$ in the intersection of these three spaces, and

$$
\lambda_{i+j-1}(A+B)\leq x^*(A+B)x=x^*Ax+x^*Bx\leq\lambda_i(A)+\lambda_j(B).
$$

(2) For a Hermitian matrix $C$ we have $\lambda_l(-C)=-\lambda_{n+1-l}(C)$. So (2) is (1) for $-A$ and $-B$ and the indices $n+1-i$ and
$n+1-j$.

(3) The first two inequalities are (2) and (1) for $i=k$ and $j=n$ or $j=1$. We apply them to $B$ and $A-B$, whose sum is $A$, and note that
$|x^*(A-B)x|\leq\|A-B\|$ for every unit vector $x$, so that $\lambda_1(A-B)\leq\|A-B\|$ and $\lambda_n(A-B)\geq-\|A-B\|$ by
{prf:ref}`thm-min-max-eigenvalues`.

(4) By (3) we have $\lambda_k(B)\geq\lambda_k(A)+\lambda_n(B-A)$, and $\lambda_n(B-A)\geq0$.
:::

:::{prf:theorem} Cauchy's interlacing theorem
:label: thm-cauchy-interlacing

Let $A\in M_n(\mathbb{C})$ be Hermitian, let $1\leq m\leq n$, and let $V\in M_{n,m}(\mathbb{C})$ with $V^*V=1_m$. Then

$$
\lambda_{k+n-m}(A)\leq\lambda_k(V^*AV)\leq\lambda_k(A)\qquad(1\leq k\leq m).
$$

This holds in particular if $V^*AV$ is replaced by a principal submatrix of $A$ with $m$ rows.
:::

:::{prf:proof}
The map $y\mapsto Vy$ is linear with $\|Vy\|=\|y\|$, and $y^*(V^*AV)y=(Vy)^*A(Vy)$. If $M$ runs through the subspaces of $\mathbb{C}^m$ of
a given dimension, then $VM$ runs through some of the subspaces of $\mathbb{C}^n$ of this dimension. So the first formula in
{prf:ref}`thm-min-max-eigenvalues` gives $\lambda_k(V^*AV)\leq\lambda_k(A)$. In the second formula for $\lambda_k(V^*AV)$ the subspaces
have the dimension $m-k+1=n-(k+n-m)+1$. So it gives $\lambda_k(V^*AV)\geq\lambda_{k+n-m}(A)$. The principal submatrix for the indices
$i_1<\dots<i_m$ is $V^*AV$ for the matrix $V$ with the columns $e_{i_1},\dots,e_{i_m}$, where $e_1,\dots,e_n$ are the columns of $1_n$.
:::

:::{prf:corollary} Perturbations of small rank
:label: cor-low-rank-eigenvalue-interlacing

Let $A,H\in M_n(\mathbb{C})$ be Hermitian, and let $H$ be positive semidefinite of rank at most $r$. Then $\lambda_k(A)\leq\lambda_k(A+H)$
for $1\leq k\leq n$, and $\lambda_k(A+H)\leq\lambda_{k-r}(A)$ for $r<k\leq n$. In particular, for every $v\in\mathbb{C}^n$,

$$
\lambda_1(A+vv^*)\geq\lambda_1(A)\geq\lambda_2(A+vv^*)\geq\lambda_2(A)\geq\dots\geq\lambda_n(A+vv^*)\geq\lambda_n(A).
$$
:::

:::{prf:proof}
The first inequality is {prf:ref}`thm-weyl-eigenvalue-inequalities`(4). At most $r$ of the eigenvalues of $H$ are not $0$
({prf:ref}`prop-rules-for-hermitian-matrices`(6)), and none is negative. So $\lambda_{r+1}(H)=0$ if $r<n$, and
{prf:ref}`thm-weyl-eigenvalue-inequalities`(1) with $i=k-r$ and $j=r+1$ gives $\lambda_k(A+H)\leq\lambda_{k-r}(A)$. The matrix $vv^*$ is
positive semidefinite, and its rank is at most $1$.
:::

(sec-changes-of-eigenvalues)=
## Changes of the eigenvalues

:::{prf:theorem} Hoffman–Wielandt inequality
:label: thm-hoffman-wielandt

1. Let $A,B\in M_n(\mathbb{C})$ be normal, with the eigenvalues $\alpha_1,\dots,\alpha_n$ and $\beta_1,\dots,\beta_n$, repeated
   according to their multiplicities. Then there are permutations $\sigma$ and $\tau$ of $\{1,\dots,n\}$ with

   $$
   \sum_i|\alpha_i-\beta_{\sigma(i)}|^2\leq\|A-B\|_F^2\leq\sum_i|\alpha_i-\beta_{\tau(i)}|^2.
   $$

1. If $A$ and $B$ are Hermitian, then

   $$
   \sum_i|\lambda_i(A)-\lambda_i(B)|^2\leq\|A-B\|_F^2\leq\sum_i|\lambda_i(A)-\lambda_{n+1-i}(B)|^2.
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`thm-schur-triangular-form` there are unitary matrices $U,V$ and diagonal matrices $D,D'$ with the diagonal entries
$\alpha_i$ and $\beta_i$ such that $A=UDU^*$ and $B=VD'V^*$. The matrix $W=U^*V$ is unitary, and

$$
\|A-B\|_F^2=\|U^*(A-B)V\|_F^2=\|DW-WD'\|_F^2=\sum_{i,j}|w_{ij}|^2|\alpha_i-\beta_j|^2.
$$

The rows and the columns of $W$ are unit vectors. So the matrix with the entries $|w_{ij}|^2$ is doubly stochastic, and by
{prf:ref}`thm-birkhoff-von-neumann`(1) it is a convex combination of permutation matrices. Hence $\|A-B\|_F^2$ is a convex combination of
the numbers $\sum_i|\alpha_i-\beta_{\sigma(i)}|^2$ for the permutations $\sigma$. So it lies between the least and the greatest of them.

(2) Let $a_1\geq\dots\geq a_n$ and $b_1\geq\dots\geq b_n$ be real numbers. If $i<j$ and $\sigma(i)>\sigma(j)$ for a permutation $\sigma$,
then

$$
\begin{aligned}
&(a_i-b_{\sigma(i)})^2+(a_j-b_{\sigma(j)})^2-(a_i-b_{\sigma(j)})^2-(a_j-b_{\sigma(i)})^2\\
&\qquad=2(a_i-a_j)(b_{\sigma(j)}-b_{\sigma(i)})\geq0.
\end{aligned}
$$

So the sum $\sum_i(a_i-b_{\sigma(i)})^2$ does not increase if the values of $\sigma$ at $i$ and $j$ are exchanged, and this reduces the
number of pairs $i<j$ with $\sigma(i)>\sigma(j)$. After finitely many steps we reach the identity, so the sum is least for the identity. In
the same way it is greatest for $\sigma(i)=n+1-i$. Now (2) follows from (1).
:::

:::{prf:theorem} Bauer–Fike theorem
:label: thm-bauer-fike

Let $A=XDX^{-1}$, where $X\in M_n(\mathbb{C})$ is invertible and $D$ is diagonal with the diagonal entries $\lambda_1,\dots,\lambda_n$. Let
$1\leq p\leq\infty$, and let $\|\cdot\|_p$ be the $p$-norm on $\mathbb{C}^n$ and its operator norm. Then for every $E\in M_n(\mathbb{C})$
and every eigenvalue $\mu$ of $A+E$

$$
\min_i|\mu-\lambda_i|\leq\|X\|_p\,\|X^{-1}\|_p\,\|E\|_p.
$$

If $A$ is normal, then $\min_i|\mu-\lambda_i|\leq\|E\|$ with the operator norm for the Euclidean norm.
:::

:::{prf:proof}
We may assume that $\mu$ is none of the $\lambda_i$. Let $(A+E)x=\mu x$ with $x\neq0$, and let $y=X^{-1}x$. Then $(\mu-D)y=X^{-1}EXy$, so
$y=(\mu-D)^{-1}X^{-1}EXy$. The operator norm of a diagonal matrix for the $p$-norm is the greatest absolute value of a diagonal entry. Hence

$$
\|y\|_p\leq\max_i\frac1{|\mu-\lambda_i|}\,\|X^{-1}\|_p\,\|E\|_p\,\|X\|_p\,\|y\|_p,
$$

and we divide by $\|y\|_p\neq0$. If $A$ is normal, then $X$ can be chosen unitary by {prf:ref}`thm-schur-triangular-form`, and then
$\|X\|=\|X^{-1}\|=1$.
:::

:::{prf:theorem} Residual bounds for eigenvalues and eigenvectors
:label: thm-residual-bounds-for-eigenvalues

Let $A\in M_n(\mathbb{C})$ be normal, let $x\in\mathbb{C}^n$ with $\|x\|=1$, let $\mu\in\mathbb{C}$, and let $\varrho=\|Ax-\mu x\|$.

1. There is an eigenvalue $\lambda$ of $A$ with $|\lambda-\mu|\leq\varrho$.
1. Let $\lambda$ be an eigenvalue of $A$, let $P$ be the orthogonal projection of $\mathbb{C}^n$ onto $\ker(A-\lambda)$, and let $d>0$
   be such that $|\lambda'-\mu|\geq d$ for all other eigenvalues $\lambda'$ of $A$. Then $\|x-Px\|\leq\varrho/d$.
1. In the situation of (2) let $\mu=x^*Ax$, and let $\lambda$ be an eigenvalue of $A$ with the least distance from $\mu$. Then
   $|\lambda-\mu|\leq\varrho^2/d$.
:::

:::{prf:proof}
Let $u_1,\dots,u_n$ be an orthonormal basis with $Au_i=\lambda_iu_i$ ({prf:ref}`thm-schur-triangular-form`(2)). Let $x=\sum_i\xi_iu_i$,
$w_i=|\xi_i|^2$, and $t_i=|\lambda_i-\mu|$. Then $\sum_iw_i=1$ and $\varrho^2=\sum_it_i^2w_i$.

(1) The last formula gives $\varrho^2\geq\min_it_i^2$.

(2) Let $I$ be the set of the indices $i$ with $\lambda_i\neq\lambda$. Eigenvectors for different eigenvalues are orthogonal, since
$\ker(A-\lambda')$ is spanned by the $u_i$ with $\lambda_i=\lambda'$. So $x-Px=\sum_{i\in I}\xi_iu_i$, and
$d^2\|x-Px\|^2=\sum_{i\in I}d^2w_i\leq\sum_{i\in I}t_i^2w_i\leq\varrho^2$.

(3) Let $\delta=|\lambda-\mu|$. If $\delta\geq d$, then all $t_i\geq\delta$, and so $\varrho^2\geq\delta^2\geq\delta d$. Let $\delta<d$. We
have $\sum_i(\lambda_i-\mu)w_i=x^*Ax-\mu=0$. The terms with $i\notin I$ are $(\lambda-\mu)w_i$, so
$\sum_{i\notin I}\delta w_i\leq\sum_{i\in I}t_iw_i$. Hence

$$
\begin{aligned}
\varrho^2-\delta d&=\sum_{i\in I}(t_i^2-\delta d)w_i-(d-\delta)\sum_{i\notin I}\delta w_i\\
&\geq\sum_{i\in I}\big(t_i^2-\delta d-(d-\delta)t_i\big)w_i=\sum_{i\in I}(t_i-d)(t_i+\delta)w_i\geq0,
\end{aligned}
$$

because $t_i\geq d$ for $i\in I$.
:::

For a Hermitian matrix the number $x^*Ax$ is therefore a much better approximation of an eigenvalue than $x$ is of an eigenvector: the error
of the vector is of the order $\varrho$, and the error of the number is of the order $\varrho^2$.

:::{prf:theorem} Simple eigenvalues are holomorphic functions of the matrix
:label: thm-simple-eigenvalues-are-holomorphic

Let $A_0\in M_n(\mathbb{C})$, and let $\lambda_0$ be a simple zero of $\chi_{A_0}$.

1. There are an open neighbourhood $\mathcal U$ of $A_0$ in $M_n(\mathbb{C})$, an open neighbourhood $D$ of $\lambda_0$ in $\mathbb{C}$,
   and a holomorphic function $\lambda\colon\mathcal U\to D$ of the $n^2$ entries such that for every $A\in\mathcal U$ the number
   $\lambda(A)$ is the only eigenvalue of $A$ in $D$, and it is a simple zero of $\chi_A$.
1. Let $x,y\in\mathbb{C}^n$ be different from $0$ with $A_0x=\lambda_0x$ and $y^*A_0=\lambda_0y^*$. Then $y^*x\neq0$, and for every
   $E\in M_n(\mathbb{C})$

   $$
   \frac d{dt}\lambda(A_0+tE)\Big|_{t=0}=\frac{y^*Ex}{y^*x}.
   $$

   In particular the absolute value of this derivative is at most $\dfrac{\|x\|\,\|y\|}{|y^*x|}\,\|E\|$.
:::

:::{prf:proof}
(1) The function $f(A,z)=\chi_A(z)=\det(z1_n-A)$ is a polynomial in the entries of $A$ and in $z$. Its derivative with respect to $z$ at
$(A_0,\lambda_0)$ is $\chi_{A_0}'(\lambda_0)\neq0$. As a real linear map of $\mathbb{C}$ it is the multiplication by this number, which is
invertible. By {prf:ref}`thm-implicit-function` there are open neighbourhoods $\mathcal U$ of $A_0$ and $D$ of $\lambda_0$ and a
continuously differentiable function $\lambda\colon\mathcal U\to D$ such that $\lambda(A)$ is the only zero of $\chi_A$ in $D$ for
$A\in\mathcal U$. The formula for its derivative in that theorem shows that the derivative is complex linear. So $\lambda$ is holomorphic.
As $\chi_A'(\lambda(A))$ depends continuously on $A$, it is not $0$ if $\mathcal U$ is small enough.

(2) By the Laplace expansion of $\det M$ along the $i$th row ({prf:ref}`thm-laplace-expansion`), the partial derivative of $\det M$ with
respect to the entry in the place $(i,j)$ is the cofactor of this place, which is the entry of $\operatorname{adj}(M)$ in the place
$(j,i)$. So the derivative of $\det$ at $M$ in the direction $N$ is $\operatorname{tr}(\operatorname{adj}(M)N)$. Let $M=\lambda_01_n-A_0$
and $C=\operatorname{adj}(M)$. The partial derivatives of $f$ at $(A_0,\lambda_0)$, with respect to $z$ and in the direction $E$, are

$$
\chi_{A_0}'(\lambda_0)=\operatorname{tr}C\qquad\text{and}\qquad-\operatorname{tr}(CE).
$$

Since $\lambda_0$ is a simple zero, $\operatorname{tr}C\neq0$. By {prf:ref}`thm-adjugate-inverse` we have $MC=CM=0$. If $M$ had a rank
less than $n-1$, then all minors with $n-1$ rows would be $0$ and hence $C=0$. So the kernels of $M$ and of $M^*$ have the dimension $1$
and are spanned by $x$ and $y$. By $MC=0$ the columns of $C$ are multiples of $x$, and by $CM=0$ the rows of $C$ are multiples of $y^*$. So
$C=c\,xy^*$ with some $c\in\mathbb{C}$. Now $0\neq\operatorname{tr}C=c\,y^*x$, and the derivative of $\lambda$ in the direction $E$ is
$\operatorname{tr}(CE)/\operatorname{tr}C=y^*Ex/y^*x$. The last claim follows from {prf:ref}`prop-cauchy-schwarz`.
:::

If $A_0$ is normal, then $y=x$ can be taken, and the derivative is $x^*Ex$ for a unit vector $x$. In this case its absolute value is at most
$\|E\|$, in accordance with {prf:ref}`thm-bauer-fike`. In general the number $\|x\|\,\|y\|/|y^*x|$ measures how sensitive the eigenvalue
is to changes of the matrix.

(sec-sums-of-eigenvalues)=
## Sums and products

:::{prf:theorem} Sums of the largest eigenvalues
:label: thm-sums-of-largest-eigenvalues

Let $A,B\in M_n(\mathbb{C})$ be Hermitian, and let $1\leq k\leq n$.

1. The sum $\lambda_1(A)+\dots+\lambda_k(A)$ is the maximum of $\sum_{i=1}^kx_i^*Ax_i$ for all orthonormal families $x_1,\dots,x_k$ in
   $\mathbb{C}^n$. In other words, it is the maximum of $\operatorname{tr}(X^*AX)$ for all $X\in M_{n,k}(\mathbb{C})$ with $X^*X=1_k$.
1. For pairwise different indices $i_1,\dots,i_k$ we have $a_{i_1i_1}+\dots+a_{i_ki_k}\leq\lambda_1(A)+\dots+\lambda_k(A)$, with
   equality for $k=n$.
1. We have

   $$
   \sum_{i=1}^k\lambda_i(A+B)\leq\sum_{i=1}^k\lambda_i(A)+\sum_{i=1}^k\lambda_i(B),
   $$

   with equality for $k=n$.
1. For every convex function $f\colon[\lambda_n(A),\lambda_1(A)]\to\mathbb{R}$ we have $\sum_if(a_{ii})\leq\sum_if(\lambda_i(A))$.
:::

:::{prf:proof}
(1) Let $X$ be the matrix with the columns $x_1,\dots,x_k$. Then $X^*X=1_k$, and the trace of $X^*AX$ is $\sum_ix_i^*Ax_i$. It is also the
sum of the eigenvalues of $X^*AX$ ({prf:ref}`cor-spectral-invariants`(1)), and by {prf:ref}`thm-cauchy-interlacing` this sum is at
most $\lambda_1(A)+\dots+\lambda_k(A)$. There is equality if $x_1,\dots,x_k$ are orthonormal eigenvectors for
$\lambda_1(A),\dots,\lambda_k(A)$.

(2) We apply (1) to the unit vectors $e_{i_1},\dots,e_{i_k}$. For $k=n$ both sides are $\operatorname{tr}A$.

(3) We choose an orthonormal family $x_1,\dots,x_k$ for which the maximum in (1) for $A+B$ is attained, and apply (1) to $A$ and $B$. For
$k=n$ both sides are $\operatorname{tr}A+\operatorname{tr}B$.

(4) Let $u_1,\dots,u_n$ be an orthonormal basis with $Au_j=\lambda_j(A)u_j$, and let $u_{ij}$ be the $i$th entry of $u_j$. Then
$a_{ii}=\sum_j|u_{ij}|^2\lambda_j(A)$. The matrix with the columns $u_j$ is unitary, so $\sum_j|u_{ij}|^2=1$ for all $i$ and
$\sum_i|u_{ij}|^2=1$ for all $j$. Since $f$ is convex, $f(a_{ii})\leq\sum_j|u_{ij}|^2f(\lambda_j(A))$, and the sum over $i$ gives the
assertion.
:::

By (2), the sequence of the eigenvalues *majorises* the sequence of the diagonal entries: the sum of the $k$ greatest diagonal entries
is at most the sum of the $k$ greatest eigenvalues, and the total sums are equal. For positive operators on Hilbert spaces, (1) is
contained in {prf:ref}`thm-ky-fan-maximum-principle`.

:::{prf:theorem} Eigenvalues of $S^*AS$
:label: thm-eigenvalues-of-congruent-matrices

Let $A,S\in M_n(\mathbb{C})$, let $A$ be Hermitian, and let $1\leq k\leq n$. Then there is a real number $\theta_k$ with

$$
\lambda_k(S^*AS)=\theta_k\lambda_k(A)\qquad\text{and}\qquad\lambda_n(S^*S)\leq\theta_k\leq\lambda_1(S^*S).
$$

If $S$ is invertible, then $\lambda_k(S^*AS)$ is positive, negative, or $0$ if and only if $\lambda_k(A)$ is.
:::

:::{prf:proof}
Let $S$ be invertible, let $\lambda=\lambda_k(A)$, and let $C=A-\lambda$. Then $\lambda_k(C)=0$. We claim that $\lambda_k(S^*CS)=0$. By
{prf:ref}`thm-min-max-eigenvalues` there is a subspace $M$ of dimension $k$ with $x^*Cx\geq0$ for all $x\in M$. The space $S^{-1}M$ has
the dimension $k$ too, and $y^*S^*CSy=(Sy)^*C(Sy)\geq0$ for $y\in S^{-1}M$. So $\lambda_k(S^*CS)\geq0$. In the same way a subspace of
dimension $n-k+1$ on which $x^*Cx\leq0$ shows that $\lambda_k(S^*CS)\leq0$.

Now $S^*AS=S^*CS+\lambda S^*S$, and {prf:ref}`thm-weyl-eigenvalue-inequalities`(3) gives

$$
\lambda_n(\lambda S^*S)\leq\lambda_k(S^*AS)\leq\lambda_1(\lambda S^*S).
$$

For $\lambda\geq0$ the two bounds are $\lambda\lambda_n(S^*S)$ and $\lambda\lambda_1(S^*S)$, and for $\lambda<0$ they are the same numbers
in the other order. In both cases there is a number $\theta_k$ as claimed. Since $S$ is invertible, $S^*S$ is positive definite. So
$\theta_k>0$, and the last claim follows.

Let $S$ be singular. The matrix $S_\varepsilon=S+\varepsilon1_n$ is invertible for all sufficiently small $\varepsilon>0$, because
$-\varepsilon$ is then not an eigenvalue of $S$. The numbers $\theta_k(\varepsilon)$ for $S_\varepsilon$ are bounded, so they converge for
some sequence $\varepsilon\to0$. By {prf:ref}`thm-weyl-eigenvalue-inequalities`(3) the eigenvalues of $S_\varepsilon^*AS_\varepsilon$
and of $S_\varepsilon^*S_\varepsilon$ converge to those of $S^*AS$ and $S^*S$. So the limit of the $\theta_k(\varepsilon)$ has the required
properties.
:::

The last claim says that $A$ and $S^*AS$ have the same numbers of positive and of negative eigenvalues, which is Sylvester's law of inertia
for Hermitian matrices (compare {prf:ref}`thm-sylvester-law-of-inertia`).

:::{prf:example} Eigenvalues that move far under small changes
:label: ex-eigenvalue-inequalities

1. Let $J\in M_n(\mathbb{C})$ have the entries $1$ directly above the diagonal and zeros elsewhere, and let $J_\varepsilon$ arise from
   $J$ when the entry in the left lower corner is replaced by $\varepsilon>0$, where $n\geq2$. Then $J_\varepsilon^n=\varepsilon1_n$, and
   $\chi_{J_\varepsilon}=t^n-\varepsilon$. So the eigenvalues of $J_\varepsilon$ are the $n$ numbers with $z^n=\varepsilon$, which have the
   absolute value $\varepsilon^{1/n}$, while $\|J_\varepsilon-J\|=\varepsilon$ and $0$ is the only eigenvalue of $J$. For $n=10$ and
   $\varepsilon=10^{-10}$ the eigenvalues have the absolute value $\frac1{10}$. So there is no bound as in {prf:ref}`thm-bauer-fike` for
   $J$, with any constant.
1. For $\delta>0$ the matrix $A$ with the rows $(1,1)$ and $(0,1+\delta)$ has the simple eigenvalue $1$ with the vectors
   $x=(1,0)^{\mathsf T}$ and $y=(\delta,-1)^{\mathsf T}$ of {prf:ref}`thm-simple-eigenvalues-are-holomorphic`(2), and $y^*x=\delta$. If
   $E$ has the entry $1$ in the left lower corner and zeros elsewhere, then the derivative of the eigenvalue in the direction $E$ is
   $-1/\delta$. So simple eigenvalues can be sensitive to changes of the matrix if other eigenvalues are close.
1. The matrix $A$ with the rows $(2,-1,0)$, $(-1,2,-1)$, and $(0,-1,2)$ has the eigenvalues $2+\sqrt2>2>2-\sqrt2$. The principal
   submatrix for the indices $1$ and $2$ has the eigenvalues $3$ and $1$, and the one for $1$ and $3$ has the eigenvalue $2$ twice. This is
   in accordance with {prf:ref}`thm-cauchy-interlacing`, and equality may hold there. The sums of the greatest diagonal entries are $2$,
   $4$, $6$, and the sums of the greatest eigenvalues are $2+\sqrt2$, $4+\sqrt2$, $6$.
1. For the diagonal matrices $A$ and $B$ with the diagonal entries $1,0$ and $0,1$ we have $\|A-B\|_F^2=2$. The eigenvalues are the
   same, so the first bound in {prf:ref}`thm-hoffman-wielandt`(2) is $0$, and the second one is $2$.
:::

% history

Axler reports that Schur published a proof of the existence of the triangular form in 1909 (p. 204
of {cite}`Axler2024`). The theorem is the basis of the treatment of eigenvalues in the textbook of
Atkinson (Theorem 7.3, p. 474 of {cite}`Atkinson1989`).

In the book of Gantmacher the min-max theorem, the interlacing theorem, and the results on
perturbations of small rank are stated for two quadratic forms, one of which is positive definite,
and the subspaces are described by linear equations (Vol. 1, Chapter X, Section 7, pp. 317–326 of
{cite}`Gantmacher1959`). A remark extends them to Hermitian forms (Vol. 1, Chapter X, Section 9,
p. 331 of {cite}`Gantmacher1959`). Weyl proved the inequality in
{prf:ref}`thm-weyl-eigenvalue-inequalities`(1) in 1912 for the positive eigenvalues of integral
operators with symmetric kernels, by a comparison with kernels of finite rank (Satz I, pp. 444–446
of {cite}`Weyl1912`). Davidson and Szarek derive {prf:ref}`thm-weyl-eigenvalue-inequalities`(3)
with an argument that they date to this paper (p. 326 of {cite}`DavidsonSzarek2001`). They quote
the inequality of Hoffman and Wielandt for normal matrices (Theorem 1.8, p. 328 of
{cite}`DavidsonSzarek2001`), and their example of a nilpotent matrix whose eigenvalues move by
$\varepsilon^{1/n}$ is {prf:ref}`ex-eigenvalue-inequalities`(1) (p. 329 of
{cite}`DavidsonSzarek2001`). Atkinson discusses the same phenomenon and the numbers $n=10$ and
$\varepsilon=10^{-10}$ (pp. 601–602 of {cite}`Atkinson1989`).

According to Householder, the method that locates the eigenvalues of a perturbed matrix in discs
around those of the given one, whose radii depend on the matrices of eigenvectors, was initiated
by C. T. Fike and made more precise by Bauer and by Householder, and it contains a theorem of
Wielandt on normal matrices (p. 79 of {cite}`Householder1963`). The theorem of Bauer and Fike is
in the books of Atkinson (Theorem 9.2, p. 592 of {cite}`Atkinson1989`) and Hager (Section 6-13,
pp. 308–309 of {cite}`Hager1988`). Hager also derives the formula for the derivative of a simple
eigenvalue and discusses the condition of an eigenvalue (Section 6-13, pp. 310–312 of
{cite}`Hager1988`).

By the survey of Moslehian, Ky Fan proved the inequality in
{prf:ref}`thm-sums-of-largest-eigenvalues`(3) in 1949 and the maximum principle in (1) in 1950
(Section 3 of {cite}`Moslehian2012`).

% formalisation-note

The spectral theorem for symmetric maps and Hermitian matrices, with the eigenvalues in decreasing order, is in Mathlib. The file
`Rayleigh.lean` in `Mathlib/Analysis/InnerProductSpace` contains the fact that the greatest value of the Rayleigh
quotient is an eigenvalue. The other links point to files of Tau Ceti (by the Tau Ceti contributors). The directory
`TauCeti/Analysis/Matrix` contains the triangular form with the eigenvalues in any order, the interlacing theorem, the
perturbations of small rank, the derivative of a simple eigenvalue of a family of Hermitian matrices, the Hoffman–Wielandt inequality for
Hermitian matrices, and Sylvester's law of inertia for the signature. The directory `TauCeti/Analysis/InnerProductSpace` contains the
min-max theorem, Weyl's inequalities, the Hoffman–Wielandt inequality for normal maps, {prf:ref}`thm-sums-of-largest-eigenvalues`, and, in
`Spectral/KatoTemple.lean`, a bound for an eigenvalue by the square of the residual. The Bauer–Fike theorem and its form for residuals are
in `TauCeti/Analysis/Normed/Operator/BauerFike.lean`, and the fact that simple zeros of a polynomial depend smoothly on the coefficients is
in `TauCeti/Analysis/Polynomial/SimpleRoots`. No declaration was found for the derivative of a simple eigenvalue of a matrix that is not
Hermitian, or for the factors $\theta_k$ in {prf:ref}`thm-eigenvalues-of-congruent-matrices`.
