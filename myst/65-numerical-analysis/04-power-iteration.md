(sec-power-iteration)=
# Power iteration and QR algorithm

The power method multiplies a vector by a matrix $A$ again and again, and the direction of the vector usually converges to that of an
eigenvector of $A$. The QR algorithm does the same with all columns of a matrix at once, and it computes all eigenvalues. For example, let

$$
A=\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad x=\begin{pmatrix}1\\0\end{pmatrix}.
$$

The vectors $Ax$, $A^2x$, $A^3x$, $A^4x$ are $(2,1)$, $(5,4)$, $(14,13)$, $(41,40)$. They approach the direction of the eigenvector $(1,1)$ for the
eigenvalue $3$. Since $2A^kx=3^k(1,1)+(1,-1)$, the tangent of the angle between $A^kx$ and $(1,1)$ is $3^{-k}$. The eigenvalue is approximated
much better. For $y=(41,40)$ the quotient $y^{\mathsf T}Ay/y^{\mathsf T}y$ is $9842/3281\approx2.99970$. One step of the QR algorithm
takes the QR factorisation of $A$ and multiplies the factors in the other order:

$$
A=\frac1{\sqrt5}\begin{pmatrix}2&-1\\1&2\end{pmatrix}\cdot\frac1{\sqrt5}\begin{pmatrix}5&4\\0&3\end{pmatrix},\qquad
\frac15\begin{pmatrix}5&4\\0&3\end{pmatrix}\begin{pmatrix}2&-1\\1&2\end{pmatrix}
=\begin{pmatrix}2.8&0.6\\0.6&1.2\end{pmatrix}.
$$

After four steps one has a matrix with the diagonal entries $2.99970$ and $1.00030$ and the other entries $0.02469$, all rounded. The
eigenvalues $3$ and $1$ appear on the diagonal.

Every monic polynomial is the characteristic polynomial of a matrix. So the computation of eigenvalues contains the solution of polynomial equations, and the
methods used are iterations. The questions are when they converge, how fast, and how many operations one step needs.

This page contains the following statements.

* {prf:ref}`def-power-method`, {prf:ref}`thm-convergence-of-the-power-method`, and
  {prf:ref}`thm-power-method-for-normal-matrices`: the power method and its convergence, in general and for normal matrices.
* {prf:ref}`thm-inverse-iteration`: inverse iteration, which finds the eigenvalue closest to a given number.
* {prf:ref}`thm-rayleigh-quotient-iteration`: Rayleigh quotient iteration, which has the order $3$ for normal matrices.
* {prf:ref}`thm-subspace-iteration`: the iteration with subspaces.
* {prf:ref}`def-qr-algorithm` and {prf:ref}`prop-accumulated-factors-of-the-qr-algorithm`: the QR algorithm, and its
  relation with the powers of the matrix and with inverse iteration.
* {prf:ref}`thm-convergence-of-the-qr-algorithm`: convergence of the QR algorithm.
* {prf:ref}`prop-reduction-to-hessenberg-form`, {prf:ref}`prop-uniqueness-of-the-hessenberg-form`, and
  {prf:ref}`prop-qr-steps-for-hessenberg-matrices`: reduction to Hessenberg form, and the cost of a step for upper Hessenberg matrices and for
  tridiagonal matrices.
* {prf:ref}`prop-deflation`: removal of an eigenvalue that has been found.
* {prf:ref}`ex-ranking-of-pages`: the stationary distribution of a random walk on a network.

**Conventions.** Let $n\geq1$ and $A\in M_n(\mathbb{C})$. We use the inner product $\langle x,y\rangle=y^*x$ and the Euclidean norm on
$\mathbb{C}^n$, and $\|A\|$ is the operator norm for it. For $\mu\in\mathbb{C}$ we write $A-\mu$ for $A-\mu1_n$. The unit matrix is $1_n$, and $e_1,\dots,e_n$ are its
columns. Let $\lambda_1,\dots,\lambda_n$ be the zeros of the characteristic polynomial $\chi_A$, each as often as its multiplicity says, in an
order with $|\lambda_1|\geq|\lambda_2|\geq\dots\geq|\lambda_n|$. Also for Hermitian matrices we order the eigenvalues by their absolute values.
The index of an eigenvalue and semisimple eigenvalues are defined in {prf:ref}`def-power-bounded-matrix`. If $A$ is diagonalisable, every index is $1$. The
*angle* between a vector $x\neq0$ and a subspace $M\neq0$ of $\mathbb{C}^n$ is the number $\theta\in[0,\frac\pi2]$ with
$\cos\theta=\|Px\|/\|x\|$ and $\sin\theta=\|x-Px\|/\|x\|$, where $P$ is the orthogonal projection onto $M$. Numbers of operations are counted as on
[](#sec-qr-factorisation).

(sec-power-method)=
## The power method

:::{prf:definition} Power method
:label: def-power-method

Let $x_0\in\mathbb{C}^n$ with $\|x_0\|=1$. The *power method* for $A$ and $x_0$ computes the vectors and numbers

$$
x_{k+1}=\frac{Ax_k}{\|Ax_k\|},\qquad\mu_k=x_k^*Ax_k\qquad(k\geq0),
$$

as long as $Ax_k\neq0$. If $Ax_k=0$, it stops, and $x_k$ is an eigenvector for the eigenvalue $0$.
:::

By induction $x_k=A^kx_0/\|A^kx_0\|$. The division by the norm only prevents that the numbers become too great or too small. The number $\mu_k$ is
the one for which $\|Ax_k-\mu x_k\|$ is as small as possible, because $\mu_kx_k$ is the orthogonal projection of $Ax_k$ onto $\mathbb{C}x_k$. The matrix is used only in products
with vectors. So the method is suitable for large matrices with few entries different from $0$.

:::{prf:theorem} Convergence of the power method
:label: thm-convergence-of-the-power-method

Let $\lambda\neq0$ be a semisimple eigenvalue of $A$ such that $|\lambda'|<|\lambda|$ for all other eigenvalues $\lambda'$ of $A$. Let $\rho$ be the greatest
absolute value of the other eigenvalues, and let $m$ be the greatest index of an eigenvalue $\lambda'\neq\lambda$ with $|\lambda'|=\rho$. If there are no
other eigenvalues, let $\rho=0$ and $m=1$. Let $M=\ker(A-\lambda)$ and $N=\operatorname{im}(A-\lambda)$.

1. $\mathbb{C}^n$ is the direct sum of $M$ and $N$. So $x_0=z+w$ with $z\in M$ and $w\in N$.
1. If $z\neq0$, the power method does not stop, and there is a real number $C$ such that for all $k\geq m$

   $$
   \begin{aligned}
   \Bigl\|x_k-\Bigl(\frac\lambda{|\lambda|}\Bigr)^k\frac z{\|z\|}\Bigr\|&\leq C\,k^{m-1}\Bigl(\frac\rho{|\lambda|}\Bigr)^k,\\
   |\mu_k-\lambda|&\leq\|A-\lambda\|\,C\,k^{m-1}\Bigl(\frac\rho{|\lambda|}\Bigr)^k .
   \end{aligned}
   $$
:::

:::{prf:proof}
(1) If $y=(A-\lambda)v$ is in $M$, then $(A-\lambda)^2v=0$, and so $y=(A-\lambda)v=0$ by {prf:ref}`lem-index-and-jordan-blocks`(2). Hence $M\cap N=0$, and the dimensions have the
sum $n$.

(2) $M$ and $N$ are stable under $A$. Since $A-\lambda$ is bijective on the generalised eigenspaces for the other eigenvalues, $N$ is their sum. So the restriction $A|_N$ has the
eigenvalues $\lambda'\neq\lambda$ with the same indices. By {prf:ref}`thm-growth-of-matrix-powers`, applied to the matrix of $A|_N$ for a basis of $N$, there is a number $C'$ with
$\|A^kw\|\leq C'k^{m-1}\rho^k$ for $k\geq m$. For $\rho=0$ this says that $A^kw=0$. Let $\varepsilon_k=\lambda^{-k}A^kw$. Then

$$
\lambda^{-k}A^kx_0=z+\varepsilon_k ,\qquad\|\varepsilon_k\|\leq C'k^{m-1}\Bigl(\frac\rho{|\lambda|}\Bigr)^k .
$$

This is not $0$, because $\varepsilon_k\in N$ and $z\neq0$. So the method does not stop, and $x_k=(\lambda/|\lambda|)^k(z+\varepsilon_k)/\|z+\varepsilon_k\|$. For vectors $u,v\neq0$ we have

$$
\Bigl\|\frac u{\|u\|}-\frac v{\|v\|}\Bigr\|\leq\frac{\|u-v\|}{\|v\|}+\|u\|\,\Bigl|\frac1{\|u\|}-\frac1{\|v\|}\Bigr|\leq\frac{2\|u-v\|}{\|v\|} .
$$

With $u=z+\varepsilon_k$ and $v=z$ this gives the first inequality for $C=2C'/\|z\|$. Let $v_k=(\lambda/|\lambda|)^kz/\|z\|$. Then $(A-\lambda)v_k=0$, and so
$\mu_k-\lambda=x_k^*(A-\lambda)x_k=x_k^*(A-\lambda)(x_k-v_k)$. This gives the second one.
:::

The condition $z\neq0$ excludes only the vectors $x_0$ in the subspace $N\neq\mathbb{C}^n$. The convergence is slow if $\rho/|\lambda|$ is close to $1$. If two different
eigenvalues have the greatest absolute value, there is no convergence in general. For

$$
A=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad x_0=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}
$$

the vectors $x_k$ alternate between $x_0$ and $Ax_0$. In this case the method can be applied to $A-\mu$ with a suitable number $\mu$. This matrix has the eigenvalues $\lambda_i-\mu$ and the same
eigenvectors.

:::{prf:theorem} Power method for normal matrices
:label: thm-power-method-for-normal-matrices

Let $A$ be normal, let $\lambda\neq0$ be an eigenvalue of $A$, and let $0\leq\rho<|\lambda|$ be such that $|\lambda'|\leq\rho$ for all other eigenvalues $\lambda'$ of $A$. Let
$\theta_k$ be the angle between $x_k$ and $\ker(A-\lambda)$, and let $\theta_0<\frac\pi2$. Then for all $k\geq0$

$$
\begin{aligned}
\tan\theta_k&\leq\Bigl(\frac\rho{|\lambda|}\Bigr)^k\tan\theta_0,\\
|\mu_k-\lambda|&\leq(|\lambda|+\rho)\sin^2\theta_k\leq(|\lambda|+\rho)\Bigl(\frac\rho{|\lambda|}\Bigr)^{2k}\tan^2\theta_0 .
\end{aligned}
$$
:::

:::{prf:proof}
$\mathbb{C}^n$ has an orthonormal basis of eigenvectors of $A$ ({prf:ref}`thm-schur-triangular-form`(2)). So the orthogonal complement $N$ of $M=\ker(A-\lambda)$ is spanned by eigenvectors for the other eigenvalues.
Hence $A$ maps $N$ to $N$, and $\|A^kw\|\leq\rho^k\|w\|$ for $w\in N$. Let $x_0=z+w$ with $z\in M$ and $w\in N$. Then $A^kx_0=\lambda^kz+A^kw$, where $\lambda^kz\in M$ and $A^kw\in N$, and
$z\neq0$ because $\theta_0<\frac\pi2$. This gives

$$
\tan\theta_k=\frac{\|A^kw\|}{|\lambda|^k\|z\|}\leq\Bigl(\frac\rho{|\lambda|}\Bigr)^k\frac{\|w\|}{\|z\|}=\Bigl(\frac\rho{|\lambda|}\Bigr)^k\tan\theta_0 .
$$

Let $x_k=u+v$ with $u\in M$ and $v\in N$. Then $\|v\|=\sin\theta_k$, and $(A-\lambda)x_k=(A-\lambda)v\in N$. So $\mu_k-\lambda=v^*(A-\lambda)v$. On $N$ the normal map $A-\lambda$ has at most the
norm $|\lambda|+\rho$.
:::

So for normal matrices the error of $\mu_k$ is of the order of the square of the error of $x_k$. This was visible in the first example. One can also bound the error without knowing $\theta_0$. By {prf:ref}`thm-residual-bounds-for-eigenvalues`(1) a normal matrix $A$ has
an eigenvalue $\lambda'$ with $|\lambda'-\mu_k|\leq\|Ax_k-\mu_kx_k\|$.

(sec-inverse-iteration)=
## Inverse iteration

The power method for $(A-\mu)^{-1}$ finds the eigenvalue of $A$ that is closest to $\mu$. The inverse matrix is not computed. Instead each step solves a linear system with the matrix $A-\mu$. If its LU
factorisation with pivoting is known ({prf:ref}`thm-lu-factorisation-with-pivoting`), a step needs about $2n^2$ operations.

:::{prf:theorem} Inverse iteration
:label: thm-inverse-iteration

Let $\lambda$ be a semisimple eigenvalue of $A$, and suppose that $A$ has other eigenvalues. Let $\mu\in\mathbb{C}$ with $0<|\lambda-\mu|<d$, where $d$ is the least distance of $\mu$ from the other
eigenvalues. Let $x_0\in\mathbb{C}^n$ with $\|x_0\|=1$, and for $k\geq0$ let

$$
(A-\mu)y_k=x_k,\qquad x_{k+1}=\frac{y_k}{\|y_k\|} .
$$

1. Let $x_0=z+w$ with $z\in\ker(A-\lambda)$ and $w\in\operatorname{im}(A-\lambda)$, and let $z\neq0$. Let $m$ be the greatest index of an eigenvalue of $A$ that has the distance $d$ from $\mu$, and let
   $\omega=|\lambda-\mu|/(\lambda-\mu)$. Then there is a number $C$ such that for all $k\geq1$

   $$
   \begin{aligned}
   \Bigl\|x_k-\omega^k\frac z{\|z\|}\Bigr\|&\leq C\,k^{m-1}\Bigl(\frac{|\lambda-\mu|}d\Bigr)^k,\\
   |x_k^*Ax_k-\lambda|&\leq\|A-\lambda\|\,C\,k^{m-1}\Bigl(\frac{|\lambda-\mu|}d\Bigr)^k .
   \end{aligned}
   $$

1. Let $A$ be normal, and let $\theta_k$ be the angle between $x_k$ and $\ker(A-\lambda)$. If $\theta_0<\frac\pi2$, then
   $\tan\theta_k\leq\bigl(|\lambda-\mu|/d\bigr)^k\tan\theta_0$.
1. Let $B\in M_n(\mathbb{C})$, let $x,y\in\mathbb{C}^n$ with $\|x\|=1$ and $(B-\mu)y=x$, and let $E=-\|y\|^{-2}xy^*$. Then $(B+E)y=\mu y$ and $\|E\|=1/\|y\|$.
:::

:::{prf:proof}
(1) Let $F=(A-\mu)^{-1}$. For every eigenvalue $\kappa$ of $A$ we have

$$
F-(\kappa-\mu)^{-1}=-(\kappa-\mu)^{-1}F(A-\kappa) .
$$

The factors commute, and $F$ is invertible. So $F-(\kappa-\mu)^{-1}$ and $A-\kappa$ have the same kernel and the same image, and this is also true for their powers. The index of $\kappa$ is the least number $l$ for which
$(A-\kappa)^l$ has the same kernel as $(A-\kappa)^{l+1}$ ({prf:ref}`lem-index-and-jordan-blocks`(1)). Hence the eigenvalues of $F$ are the numbers $(\kappa-\mu)^{-1}$, and each of them has the same index as $\kappa$. So $(\lambda-\mu)^{-1}$ is a semisimple eigenvalue of $F$ whose absolute value is greater than that of the others, and the greatest absolute value of the others is $1/d>0$.
{prf:ref}`thm-convergence-of-the-power-method` for $F$ gives the first inequality for $k\geq m$. It is true for $k\geq1$ if $C$ is great enough. The second one follows as in the proof of that theorem.

(2) $F$ is normal. So this is {prf:ref}`thm-power-method-for-normal-matrices` for $F$.

(3) We have $Ey=-x$ and $By=\mu y+x$. The norm of $xy^*$ is $\|x\|\,\|y\|$.
:::

If $\mu$ is close to $\lambda$, the convergence is fast. One step is often sufficient. But then $A-\mu$ is nearly singular, and the computed solution of $(A-\mu)y=x$ can have a great relative error. This does no harm.
The computed vector $y$ solves a system $(A+E'-\mu)y=x$, where the matrix $E'$ is small if the growth factor of the elimination is not great ({prf:ref}`thm-backward-error-of-gaussian-elimination`). By (3) for $B=A+E'$, the number $\mu$ and the vector $y$ are an eigenvalue and
an eigenvector of $A+E'+E$ with $\|E\|=1/\|y\|$. So the result is good if $\|y\|$ is great and $E'$ is small.

It is natural to replace $\mu$ in each step by the best approximation that is known, which is the Rayleigh quotient $x_k^*Ax_k$.

:::{prf:theorem} Rayleigh quotient iteration
:label: thm-rayleigh-quotient-iteration

Let $A$ be normal, and let $\lambda$ be an eigenvalue of $A$. Suppose that $A$ has other eigenvalues, and let $\delta$ and $D$ be the least and the greatest of their distances from $\lambda$.
Let $x_0\in\mathbb{C}^n$ with $\|x_0\|=1$. As long as $\mu_k=x_k^*Ax_k$ is not an eigenvalue of $A$, let

$$
(A-\mu_k)y_k=x_k,\qquad x_{k+1}=\frac{y_k}{\|y_k\|} .
$$

Let $\theta_k$ be the angle between $x_k$ and $\ker(A-\lambda)$, and suppose that $\theta_0<\frac\pi2$ and $2D\tan^2\theta_0<\delta$. Then for all $k$ for which $x_k$ is defined

$$
|\mu_k-\lambda|\leq D\sin^2\theta_k<\tfrac12\delta\qquad\text{and}\qquad\tan\theta_{k+1}\leq\frac{2D}\delta\tan^3\theta_k ,
$$

where the last inequality is claimed if $x_{k+1}$ is defined. If $\mu_k$ is an eigenvalue of $A$, then $\mu_k=\lambda$.
:::

:::{prf:proof}
We use induction and assume that $2D\tan^2\theta_k<\delta$. Let $M=\ker(A-\lambda)$, and let $N$ be its orthogonal complement. By {prf:ref}`thm-schur-triangular-form`(2) $\mathbb{C}^n$ has an orthonormal basis of eigenvectors of $A$, and so $N$ has an orthonormal basis of eigenvectors for
the other eigenvalues. Let $x_k=u+v$ with $u\in M$ and $v\in N$. Then $(A-\lambda)x_k=(A-\lambda)v\in N$. Hence $\mu_k-\lambda=v^*(A-\lambda)v$, and so $|\mu_k-\lambda|\leq D\|v\|^2=D\sin^2\theta_k\leq D\tan^2\theta_k<\frac12\delta$. Every eigenvalue $\lambda'\neq\lambda$ satisfies

$$
|\lambda'-\mu_k|\geq\delta-|\lambda-\mu_k|>\tfrac12\delta .
$$

So $\mu_k$ is not one of them. If $\mu_k\neq\lambda$, then $y_k=(\lambda-\mu_k)^{-1}u+(A-\mu_k)^{-1}v$, where the second term is in $N$ and has at most the norm $\frac2\delta\|v\|$. Therefore

$$
\tan\theta_{k+1}\leq\frac{|\lambda-\mu_k|\cdot\frac2\delta\|v\|}{\|u\|}\leq\frac{2D}\delta\sin^2\theta_k\tan\theta_k\leq\frac{2D}\delta\tan^3\theta_k .
$$

This is at most $\tan\theta_k$, and so the assumption is true for $k+1$.
:::

Let $q=(2D/\delta)^{1/2}\tan\theta_0<1$. By the theorem $(2D/\delta)^{1/2}\tan\theta_k\leq q^{3^k}$. So the number of correct digits becomes about three times as great in each step. For the matrix of the first example and $x_0=(2,1)/\sqrt5$ the
numbers $\tan\theta_0$, $\tan\theta_1$, and $\tan\theta_2$ are $3^{-1}$, $3^{-3}$, and $3^{-9}$, because for a Hermitian matrix with two rows and two eigenvalues $\lambda$ and $\lambda'$ we have
$|\lambda-\mu_k|=|\lambda-\lambda'|\sin^2\theta_k$ and $|\lambda'-\mu_k|=|\lambda-\lambda'|\cos^2\theta_k$, and so $\tan\theta_{k+1}=\tan^3\theta_k$. If $\theta_0$ is not small, it is hard to say which eigenvalue is found.
In each step there is a new matrix $A-\mu_k$, and its factorisation has to be computed.

(sec-subspace-iteration)=
## Subspace iteration

Let $1\leq p<n$ and $|\lambda_p|>|\lambda_{p+1}|$. We write $M_p$ for the sum of the generalised eigenspaces of $A$ for the eigenvalues $\lambda$ with $|\lambda|\geq|\lambda_p|$, and $N_p$ for the sum of the others. So
$\dim M_p=p$, $\dim N_p=n-p$, and $\mathbb{C}^n$ is the direct sum of $M_p$ and $N_p$ ({prf:ref}`prop-generalised-eigenspaces` and {prf:ref}`thm-triangularisable-endomorphisms`). Both are stable under $A$, and the
characteristic polynomial of the restriction of $A$ to $M_p$ is $(t-\lambda_1)\cdots(t-\lambda_p)$. The distance of two subspaces $S$ and $M$ of $\mathbb{C}^n$ of the same dimension is
$d(S,M)=\|P_S-P_M\|$, where $P_S$ and $P_M$ are the orthogonal projections onto $S$ and $M$.

:::{prf:theorem} Subspace iteration
:label: thm-subspace-iteration

Let $1\leq p<n$ and $|\lambda_p|>|\lambda_{p+1}|$. Let $a$ and $b$ be the greatest indices of eigenvalues of $A$ with the absolute values $|\lambda_{p+1}|$ and $|\lambda_p|$. Let
$S_0\subseteq\mathbb{C}^n$ be a subspace of dimension $p$ with $S_0\cap N_p=0$, and let $S_k=A^kS_0$.

1. All $S_k$ have the dimension $p$, and there is a number $C$ such that for $k\geq a$

   $$
   d(S_k,M_p)\leq C\,k^{a+b-2}\left|\frac{\lambda_{p+1}}{\lambda_p}\right|^k .
   $$

1. Let $A$ be normal, and let $\Theta_k\in[0,\frac\pi2]$ with $\sin\Theta_k=d(S_k,M_p)$. Then $\Theta_0<\frac\pi2$ and $\tan\Theta_k\leq|\lambda_{p+1}/\lambda_p|^k\tan\Theta_0$.
1. Let the columns of $X_0\in M_{n,p}(\mathbb{C})$ be an orthonormal basis of $S_0$, and for $k\geq0$ let $AX_k=X_{k+1}R_{k+1}$ be a reduced QR factorisation. Then the columns of $X_k$ are an orthonormal basis
   of $S_k$. For $T_k=X_k^*AX_k$ we have $\|AX_k-X_kT_k\|\leq2\|A\|\,d(S_k,M_p)$, and the coefficients of the characteristic polynomial of $T_k$ converge to those of $(t-\lambda_1)\cdots(t-\lambda_p)$.
1. Let the columns of $Y\in M_{n,n-p}(\mathbb{C})$ be a basis of $N_p$. The columns of a matrix $X\in M_{n,p}(\mathbb{C})$ are a basis of a subspace $S_0$ as above if and only if $\det\begin{pmatrix}X&Y\end{pmatrix}\neq0$.
:::

:::{prf:proof}
*Distances.* Let $S$ and $M$ have the same dimension. For $x\in\mathbb{C}^n$

$$
(P_S-P_M)x=P_S(1_n-P_M)x-(1_n-P_S)P_Mx ,
$$

and the two terms are orthogonal. So $\|(P_S-P_M)x\|^2\leq g^2\bigl(\|(1_n-P_M)x\|^2+\|P_Mx\|^2\bigr)=g^2\|x\|^2$ for the maximum $g$ of $\|P_S(1_n-P_M)\|=\|(1_n-P_M)P_S\|$ and $\|(1_n-P_S)P_M\|$. These two norms are
equal. In fact, let the columns of $X$ and $Z$ be orthonormal bases of $S$ and $M$. Since $X^*(1_n-P_M)X=1-(Z^*X)^*(Z^*X)$, the square of $\|(1_n-P_M)P_S\|=\|(1_n-P_M)X\|$ is $1-s^2$ for the least singular value $s$ of the square matrix
$Z^*X$, and $X^*Z$ has the same singular values. Further $\|(1_n-P_S)P_M\|=\|(1_n-P_S)(P_M-P_S)\|\leq\|P_S-P_M\|$. Hence

$$
d(S,M)=\|(1_n-P_S)P_M\|=\|(1_n-P_M)P_S\| ,
$$

and this is the greatest distance of a unit vector of $M$ from $S$, and of a unit vector of $S$ from $M$.

(1) We write $M$ and $N$ for $M_p$ and $N_p$. The projection onto $M$ along $N$ is injective on $S_0$, and so it is a bijection from $S_0$ to $M$. Hence there is a linear map $L\colon M\to N$ with $S_0=\{u+Lu:u\in M\}$. Since $\lambda_p\neq0$, the restriction
$A|_M$ is invertible. For $L_k=(A|_N)^kL(A|_M)^{-k}$ we get

$$
S_k=\{A^ku+A^kLu:u\in M\}=\{v+L_kv:v\in M\} .
$$

So $\dim S_k=p$. For a unit vector $v\in M$ the distance from $S_k$ is at most $\|L_kv\|$, and so $d(S_k,M)\leq\|L_k\|$. By {prf:ref}`thm-growth-of-matrix-powers`, $\|(A|_N)^k\|\leq C'k^{a-1}|\lambda_{p+1}|^k$ for $k\geq a$. The inverse of a Jordan
block $J$ with the eigenvalue $\kappa\neq0$ has only the eigenvalue $\kappa^{-1}$, and the kernel of $J^{-1}-\kappa^{-1}=-\kappa^{-1}J^{-1}(J-\kappa)$ has the dimension $1$. So it is similar to a Jordan block of the same size. Hence the eigenvalues of
$(A|_M)^{-1}$ with the greatest absolute value $1/|\lambda_p|$ have at most the index $b$, and the theorem gives $\|(A|_M)^{-k}\|\leq C''k^{b-1}|\lambda_p|^{-k}$ for $k\geq1$.

(2) Now $M$ and $N$ are orthogonal to each other, because $A$ has an orthonormal basis of eigenvectors. For a unit vector $v\in M$ the vector $v+L_kv$ has the distance $\|L_kv\|$ from $M$ and the norm $(1+\|L_kv\|^2)^{1/2}$. So
$\sin\Theta_k=\|L_k\|/(1+\|L_k\|^2)^{1/2}$, that is, $\tan\Theta_k=\|L_k\|$. The maps $(A|_N)^k$ and $(A|_M)^{-k}$ have the norms $|\lambda_{p+1}|^k$ and $|\lambda_p|^{-k}$.

(3) By induction the columns of $X_k$ are an orthonormal basis of $S_k$. In fact, then the columns of $AX_k$ are a basis of $S_{k+1}$, and {prf:ref}`thm-existence-and-uniqueness-of-the-qr-factorisation`(2) says that the columns of $X_{k+1}$ span the same subspace. Let $P=P_{S_k}=X_kX_k^*$ and
$P'=P_M$. Then $AX_k-X_kT_k=(1_n-P)AX_k$ has the norm $\|(1_n-P)AP\|$. As $M$ is stable under $A$, we have $(1_n-P')AP'=0$, and so

$$
(1_n-P)AP=(1_n-P)A(P-P')+(P'-P)AP' .
$$

This proves the inequality. Let the columns of $Y_k$ be an orthonormal basis of the orthogonal complement of $S_k$. In the orthonormal basis given by $X_k$ and $Y_k$ the matrix $PAP$ has the diagonal blocks $T_k$ and $0$ and zeros elsewhere. So its
characteristic polynomial is $t^{n-p}\chi_{T_k}(t)$. In the same way that of $P'AP'$ is $t^{n-p}(t-\lambda_1)\cdots(t-\lambda_p)$. By (1) $PAP$ converges to $P'AP'$ for $k\to\infty$, and the coefficients of the characteristic polynomial are continuous
functions of the entries.

(4) The determinant is not $0$ if and only if the columns of $X$ and $Y$ together are a basis of $\mathbb{C}^n$.
:::

The determinant in (4) is a polynomial in the entries of $X$, and it is not the polynomial $0$. So the exceptional matrices $X$ form a set of Lebesgue measure $0$, and almost every subspace is a good start. For $p=1$ the iteration is the power method. The factorisations
are necessary in practice. If $|\lambda_1|>|\lambda_2|$, the directions of the columns of $A^kX_0$ all converge in general to that of an eigenvector for $\lambda_1$, and the columns become nearly linearly dependent.

(sec-qr-algorithm)=
## The QR algorithm

:::{prf:definition} QR algorithm
:label: def-qr-algorithm

Let $\sigma_0,\sigma_1,\dots\in\mathbb{C}$. A *QR algorithm* for $A$ with the *shifts* $\sigma_k$ consists of matrices $A_k$, $Q_k$, $R_k\in M_n(\mathbb{C})$ for $k\geq0$ with $A_0=A$ such that

$$
A_k-\sigma_k=Q_kR_k\quad\text{is a QR factorisation, and}\quad A_{k+1}=R_kQ_k+\sigma_k .
$$

The shift $\sigma_k$ can be chosen when $A_k$ is known. If all shifts are $0$, this is the QR algorithm without shifts.
:::

For real matrices and real shifts all matrices can be real. The choice of the QR factorisations is not important. Another choice multiplies $Q_k$ by diagonal unitary matrices if $A_k-\sigma_k$ is invertible
({prf:ref}`thm-existence-and-uniqueness-of-the-qr-factorisation`), and then the absolute values of the entries of $A_{k+1}$ are the same.

:::{prf:proposition} Accumulated factors
:label: prop-accumulated-factors-of-the-qr-algorithm

For a QR algorithm with shifts $\sigma_k$ let $\hat Q_k=Q_0Q_1\cdots Q_{k-1}$ and $\hat R_k=R_{k-1}\cdots R_1R_0$, where $\hat Q_0=\hat R_0=1_n$.

1. $\hat Q_k$ is unitary, and $A_k=\hat Q_k^*A\hat Q_k$. So $A_k$ has the same eigenvalues as $A$.
1. $(A-\sigma_{k-1})\cdots(A-\sigma_1)(A-\sigma_0)=\hat Q_k\hat R_k$, and this is a QR factorisation. Without shifts it is $A^k=\hat Q_k\hat R_k$.
1. Let $q_k=\hat Q_ke_n$ be the last column of $\hat Q_k$. Then $q_k^*Aq_k$ is the entry of $A_k$ at $(n,n)$. If $\sigma_k$ is not an eigenvalue of $A$, then $q_{k+1}$ is a multiple of $\bigl((A-\sigma_k)^*\bigr)^{-1}q_k$.
:::

:::{prf:proof}
(1) $R_k=Q_k^*(A_k-\sigma_k)$, and so $A_{k+1}=Q_k^*(A_k-\sigma_k)Q_k+\sigma_k=Q_k^*A_kQ_k$. The claim follows by induction.

(2) By (1) $\hat Q_k(A_k-\sigma_k)=(A-\sigma_k)\hat Q_k$. Therefore

$$
\hat Q_{k+1}\hat R_{k+1}=\hat Q_kQ_kR_k\hat R_k=\hat Q_k(A_k-\sigma_k)\hat R_k=(A-\sigma_k)\hat Q_k\hat R_k ,
$$

and the claim follows by induction.

(3) The first statement is (1). From $Q_k^{-1}=R_k(A_k-\sigma_k)^{-1}$ we get $Q_k=(Q_k^{-1})^*=\bigl((A_k-\sigma_k)^*\bigr)^{-1}R_k^*$. The matrix $R_k^*$ is lower triangular. So $R_k^*e_n=\overline r\,e_n$, where $r$ is the last diagonal entry of $R_k$, and

$$
q_{k+1}=\hat Q_kQ_ke_n=\overline r\,\hat Q_k\bigl((A_k-\sigma_k)^*\bigr)^{-1}e_n=\overline r\,\bigl((A-\sigma_k)^*\bigr)^{-1}q_k . \qedhere
$$
:::

So the QR algorithm contains two iterations with vectors. Without shifts, the first column of $\hat Q_k$ is, up to a factor of absolute value $1$, the vector of the power method for $A$ and $e_1$ if $A^ke_1\neq0$. The last column is given by inverse iteration
for the matrix $A^*$. If $\sigma_k$ is always the entry of $A_k$ at $(n,n)$, then $\overline{\sigma_k}=q_k^*A^*q_k$, and the vectors $q_k$ are, up to such factors, those of the Rayleigh quotient iteration for $A^*$ and $e_n$. So for normal matrices {prf:ref}`thm-rayleigh-quotient-iteration`
says that the last row of $A_k$ converges with the order $3$ to a multiple of $e_n^*$, if $e_n$ is close enough to an eigenvector of $A^*$. In fact, the norm of the part of this row before the last entry is $\|(A^*-\overline{\sigma_k})q_k\|$.

:::{prf:theorem} Convergence of the QR algorithm
:label: thm-convergence-of-the-qr-algorithm

Let $A_k=(a_{ij}^{(k)})$ be the matrices of a QR algorithm for $A$ without shifts.

1. Let $1\leq p<n$ and $|\lambda_p|>|\lambda_{p+1}|$. Let $N_p$ be the sum of the generalised eigenspaces of $A$ for the eigenvalues $\lambda$ with $|\lambda|<|\lambda_p|$, and suppose that the span of $e_1,\dots,e_p$ and $N_p$ have the intersection $0$. Let $a$ and $b$ be the greatest
   indices of eigenvalues of $A$ with the absolute values $|\lambda_{p+1}|$ and $|\lambda_p|$. Then there is a number $C$ with

   $$
   |a_{ij}^{(k)}|\leq C\,k^{a+b-2}\left|\frac{\lambda_{p+1}}{\lambda_p}\right|^k\qquad(1\leq j\leq p<i\leq n,\ k\geq a).
   $$

   For $k\to\infty$ the characteristic polynomials of the blocks of $A_k$ with $i,j\leq p$ and with $i,j>p$ converge to $(t-\lambda_1)\cdots(t-\lambda_p)$ and $(t-\lambda_{p+1})\cdots(t-\lambda_n)$.
1. Let $|\lambda_1|>|\lambda_2|>\dots>|\lambda_n|$, and let $A=X\operatorname{diag}(\lambda_1,\dots,\lambda_n)X^{-1}$, where $X^{-1}$ has an LU factorisation. Then $a_{ii}^{(k)}\to\lambda_i$ for $k\to\infty$ and $1\leq i\leq n$, and there is a number $C$ with

   $$
   |a_{ij}^{(k)}|\leq C\min_{j\leq p<i}\left|\frac{\lambda_{p+1}}{\lambda_p}\right|^k\qquad(1\leq j<i\leq n,\ k\geq1).
   $$

   If $A$ is Hermitian, then $A_k\to\operatorname{diag}(\lambda_1,\dots,\lambda_n)$.
1. Let $A$ be an upper Hessenberg matrix with $a_{j+1,j}\neq0$ for $1\leq j<n$. Then the condition on $N_p$ in (1) is satisfied for every $p$ with $|\lambda_p|>|\lambda_{p+1}|$, and the condition on $X^{-1}$ in (2) is satisfied if
   $|\lambda_1|>\dots>|\lambda_n|$.
:::

:::{prf:proof}
(1) Let $S_0$ be the span of $e_1,\dots,e_p$, and let $S_k=A^kS_0$. By {prf:ref}`thm-subspace-iteration`(1) this is a subspace of dimension $p$. Let $\hat Q_k=\begin{pmatrix}X_k&Y_k\end{pmatrix}$, where $X_k$ consists of the first $p$ columns. Since $A^k=\hat Q_k\hat R_k$ and $\hat R_k$ is upper triangular
({prf:ref}`prop-accumulated-factors-of-the-qr-algorithm`(2)), the vectors $A^ke_1,\dots,A^ke_p$ are in the span of the columns of $X_k$. So the columns of $X_k$ are an orthonormal basis of $S_k$. The block of $A_k=\hat Q_k^*A\hat Q_k$ with $j\leq p<i$ is $Y_k^*AX_k$. Its norm is
$\|(1_n-P)AP\|$ for the orthogonal projection $P$ onto $S_k$, and by the proof of {prf:ref}`thm-subspace-iteration`(3) this is at most $2\|A\|\,d(S_k,M_p)$. So the inequality follows from {prf:ref}`thm-subspace-iteration`(1).

The block with $i,j\leq p$ is $T_k=X_k^*AX_k$, and its characteristic polynomial converges by {prf:ref}`thm-subspace-iteration`(3). The block with $i,j>p$ is $T'_k=Y_k^*AY_k$. As in that proof, $(1_n-P)A(1_n-P)$ has the characteristic polynomial $t^p\chi_{T'_k}(t)$. It converges to that of
$(1_n-P')A(1_n-P')$, where $P'$ is the orthogonal projection onto $M_p$. In an orthonormal basis whose first $p$ vectors are in $M_p$, the matrix of $A$ is block triangular, and its diagonal blocks are the matrix of $A|_{M_p}$ and a matrix $T'$. So
$\chi_{T'}=(t-\lambda_{p+1})\cdots(t-\lambda_n)$, and the limit is $t^p\chi_{T'}(t)$.

(2) Let $W=X^{-1}$, and let $W_p$ be the block of its first $p$ rows and columns. $N_p$ is the span of the last $n-p$ columns of $X$. So a vector $x$ is in $N_p$ if and only if the first $p$ components of $Wx$ are $0$. For $x=c_1e_1+\dots+c_pe_p$ this means that $W_pc=0$. Hence the condition in (1) says that
$\det W_p\neq0$. By {prf:ref}`thm-existence-and-uniqueness-of-the-lu-factorisation`(3) this is true for all $p<n$, because $W$ has an LU factorisation. All eigenvalues are simple, so $a=b=1$ in (1). If $C$ is the maximum of the constants for $p=1,\dots,n-1$, this gives the inequality. By (1) the sum
$a_{11}^{(k)}+\dots+a_{pp}^{(k)}$ converges to $\lambda_1+\dots+\lambda_p$ for $p<n$, and for $p=n$ it is equal to the trace of $A$. So $a_{ii}^{(k)}\to\lambda_i$. If $A$ is Hermitian, then $A_k$ is Hermitian too.

(3) Let $x\neq0$ be in the span of $e_1,\dots,e_p$, and let $j\leq p$ be the greatest number with $x_j\neq0$. The last component of $Ax$ that is not $0$ is at the place $j+1$, and it is $a_{j+1,j}x_j$. By induction the last component of $A^ix$ that is not $0$ is at $j+i$ for $i\leq n-j$. So
$x,Ax,\dots,A^{n-j}x$ are linearly independent. If $x$ were in $N_p$, these $n-j+1>n-p$ vectors would be in $N_p$. This is impossible. Hence the condition in (1) is true. In (2) it is true for all $p<n$, and by the proof of (2) $\det W_p\neq0$ for $p<n$. Also $\det W\neq0$, and $W$ has an LU factorisation.
:::

The condition on $X^{-1}$ cannot be omitted in (2). For $A=\operatorname{diag}(1,2)$ all matrices $A_k$ are equal to $A$ if the factors $R_k$ have a positive diagonal, and the eigenvalues are in the wrong order. If two eigenvalues have the same absolute value, blocks with two or more rows can remain. An example is

$$
A=\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$

with the eigenvalues $1$ and $-1$, where $A=A\cdot1_2$ is a QR factorisation and $A_k=A$ for all $k$. For a real matrix it can happen that only conjugate eigenvalues have the same absolute value and that they are simple. Under the condition of (1) the diagonal blocks then have one or two rows. The entries above the
diagonal need not converge. For

$$
A=\begin{pmatrix}2&1\\0&-1\end{pmatrix}\qquad\text{we get}\qquad A_k=\begin{pmatrix}2&(-1)^k\\0&-1\end{pmatrix}
$$

if the factors $R_k$ have a positive diagonal.

(sec-hessenberg-form)=
## Hessenberg form and deflation

One step of the QR algorithm for a matrix without zeros needs a number of operations of the order of $n^3$. Therefore $A$ is first transformed into an upper Hessenberg matrix ({prf:ref}`def-hessenberg-matrix`), and the steps of the algorithm keep this form. Finitely many steps of elimination
are sufficient for this, over every field ({prf:ref}`thm-hessenberg-form-and-characteristic-polynomial`(3)). With reflections the transformation is unitary.

:::{prf:proposition} Reduction to Hessenberg form by reflections
:label: prop-reduction-to-hessenberg-form

Let $n\geq2$.

1. There is a product $Q\in M_n(\mathbb{C})$ of at most $n-2$ Householder reflections with $Qe_1=e_1$ such that $Q^*AQ$ is an upper Hessenberg matrix. If $A$ is real, $Q$ can be real, and then $Q^{\mathsf T}AQ$ and the vectors of the reflections are computed with at most
   $\frac{10}3n^3$ operations.
1. If $A$ is Hermitian, the matrix $Q^*AQ$ in (1) is Hermitian and tridiagonal.
:::

:::{prf:proof}
(1) Let $A^{(1)}=A$, and suppose that $A^{(k)}$ has zeros at all places $(i,j)$ with $j<k$ and $i>j+1$, where $1\leq k\leq n-2$. Let $x\in\mathbb{C}^{n-k}$ be the part of the column $k$ in the rows $k+1,\dots,n$. If $x=0$, let $H_k=1_n$. Otherwise let $H_k$ have the diagonal blocks $1_k$ and $H_v$ with the vector
$v$ of {prf:ref}`prop-properties-of-householder-reflections`(3) for $x$. The multiplication by $H_k$ from the left changes only the rows after the row $k$. In the columns before $k$ these rows have only zeros. In the column $k$ all entries below the row $k+1$ become $0$. The multiplication by $H_k$ from the right changes only the columns after the column $k$. So $A^{(k+1)}=H_kA^{(k)}H_k$ has zeros at all places with $j\leq k$ and $i>j+1$. The matrix $A^{(n-1)}$ is an upper Hessenberg matrix, $Q=H_1\cdots H_{n-2}$, and $H_ke_1=e_1$ for
all $k$.

For a real matrix and $l=n-k$ the vector $v$ and the new entry of the column $k$ need at most $2l+2$ operations, and the product of $H_v$ with one vector needs $4l$, as in the proof of {prf:ref}`thm-qr-factorisation-by-reflections`. There are $l$ such products from the left and $n$ from the right. The sum is at
most

$$
\sum_{l=1}^{n-1}(2l+2+4l^2+4ln)=\tfrac{10}3n^3-3n^2+\tfrac53n-2\leq\tfrac{10}3n^3 .
$$

(2) $Q^*AQ$ is Hermitian, and so the entries at $(i,j)$ with $j>i+1$ are $0$ too.
:::

:::{prf:proposition} Uniqueness of the Hessenberg form
:label: prop-uniqueness-of-the-hessenberg-form

Let $Q,V\in M_n(\mathbb{C})$ be unitary with $Qe_1=Ve_1$ such that $H=Q^*AQ$ and $G=V^*AV$ are upper Hessenberg matrices, and let $h_{j+1,j}\neq0$ for $1\leq j<n$. Then there is a diagonal unitary matrix $D$ with $V=QD$ and $G=D^*HD$.
:::

:::{prf:proof}
Let $W=V^*Q$, and let $w_1,\dots,w_n$ be its columns. Then $GW=V^*AQ=WH$ and $w_1=e_1$. The column $j<n$ of this equation is

$$
h_{j+1,j}w_{j+1}=Gw_j-\sum_{i=1}^jh_{ij}w_i .
$$

If $w_i$ is in the span of $e_1,\dots,e_i$ for $i\leq j$, then $Gw_j$ is in the span of $e_1,\dots,e_{j+1}$, because $G$ is an upper Hessenberg matrix. So $w_{j+1}$ is in this span too. By induction $W$ is upper triangular. Since $W$ is unitary, $W^{-1}=W^*$ is both upper and lower triangular, and $W$ is diagonal. Let
$D=W^*$. Then $V=QD$ and $G=V^*AV=D^*HD$.
:::

Hence a step of the QR algorithm for a Hessenberg matrix can be computed in another way. If a unitary matrix $V$ has the same first column as the matrix $Q_k$ of the step and $V^*A_kV$ is a Hessenberg matrix, then it is $A_{k+1}$ up to a diagonal unitary matrix, if the entries of $A_{k+1}$ directly below the diagonal are not
$0$. In this way two steps with conjugate shifts can be done for a real matrix without complex numbers.

:::{prf:proposition} QR steps for Hessenberg matrices
:label: prop-qr-steps-for-hessenberg-matrices

Let $n\geq2$, let $H\in M_n(\mathbb{C})$ be an upper Hessenberg matrix, and let $\sigma\in\mathbb{C}$. Let $H-\sigma=QR$ be the QR factorisation that is computed by $n-1$ Givens rotations in the rows $k$ and $k+1$ for $k=1,\dots,n-1$
({prf:ref}`prop-givens-rotations`(3)), and let $H'=RQ+\sigma$.

1. $H'$ is an upper Hessenberg matrix. For real $H$ and $\sigma$ it is computed with at most $6n^2+8n$ operations.
1. If $H$ is Hermitian and tridiagonal, then $H'$ is Hermitian and tridiagonal. For real $H$ and $\sigma$ it is computed with at most $32n$ operations.
:::

:::{prf:proof}
(1) Let $G_1,\dots,G_{n-1}$ be the rotations, so that $R=G_{n-1}\cdots G_1(H-\sigma)$ and $Q=G_1^*\cdots G_{n-1}^*$. The multiplication of $R$ by $G_k^*$ from the right changes only the columns $k$ and $k+1$. If this is done for $k=1,\dots,n-1$ in this order, the columns $k$ and $k+1$ have before the step $k$ only
zeros below the row $k+1$, and so this is true afterwards. Hence $RQ$ has zeros at all places $(i,j)$ with $i>j+1$. For real numbers the step $k$ needs $6$ operations for each of the first $k+1$ rows. Together these are $\sum_{k=1}^{n-1}6(k+1)=3n^2+3n-6$ operations. The factorisation needs at most the same number
({prf:ref}`prop-givens-rotations`(3)), and the subtraction and the addition of $\sigma$ need $2n$.

(2) $H'=Q^*HQ$ is Hermitian ({prf:ref}`prop-accumulated-factors-of-the-qr-algorithm`(1)), and by (1) it is tridiagonal. Let $H$ and $\sigma$ be real. In the step $k$ of the factorisation only the columns $k+1$ and $k+2$ have to be changed, because the rows $k$ and $k+1$ have only zeros in the later columns. So the step needs at most
$18$ operations. Since $H'$ is symmetric, it is sufficient to compute the entries on and below the diagonal. In the row $i$ these are at the places $i-1$ and $i$. The row $i$ of $R$ begins with $i-1$ zeros. So for these two entries only the multiplications of the row by $G_{i-1}^{\mathsf T}$ and $G_i^{\mathsf T}$ are
needed, which are $12$ operations. Together we get at most $18n+12n+2n$.
:::

:::{prf:proposition} Deflation
:label: prop-deflation

Let $\lambda$ be an eigenvalue of $A$ and $v\neq0$ with $Av=\lambda v$.

1. Let $w\in\mathbb{C}^n$ with $w^*v=1$, and let $c\in\mathbb{C}$. Then $(t-\lambda)\,\chi_{A+cvw^*}(t)=(t-\lambda-c)\,\chi_A(t)$. So $A+cvw^*$ has the eigenvalue $\lambda+c$ instead of $\lambda$ once, and its other eigenvalues are those of $A$. If $A$ is normal and $w=v/\|v\|^2$, then
   $A+cvw^*$ is normal too.
1. Let $H$ be a Householder reflection or $1_n$ such that $Hv$ is a multiple of $e_1$. Then

   $$
   HAH=\begin{pmatrix}\lambda&r\\0&A'\end{pmatrix}
   $$

   with a row $r$ and a matrix $A'\in M_{n-1}(\mathbb{C})$, and $\chi_A=(t-\lambda)\chi_{A'}$.
1. Let $A$ be an upper Hessenberg matrix with $a_{j+1,j}\neq0$ for $1\leq j<n$, and let $A-\lambda=QR$ be a QR factorisation. Then the last row of $RQ+\lambda$ is $(0,\dots,0,\lambda)$.
1. Let $A_k$ be a matrix of a QR algorithm for $A$, and let $1\leq p<n$. Let $B$ be the matrix $A_k$ in which the block $A_k'$ of the entries with $j\leq p<i$ is replaced by $0$. Then $B$ has the same eigenvalues as a matrix $A+E$ with $\|E\|=\|A_k'\|$.
:::

:::{prf:proof}
(2) A matrix $H$ exists by {prf:ref}`prop-properties-of-householder-reflections`(3). We have $H=H^{-1}$, and $HAHe_1$ is a multiple of $HAv=\lambda Hv$. So the first column of $HAH$ is $\lambda e_1$, and $\chi_A=\chi_{HAH}$ is the product of the characteristic polynomials of the diagonal blocks.

(1) Let $H$ and $A'$ be as in (2), and let $Hv=\alpha e_1$ with $\alpha\neq0$. Then $Hvw^*H$ is the matrix with the first row $\alpha w^*H$ and zeros elsewhere. Its first entry is $\alpha w^*He_1=w^*v=1$. So $H(A+cvw^*)H$ is block triangular with the diagonal blocks $\lambda+c$ and $A'$, and
$\chi_{A+cvw^*}=(t-\lambda-c)\chi_{A'}$. If $A$ is normal, $v/\|v\|$ belongs to an orthonormal basis of eigenvectors of $A$, and these are also eigenvectors of $A+cvv^*/\|v\|^2$.

(3) The first $n-1$ columns of $A-\lambda$ are linearly independent, because the last entry of the column $j$ that is not $0$ is at the place $j+1$. So the first $n-1$ diagonal entries of $R$ are not $0$. Since $R$ is not invertible, its last diagonal entry is $0$. So the last rows of $R$ and of $RQ$ are $0$.

(4) $A_k=\hat Q_k^*A\hat Q_k$ and $B=A_k+F$, where $F$ has the block $-A_k'$ and zeros elsewhere. Let $E=\hat Q_kF\hat Q_k^*$. Then $B=\hat Q_k^*(A+E)\hat Q_k$ and $\|E\|=\|F\|=\|A_k'\|$.
:::

Item (4) tells when the QR algorithm can go on with smaller matrices. For a Hessenberg matrix the block $A_k'$ has only one entry that can be different from $0$, at $(p+1,p)$. If its absolute value is not greater than the rounding errors, which are about $u\|A\|$ for the unit roundoff $u$
({prf:ref}`def-standard-model-of-rounded-arithmetic`), it is set to $0$, and the eigenvalues of the two diagonal blocks are computed separately. For a Hermitian matrix the block with $i\leq p<j$ is also replaced by $0$. The error matrix then is Hermitian with the same norm, and the eigenvalues change by at most $\|A_k'\|$
({prf:ref}`thm-weyl-eigenvalue-inequalities`(3)).

:::{prf:example} Ranking of pages
:label: ex-ranking-of-pages

In a network with $n$ pages let $s_{ij}$ be the probability that a reader of the page $i$ goes to the page $j$, for instance $1$ divided by the number of links on the page $i$ if one of them leads to the page $j$, and $0$ otherwise. We suppose that $S=(s_{ij})$ is row stochastic.
Let $0<\alpha<1$, let $e$ be the column with all entries $1$, and let $w$ be a row with nonnegative entries and the sum $we=1$. The matrix

$$
G=\alpha S+(1-\alpha)ew
$$

is row stochastic. It describes readers who follow a link with the probability $\alpha$ and otherwise choose a page with the probabilities $w$. For a row $x$ let $\|x\|_1=\sum_i|x_i|$.

1. There is exactly one row $\pi$ with $\pi G=\pi$ and $\pi e=1$. It is $\pi=(1-\alpha)\sum_{k\geq0}\alpha^kwS^k$, and its entries are nonnegative. So it is the only stationary distribution of $G$
   ({prf:ref}`thm-stationary-distributions`). The number $\pi_i$ is a measure of the importance of the page $i$.
1. Let $p_0$ be a row with nonnegative entries and $p_0e=1$, and let $p_{k+1}=p_kG=\alpha p_kS+(1-\alpha)w$. Then $\|p_k-\pi\|_1\leq\alpha^k\|p_0-\pi\|_1\leq2\alpha^k$.
1. If $1,\kappa_2,\dots,\kappa_n$ are the zeros of $\chi_S$, then $1,\alpha\kappa_2,\dots,\alpha\kappa_n$ are those of $\chi_G$.

*Proof.* Since $S$ is row stochastic, $\|xS\|_1\leq\|x\|_1$ for every row $x$, and $xSe=xe$. If $xe=0$, then $xG=\alpha xS$, and so $\|xG\|_1\leq\alpha\|x\|_1$ and $xGe=0$. The series in (1) converges, its sum $\pi$ satisfies $\pi e=(1-\alpha)\sum_k\alpha^k=1$, and
$\alpha\pi S+(1-\alpha)w=\pi$. This is $\pi G=\pi$. For $x=p_0-\pi$ we have $xe=0$ and $p_k-\pi=xG^k$. This gives (2), and the uniqueness in (1) follows for a second solution $p_0$, because $p_k=p_0$. For (3) we use {prf:ref}`prop-deflation`(1) for the matrix $\alpha S$ with the eigenvalue $\alpha$
and the eigenvector $e$, with $we=1$ and $c=1-\alpha$. $\square$

So the iteration is the power method for $G^{\mathsf T}$, where no division by a norm is needed because the sum of the entries remains $1$. By (3) the eigenvalues other than $1$ have absolute values of at most $\alpha$. The factor $\alpha$ does not depend on the number of pages. For $\alpha=0.85$ we have
$2\alpha^{100}<2\cdot10^{-7}$.

For three pages with links from $1$ to $2$ and $3$, from $2$ to $3$, and from $3$ to $1$, for $\alpha=0.85$ and $w=(\frac13,\frac13,\frac13)$ we have

$$
S=\begin{pmatrix}0&\frac12&\frac12\\0&0&1\\1&0&0\end{pmatrix},\qquad
\begin{aligned}
\pi_1&=0.05+0.85\,\pi_3,\\
\pi_2&=0.05+0.425\,\pi_1,\\
\pi_3&=0.05+0.425\,\pi_1+0.85\,\pi_2,
\end{aligned}
$$

and $\pi\approx(0.3878,0.2148,0.3974)$. The page $3$ with two incoming links is the first, and the page $1$ is close to it, because the page $3$ has only one link.
:::

% history

Iteration with powers of a matrix is a classical method for the greatest eigenvalue. Inverse
iteration is attributed to Wielandt, in 1944 (p. 628 of {cite}`Atkinson1989`), and so
is the rule for the eigenvalues in {prf:ref}`prop-deflation`(1) (Theorem 4.2, p. 91 of
{cite}`Saad2011`). Rutishauser published in 1958 an algorithm that exchanges the factors of LU
factorisations (p. 628 of {cite}`Atkinson1989`). The QR algorithm was found around 1960 by Francis
and by Kublanovskaya (p. 269 of {cite}`Hager1988`; p. 2 of
{cite}`BanksGarzaVargasSrivastava2025`). Later it was in a list of the ten most important
algorithms of the twentieth century (p. 2 of {cite}`BanksGarzaVargasSrivastava2025`).

The textbooks {cite}`Atkinson1989` (Theorem 9.6, p. 625) and {cite}`QuarteroniSaccoSaleri2000`
(Property 5.9, p. 202) state the convergence without shifts for real matrices, without proof.
Atkinson refers to Wilkinson's book of 1965 and to a paper of Parlett of 1968. For real symmetric tridiagonal matrices
Wilkinson proved in 1968 that the algorithm converges from every start if the shift is the
eigenvalue of the last block with two rows that is closer to the last diagonal entry (p. 3 of
{cite}`BanksGarzaVargasSrivastava2025`; Theorem 5.8, p. 214 of {cite}`Demmel1997`). For matrices
that are not Hermitian, strategies for the shifts with a proof of fast convergence were found only
recently, for diagonalisable matrices with a bound for the condition number of a basis of
eigenvectors {cite:p}`BanksGarzaVargasSrivastava2025`. The same paper describes the history of the
Rayleigh quotient iteration, which Ostrowski studied in the 1950s. Parlett showed in 1974 that it
converges in almost all cases if the matrix is normal (p. 10 of
{cite}`BanksGarzaVargasSrivastava2025`).

The use of two steps with conjugate shifts for real matrices is explained in p. 274 of
{cite}`Hager1988`. The methods of this page are in the textbooks (Chapters 7 and 8, pp. 330–363
and 405–418 of {cite}`GolubVanLoan1996`; Sections 4.4 and 5.3, pp. 153–169 and 211–216 of
{cite}`Demmel1997`; Sections 9.2 to 9.6, pp. 602–631 of {cite}`Atkinson1989`; Sections 6-4 to 6-7,
pp. 253–277 of {cite}`Hager1988`; Chapters 4 and 5, pp. 85–120 of {cite}`Saad2011`), and Sections
5.3 to 5.6, pp. 192–215 of {cite}`QuarteroniSaccoSaleri2000`. The proof of convergence through
subspaces follows the idea in Section 8.2, pp. 410–412 of {cite}`GolubVanLoan1996`. The theorem on
the eigenvalues of the matrix $G$ for the ranking of pages is attributed to Langville and Meyer in
p. 1 of {cite}`Elden2004`, and the absolute value of the second eigenvalue to Haveliwala and
Kamvar, all in 2003. The proofs in {cite:p}`Elden2004` and in the textbook (Section 12.2, pp.
150–153 of {cite}`Elden2007`) use an orthogonal transformation. There (Section 12.3, pp. 154–157
of {cite}`Elden2007`) one also finds details of the computation.

% formalisation-note

The links point to Tau Ceti (by the Tau Ceti contributors). The files `PowerIteration.lean` in the
directories `TauCeti/Analysis/Normed/Operator` and `TauCeti/Analysis/InnerProductSpace` contain
the convergence of the power method, in general and for maps with an orthonormal basis of
eigenvectors. The second directory also contains `InverseIteration.lean`, with a bound for one
step of inverse iteration, and `SubspaceIteration.lean`. The error of the Rayleigh quotient is in
the file `RayleighQuotient.lean` of its subdirectory `Spectral`. The QR algorithm with shifts and
its accumulated factors are in the file `QRIteration.lean` of the directory `Matrix/Eigenvalue` of
`TauCeti/LinearAlgebra`. Mathlib defines upper Hessenberg matrices in the directory
`Matrix/Hessenberg` of `Mathlib/LinearAlgebra`. The change of the characteristic polynomial in
{prf:ref}`prop-deflation`(1), and with it the theorem on the eigenvalues in the example, is in the
file `RankOne.lean` of the directory `Matrix/Charpoly` of `TauCeti/LinearAlgebra`. No declaration
was found in the two libraries for the convergence of the QR algorithm, the unitary reduction to
Hessenberg form and its uniqueness, or the cost of a step.
