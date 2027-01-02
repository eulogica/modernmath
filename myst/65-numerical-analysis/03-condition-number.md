(sec-condition-number)=
# Condition number

The condition number of an invertible matrix $A$ is the product $\kappa(A)=\|A\|\,\|A^{-1}\|$ of the norms of $A$ and of its inverse. It
bounds the factor by which relative errors in $A$ and $b$ can grow in the solution of the linear system $Ax=b$. For example, let

$$
A=\begin{pmatrix}1&1\\1&1+10^{-4}\end{pmatrix},\qquad A^{-1}=\begin{pmatrix}10^4+1&-10^4\\-10^4&10^4\end{pmatrix},
$$

and let

$$
b=\begin{pmatrix}2\\2+10^{-4}\end{pmatrix},\qquad b'=\begin{pmatrix}2\\2+2\cdot10^{-4}\end{pmatrix}.
$$

The solution of $Ax=b$ is $(1,1)$, and the solution of $Ay=b'$ is $(0,2)$. In the maximum norm the right side has changed by the relative
amount $10^{-4}/(2+10^{-4})$, about $5\cdot10^{-5}$, and the solution by the relative amount $1$. The greatest sums of the absolute values
of the entries of a row are $2+10^{-4}$ for $A$ and $2\cdot10^4+1$ for $A^{-1}$, so the condition number for this norm is
$(2+10^{-4})(2\cdot10^4+1)=40004.0001$, and a growth of the relative error by the factor $20001$ is no surprise.

The condition number belongs to the problem and not to a method for its solution. The error of a method is measured in a second way, by the
smallest change of $A$ and $b$ for which the computed vector is an exact solution. This is the backward error, and it can be computed from
the residual $b-Ay$.

This page contains the following statements.

* {prf:ref}`prop-comparison-of-matrix-norms`: comparison of the norms of a matrix.
* {prf:ref}`def-condition-number` and {prf:ref}`prop-properties-of-the-condition-number`: the condition number and its
  properties.
* {prf:ref}`thm-distance-to-the-singular-matrices`: the distance to the singular matrices.
* {prf:ref}`thm-perturbation-of-linear-systems`: the change of the solution of a linear system.
* {prf:ref}`thm-perturbation-of-the-inverse-matrix`: the change of the inverse.
* {prf:ref}`thm-error-and-residual`: the error and the residual.
* {prf:ref}`thm-normwise-backward-error` and {prf:ref}`thm-componentwise-backward-error`: the backward error for norms and for
  absolute values of the entries.
* {prf:ref}`def-skeel-condition-number` and {prf:ref}`thm-componentwise-perturbation`: Skeel's condition number, and
  perturbations that are small relative to each entry.
* {prf:ref}`def-standard-model-of-rounded-arithmetic` and {prf:ref}`lem-products-of-rounding-factors`: a model of rounded
  arithmetic, and the errors of products and inner products.
* {prf:ref}`ex-hilbert-matrix`: the Hilbert matrix.
* {prf:ref}`ex-condition-number-of-second-differences`: second differences, and a triangular matrix with determinant $1$.

**Conventions.** The scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $m,n\geq1$. The space of matrices over
$\mathbb{F}$ with $m$ rows and $n$ columns is $M_{m,n}(\mathbb{F})$, and $M_n(\mathbb{F})=M_{n,n}(\mathbb{F})$. If $\mathbb{F}^n$ and
$\mathbb{F}^m$ have norms, a matrix $A\in M_{m,n}(\mathbb{F})$ has its operator norm
$\|A\|=\max\{\|Ax\|:\|x\|\leq1\}$ ({prf:ref}`def-operator-norm`). For a row $g\in M_{1,n}(\mathbb{F})$ this is the norm of the
linear functional $x\mapsto gx$. We write $\|x\|_p$ for the norms of $\ell^p$ and $\|A\|_p=\|A\|_{p\to p}$
({prf:ref}`def-matrix-lp-norms`). So $\|A\|_1$ is the greatest sum of absolute values in a column, and $\|A\|_\infty$ is the
greatest sum of absolute values in a row ({prf:ref}`thm-matrix-column-row-norms`). Also $\|A\|_2$ is the greatest singular value
$s_1(A)$, and $\|A\|_F=(\sum_{i,j}|a_{ij}|^2)^{1/2}$ is the Frobenius norm ([](#sec-singular-value-decomposition)). The unit matrix
is $1_n$, and $e_1,\dots,e_n$ are its columns. For a matrix or vector $A$ we write $|A|$ for the matrix of the absolute values of its
entries, and $A\leq B$ for real matrices means that $a_{ij}\leq b_{ij}$ for all $i$ and $j$. Then $|AB|\leq|A||B|$.

:::{prf:proposition} Comparison of matrix norms
:label: prop-comparison-of-matrix-norms

Let $A\in M_{m,n}(\mathbb{F})$ have the rank $r$.

1. $\|A\|_2^2\leq\|A\|_1\|A\|_\infty$.
1. $\|A\|_2\leq\|A\|_F\leq\sqrt r\,\|A\|_2$.
1. $n^{-1/2}\|A\|_\infty\leq\|A\|_2\leq m^{1/2}\|A\|_\infty$ and $m^{-1/2}\|A\|_1\leq\|A\|_2\leq n^{1/2}\|A\|_1$.
1. If $B\in M_{m,n}(\mathbb{R})$ and $|A|\leq B$, then $\|A\|\leq\|B\|$ for each of the norms $\|\cdot\|_1$, $\|\cdot\|_2$,
   $\|\cdot\|_\infty$, and $\|\cdot\|_F$. For $\|\cdot\|_1$, $\|\cdot\|_\infty$, and $\|\cdot\|_F$ we have $\|\,|A|\,\|=\|A\|$, and
   $\|\,|A|\,\|_2\leq\sqrt r\,\|A\|_2$.
:::

:::{prf:proof}
(1) The number $\|A\|_2^2=s_1(A)^2$ is an eigenvalue of $A^*A$. Let $A^*Ax=s_1(A)^2x$ with $x\neq0$. Then
$s_1(A)^2\|x\|_1=\|A^*Ax\|_1\leq\|A^*\|_1\|A\|_1\|x\|_1$, and $\|A^*\|_1=\|A\|_\infty$ by the formulas for the two norms.

(2) By {prf:ref}`prop-singular-vectors-and-norms`, $\|A\|_F^2$ is the sum of the squares of the singular values. At most $r$ of them
are not zero, and the greatest is $\|A\|_2$.

(3) We have $\|x\|_\infty\leq\|x\|_2\leq\sqrt n\,\|x\|_\infty$ for $x\in\mathbb{F}^n$. Therefore
$\|Ax\|_2\leq\sqrt m\,\|Ax\|_\infty\leq\sqrt m\,\|A\|_\infty\|x\|_\infty\leq\sqrt m\,\|A\|_\infty\|x\|_2$ and
$\|Ax\|_\infty\leq\|Ax\|_2\leq\|A\|_2\|x\|_2\leq\sqrt n\,\|A\|_2\|x\|_\infty$. This proves the first part. The second part is the first
part for $A^*$, which has $n$ rows, because $\|A^*\|_\infty=\|A\|_1$ and $\|A^*\|_2=\|A\|_2$.

(4) For the norms $\|\cdot\|_1$, $\|\cdot\|_\infty$, and $\|\cdot\|_F$ this is clear from the formulas. We have $|Ax|\leq|A||x|\leq B|x|$,
so $\|Ax\|_2\leq\|B|x|\,\|_2\leq\|B\|_2\|x\|_2$. Finally, $\|\,|A|\,\|_2\leq\|\,|A|\,\|_F=\|A\|_F\leq\sqrt r\,\|A\|_2$ by (2).
:::

:::{prf:definition} Condition number
:label: def-condition-number

Let $\mathbb{F}^n$ have a norm, and let $A\in M_n(\mathbb{F})$ be invertible. The *condition number* of $A$ for this norm is

$$
\kappa(A)=\|A\|\,\|A^{-1}\| .
$$

For the norm $\|\cdot\|_p$ we write $\kappa_p(A)=\|A\|_p\|A^{-1}\|_p$.
:::

A matrix with a large condition number is called *ill-conditioned*, and one with a small condition number *well-conditioned*.
This is not a definition, since what is large depends on the precision of the data.

:::{prf:proposition} Properties of the condition number
:label: prop-properties-of-the-condition-number

Let $\mathbb{F}^n$ have a norm, and let $A,B\in M_n(\mathbb{F})$ be invertible.

1. $\kappa(A)\geq1$, $\kappa(A^{-1})=\kappa(A)$, $\kappa(cA)=\kappa(A)$ for $c\in\mathbb{F}\setminus\{0\}$, and
   $\kappa(AB)\leq\kappa(A)\kappa(B)$.
1. We have

   $$
   \kappa(A)=\frac{\max\{\|Ax\|:\|x\|=1\}}{\min\{\|Ax\|:\|x\|=1\}} .
   $$

   So $\kappa(A)\geq|\lambda|/|\mu|$ for all eigenvalues $\lambda,\mu\in\mathbb{F}$ of $A$.
1. For the Euclidean norm, $\kappa_2(A)=s_1(A)/s_n(A)$ and $\kappa_2(A^*A)=\kappa_2(A)^2$. If $U$ and $V$ are unitary, then
   $\kappa_2(UAV)=\kappa_2(A)$. We have $\kappa_2(A)=1$ if and only if $A=cU$ with $c>0$ and a unitary matrix $U$. If $A$ is normal,
   $\kappa_2(A)$ is the quotient of the greatest and the least absolute value of a complex eigenvalue of $A$.
1. $n^{-1}\kappa_2(A)\leq\kappa_p(A)\leq n\,\kappa_2(A)$ for $p=1$ and for $p=\infty$.
:::

:::{prf:proof}
(1) $1=\|1_n\|=\|AA^{-1}\|\leq\kappa(A)$. The next two equalities are clear, and $\|AB\|\,\|B^{-1}A^{-1}\|\leq
\|A\|\,\|B\|\,\|B^{-1}\|\,\|A^{-1}\|$.

(2) With $y=Ax$ we get $\|A^{-1}\|=\max_{y\neq0}\|A^{-1}y\|/\|y\|=\max_{x\neq0}\|x\|/\|Ax\|$, and this is the reciprocal of the minimum of
$\|Ax\|$ for $\|x\|=1$. If $x$ is an eigenvector of norm $1$ for the eigenvalue $\lambda$, then $\|Ax\|=|\lambda|$. So $|\lambda|$ is at
most the maximum, and $|\mu|$ is at least the minimum.

(3) The first formula holds since $\|A\|_2=s_1(A)$ and $\|A^{-1}\|_2=1/s_n(A)$ ({prf:ref}`prop-singular-vectors-and-norms`). The
singular values of the matrix $A^*A$, which is positive definite, are its eigenvalues $s_i(A)^2$. Multiplication by unitary matrices does
not change singular values. If all singular values are equal to $c$, a singular value decomposition $A=Q(c\,1_n)V^*$ gives $A=cQV^*$, and the converse
is clear. If $A$ is normal, $A=V\operatorname{diag}(\lambda_1,\dots,\lambda_n)V^*$ with a complex unitary matrix $V$
({prf:ref}`thm-schur-triangular-form`), and the eigenvalues of $A^*A$ are the numbers $|\lambda_i|^2$.

(4) By {prf:ref}`prop-comparison-of-matrix-norms`(3) with $m=n$, each of the quotients $\|A\|_p/\|A\|_2$ and
$\|A^{-1}\|_p/\|A^{-1}\|_2$ is between $n^{-1/2}$ and $n^{1/2}$.
:::

The determinant says little about the condition number. The matrix $\frac1{10}1_n$ has the determinant $10^{-n}$ and the condition number
$1$, and {prf:ref}`ex-condition-number-of-second-differences`(2) contains matrices with determinant $1$ and large condition numbers. The
right measure for the distance to the matrices that are not invertible is the following.

:::{prf:theorem} Distance to the singular matrices
:label: thm-distance-to-the-singular-matrices

Let $\mathbb{F}^n$ have a norm, and let $A\in M_n(\mathbb{F})$ be invertible. Then

$$
\min\{\|E\|:E\in M_n(\mathbb{F}),\ A+E\text{ is not invertible}\}=\frac1{\|A^{-1}\|},
$$

and the minimum is attained by a matrix $E$ of rank $1$. So the least relative change $\|E\|/\|A\|$ that makes $A$ singular is
$1/\kappa(A)$.
:::

:::{prf:proof}
If $\|E\|<1/\|A^{-1}\|$, then $A+E$ is invertible by {prf:ref}`prop-neumann-series`. Choose $w$ with $\|w\|=1$ and
$\|A^{-1}w\|=\|A^{-1}\|$, and let $x=A^{-1}w$. By {prf:ref}`cor-norming-functionals` there is a row $g$ with $\|g\|=1$ and
$gx=\|x\|$. Let $E=-\|x\|^{-1}wg$. Then $(A+E)x=w-w=0$, so $A+E$ is not invertible. For every $z$ we have
$\|Ez\|=\|x\|^{-1}|gz|\,\|w\|\leq\|x\|^{-1}\|z\|$, so $\|E\|\leq1/\|A^{-1}\|$, and equality holds by the first part.
:::

For the Euclidean norm and for the Frobenius norm the minimum is $s_n(A)$, and this is the case of rank $n-1$ of
{prf:ref}`thm-best-approximation-by-matrices-of-rank-k`.

:::{prf:theorem} Perturbation of a linear system
:label: thm-perturbation-of-linear-systems

Let $\mathbb{F}^n$ have a norm, let $A\in M_n(\mathbb{F})$ be invertible, and let $Ax=b$. Let $E\in M_n(\mathbb{F})$ with
$\|A^{-1}\|\,\|E\|<1$, and let $f\in\mathbb{F}^n$.

1. The matrix $A+E$ is invertible, and the solution $y$ of $(A+E)y=b+f$ satisfies

   $$
   \|y-x\|\leq\frac{\|A^{-1}\|}{1-\|A^{-1}\|\,\|E\|}\bigl(\|f\|+\|E\|\,\|x\|\bigr).
   $$

1. If $b\neq0$, then

   $$
   \frac{\|y-x\|}{\|x\|}\leq\frac{\kappa(A)}{1-\kappa(A)\|E\|/\|A\|}\left(\frac{\|E\|}{\|A\|}+\frac{\|f\|}{\|b\|}\right).
   $$

   In particular, if $\|E\|\leq\varepsilon\|A\|$ and $\|f\|\leq\varepsilon\|b\|$ with $\varepsilon\kappa(A)<1$, then
   $\|y-x\|/\|x\|\leq2\varepsilon\kappa(A)/(1-\varepsilon\kappa(A))$.
1. Let $b\neq0$, and for $0<\varepsilon<1/\kappa(A)$ let $\delta(\varepsilon)$ be the supremum of $\|y-x\|/\|x\|$ over all $E$ and $f$
   with $\|E\|\leq\varepsilon\|A\|$ and $\|f\|\leq\varepsilon\|b\|$. Then

   $$
   \lim_{\varepsilon\to0}\frac{\delta(\varepsilon)}\varepsilon=\kappa(A)+\frac{\|A^{-1}\|\,\|b\|}{\|x\|},
   $$

   and this number is between $\kappa(A)$ and $2\kappa(A)$.
:::

:::{prf:proof}
(1) The matrix $A+E$ is invertible by {prf:ref}`prop-neumann-series`. From $(A+E)y=b+f$ and $Ax=b$ we get
$A(y-x)=f-Ey=f-Ex-E(y-x)$. So $\|y-x\|\leq\|A^{-1}\|\bigl(\|f\|+\|E\|\,\|x\|+\|E\|\,\|y-x\|\bigr)$, and this can be solved for $\|y-x\|$.

(2) We have $x\neq0$ and $\|b\|\leq\|A\|\,\|x\|$. So $\|f\|/\|x\|\leq\|A\|\,\|f\|/\|b\|$, and (2) follows from (1).

(3) By (1), $\delta(\varepsilon)/\varepsilon\leq\|A^{-1}\|(1-\varepsilon\kappa(A))^{-1}\bigl(\|b\|/\|x\|+\|A\|\bigr)$. Conversely, let
$\|w\|=1$ and $\|A^{-1}w\|=\|A^{-1}\|$, and let $g$ be a row with $\|g\|=1$ and $gx=\|x\|$. Put $f=\varepsilon\|b\|w$ and
$E=-\varepsilon\|A\|wg$. Then $\|E\|=\varepsilon\|A\|$ and $(A+E)(y-x)=f-Ex=\varepsilon\bigl(\|b\|+\|A\|\,\|x\|\bigr)w$. As
$\varepsilon\to0$, the matrix $(A+E)^{-1}$ converges to $A^{-1}$, by (1) for the systems with the right sides $e_1,\dots,e_n$. So
$\|y-x\|/(\varepsilon\|x\|)$ converges to $\|A^{-1}\|\bigl(\|b\|/\|x\|+\|A\|\bigr)$. This is the limit in the statement, and it is at
most $2\kappa(A)$ since $\|b\|\leq\|A\|\,\|x\|$.
:::

:::{prf:theorem} Perturbation of the inverse
:label: thm-perturbation-of-the-inverse-matrix

Let $\mathbb{F}^n$ have a norm, and let $A\in M_n(\mathbb{F})$ be invertible.

1. If $E\in M_n(\mathbb{F})$ and $\|A^{-1}E\|<1$, then $A+E$ is invertible, and

   $$
   \frac{\|(A+E)^{-1}-A^{-1}\|}{\|A^{-1}\|}\leq\frac{\|A^{-1}E\|}{1-\|A^{-1}E\|} .
   $$

   If $\|E\|\leq\varepsilon\|A\|$ with $\varepsilon\kappa(A)<1$, the right side is at most
   $\varepsilon\kappa(A)/(1-\varepsilon\kappa(A))$.
1. We have

   $$
   \lim_{\varepsilon\to0}\ \sup_{\|E\|\leq\varepsilon\|A\|}\frac{\|(A+E)^{-1}-A^{-1}\|}{\varepsilon\|A^{-1}\|}=\kappa(A).
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`prop-neumann-series` the matrix $1_n+A^{-1}E$ is invertible, and its inverse has norm at most
$(1-\|A^{-1}E\|)^{-1}$. So $A+E=A(1_n+A^{-1}E)$ is invertible with $\|(A+E)^{-1}\|\leq\|A^{-1}\|/(1-\|A^{-1}E\|)$. The first inequality
follows from

$$
(A+E)^{-1}-A^{-1}=-A^{-1}E(A+E)^{-1}.
$$

The second one holds since $\|A^{-1}E\|\leq\varepsilon\kappa(A)<1$ and since $t/(1-t)$ is increasing for $0\leq t<1$.

(2) By (1) the upper limit is at most $\kappa(A)$. If we use the last formula twice, we get

$$
(A+E)^{-1}-A^{-1}=-A^{-1}EA^{-1}+A^{-1}EA^{-1}E(A+E)^{-1}.
$$

For $\|E\|\leq\varepsilon\|A\|$ the norm of the last term is at most a constant times $\varepsilon^2$, if $\varepsilon\leq1/(2\kappa(A))$.
Let $\|w\|=1$ and $\|A^{-1}w\|=\|A^{-1}\|$, let $g$ be a row with $\|g\|=1$ and $gA^{-1}w=\|A^{-1}w\|$, and let $E=\varepsilon\|A\|wg$. Then
$\|E\|\leq\varepsilon\|A\|$ and $A^{-1}EA^{-1}w=\varepsilon\|A\|\,\|A^{-1}\|A^{-1}w$, so
$\|A^{-1}EA^{-1}\|\geq\varepsilon\kappa(A)\|A^{-1}\|$. So the lower limit is at least $\kappa(A)$.
:::

:::{prf:theorem} Error and residual
:label: thm-error-and-residual

Let $\mathbb{F}^n$ have a norm, let $A\in M_n(\mathbb{F})$, and let $Ax=b$. For $y\in\mathbb{F}^n$ let $r=b-Ay$ be the *residual* of
$y$.

1. If $A$ is invertible and $b\neq0$, then

   $$
   \frac1{\kappa(A)}\,\frac{\|r\|}{\|b\|}\leq\frac{\|x-y\|}{\|x\|}\leq\kappa(A)\,\frac{\|r\|}{\|b\|} .
   $$

1. If $C\in M_n(\mathbb{F})$ and $\|1_n-CA\|<1$, then $A$ is invertible and

   $$
   \|x-y\|\leq\frac{\|Cr\|}{1-\|1_n-CA\|} .
   $$
:::

:::{prf:proof}
We have $r=A(x-y)$.

(1) Here $x\neq0$. From $\|x-y\|\leq\|A^{-1}\|\,\|r\|$ and $\|b\|\leq\|A\|\,\|x\|$ we get the upper bound, and from
$\|r\|\leq\|A\|\,\|x-y\|$ and $\|x\|\leq\|A^{-1}\|\,\|b\|$ we get the lower bound.

(2) By {prf:ref}`prop-neumann-series` the matrix $CA=1_n-(1_n-CA)$ is invertible, so $A$ is invertible. Since
$x-y=(1_n-CA)(x-y)+Cr$, we get $\|x-y\|\leq\|1_n-CA\|\,\|x-y\|+\|Cr\|$.
:::

In part (2) the matrix $C$ is an approximate inverse, and the bound contains only known quantities. So the calculation proves both that the
system has exactly one solution and how far $y$ is from it.

(sec-backward-error)=
## Backward error

Let $y$ be a vector that some method has produced for the system $Ax=b$. Its *backward error* is the least $\varepsilon$ such that $y$
is an exact solution of a system whose matrix and right side differ from $A$ and $b$ by a relative amount of at most $\varepsilon$. If the
backward error is not greater than the uncertainty of the data, no better solution can be asked for. By
{prf:ref}`thm-perturbation-of-linear-systems`(2) the relative error is then at most of the order of $2\varepsilon\kappa(A)$. The next
two theorems compute the backward error for two ways to measure the change of the data. The matrices need not be square.

:::{prf:theorem} Backward error for norms
:label: thm-normwise-backward-error

Let $\mathbb{F}^m$ and $\mathbb{F}^n$ have norms, let $A\in M_{m,n}(\mathbb{F})$, $b\in\mathbb{F}^m$, and $y\in\mathbb{F}^n$, and let
$\alpha,\beta\geq0$ with $\alpha\|y\|+\beta>0$. The least number $\varepsilon\geq0$ for which there are $E\in M_{m,n}(\mathbb{F})$ and
$f\in\mathbb{F}^m$ with

$$
(A+E)y=b+f,\qquad\|E\|\leq\varepsilon\alpha,\qquad\|f\|\leq\varepsilon\beta
$$

is $\|b-Ay\|/(\alpha\|y\|+\beta)$. In particular, if $A\neq0$ and $b\neq0$, the least $\varepsilon$ for the bounds
$\|E\|\leq\varepsilon\|A\|$ and $\|f\|\leq\varepsilon\|b\|$ is $\|b-Ay\|/(\|A\|\,\|y\|+\|b\|)$.
:::

:::{prf:proof}
Let $r=b-Ay$ and $d=\alpha\|y\|+\beta$. If $(A+E)y=b+f$, then $r=Ey-f$. So $\|r\|\leq\|E\|\,\|y\|+\|f\|\leq\varepsilon d$ for every
admissible $\varepsilon$. Conversely, let $\varepsilon=\|r\|/d$ and $f=-(\beta/d)r$. If $y=0$, let $E=0$. If $y\neq0$, let $g$ be a row
with $\|g\|=1$ and $gy=\|y\|$, and let $E=(\alpha/d)rg$. Then $Ey-f=\bigl((\alpha\|y\|+\beta)/d\bigr)r=r$, and
$\|E\|\leq\alpha\|r\|/d=\varepsilon\alpha$ and $\|f\|=\varepsilon\beta$.
:::

:::{prf:theorem} Backward error for the entries
:label: thm-componentwise-backward-error

Let $A\in M_{m,n}(\mathbb{F})$, $b\in\mathbb{F}^m$, and $y\in\mathbb{F}^n$. Let $H\in M_{m,n}(\mathbb{R})$ and $h\in\mathbb{R}^m$ have
nonnegative entries, and let $r=b-Ay$ and $d=H|y|+h$. There are $\varepsilon\geq0$, $E\in M_{m,n}(\mathbb{F})$, and $f\in\mathbb{F}^m$ with

$$
(A+E)y=b+f,\qquad|E|\leq\varepsilon H,\qquad|f|\leq\varepsilon h
$$

if and only if $r_i=0$ for every $i$ with $d_i=0$. In this case the least such $\varepsilon$ is the maximum of the numbers $|r_i|/d_i$ with
$d_i\neq0$, or $0$ if $d=0$.
:::

:::{prf:proof}
If such $E$ and $f$ exist, then $r=Ey-f$ and $|r|\leq|E||y|+|f|\leq\varepsilon d$. So $r_i=0$ if $d_i=0$, and $\varepsilon\geq|r_i|/d_i$
otherwise. Conversely, suppose that $r_i=0$ whenever $d_i=0$. Let $\theta_i=r_i/d_i$ if $d_i\neq0$ and $\theta_i=0$ otherwise, and let
$\varepsilon=\max_i|\theta_i|$. For each $j$ choose $\sigma_j\in\mathbb{F}$ with $|\sigma_j|=1$ and $\sigma_jy_j=|y_j|$. Let
$E=(\theta_iH_{ij}\sigma_j)_{i,j}$ and $f=(-\theta_ih_i)_i$. Then $|E|\leq\varepsilon H$ and $|f|\leq\varepsilon h$, and
$(Ey-f)_i=\theta_i\bigl(\sum_jH_{ij}|y_j|+h_i\bigr)=\theta_id_i=r_i$ for all $i$. So $(A+E)y=b+f$.
:::

For $H=|A|$ and $h=|b|$ the allowed change of each entry is relative to the entry, and entries that are $0$ are not changed. So a small
backward error of this kind says more than a small backward error for norms. It is not changed if the equations are multiplied by non-zero
numbers. The condition number that fits it is the following.

:::{prf:definition} Skeel's condition number
:label: def-skeel-condition-number

Let $A\in M_n(\mathbb{F})$ be invertible, and let $x\in\mathbb{F}^n$ with $x\neq0$. *Skeel's condition numbers* are

$$
\operatorname{cond}(A,x)=\frac{\bigl\||A^{-1}||A||x|\bigr\|_\infty}{\|x\|_\infty}\qquad\text{and}\qquad
\operatorname{cond}(A)=\bigl\||A^{-1}||A|\bigr\|_\infty .
$$
:::

:::{prf:theorem} Perturbations relative to the entries
:label: thm-componentwise-perturbation

Let $A\in M_n(\mathbb{F})$ be invertible, and let $x\in\mathbb{F}^n$ with $x\neq0$.

1. $\operatorname{cond}(A,x)\leq\operatorname{cond}(A)\leq\kappa_\infty(A)$ and $\operatorname{cond}(A)\geq1$. If $D$ is an invertible
   diagonal matrix, then $\operatorname{cond}(DA,x)=\operatorname{cond}(A,x)$ and $\operatorname{cond}(DA)=\operatorname{cond}(A)$.
1. $\operatorname{cond}(A)$ is the minimum of the numbers $\kappa_\infty(DA)$ for all invertible diagonal matrices $D$.
1. Let $Ax=b$ and $(A+E)y=b+f$ with $|E|\leq\varepsilon H$ and $|f|\leq\varepsilon h$, where $\varepsilon\geq0$ and $H$ and $h$ have
   nonnegative entries. If $\varepsilon\,\bigl\||A^{-1}|H\bigr\|_\infty<1$, then $A+E$ is invertible, and

   $$
   \|y-x\|_\infty\leq\frac{\varepsilon}{1-\varepsilon\,\bigl\||A^{-1}|H\bigr\|_\infty}\,\bigl\||A^{-1}|(H|x|+h)\bigr\|_\infty .
   $$

   For $H=|A|$ and $h=|b|$ and $\varepsilon\operatorname{cond}(A)<1$ this gives
   $\|y-x\|_\infty/\|x\|_\infty\leq2\varepsilon\operatorname{cond}(A,x)/(1-\varepsilon\operatorname{cond}(A))$.
:::

:::{prf:proof}
Let $e$ be the column with all entries $1$. By {prf:ref}`thm-matrix-column-row-norms`, $\|M\|_\infty=\||M|e\|_\infty$ for every matrix
$M$.

(1) Since $|x|\leq\|x\|_\infty e$, we have $|A^{-1}||A||x|\leq\|x\|_\infty|A^{-1}||A|e$. So

$$
\operatorname{cond}(A,x)\leq\operatorname{cond}(A)\leq\bigl\||A^{-1}|\bigr\|_\infty\bigl\||A|\bigr\|_\infty=\kappa_\infty(A) .
$$

From $1_n=|A^{-1}A|\leq|A^{-1}||A|$ we get
$\operatorname{cond}(A)\geq1$. If $D$ is diagonal and invertible, then $|(DA)^{-1}||DA|=|A^{-1}||D|^{-1}|D||A|=|A^{-1}||A|$.

(2) By (1), $\operatorname{cond}(A)=\operatorname{cond}(DA)\leq\kappa_\infty(DA)$ for all $D$. The entries of $|A|e$ are positive because no
row of $A$ is zero. Let $D$ be the diagonal matrix whose diagonal entries are the reciprocals of the entries of $|A|e$. Then $|DA|e=e$, so $\|DA\|_\infty=1$, and
$\kappa_\infty(DA)=\|A^{-1}D^{-1}\|_\infty=\bigl\||A^{-1}|D^{-1}e\bigr\|_\infty=\bigl\||A^{-1}||A|e\bigr\|_\infty=\operatorname{cond}(A)$.

(3) Since $|A^{-1}E|\leq\varepsilon|A^{-1}|H$, we have $\|A^{-1}E\|_\infty\leq\varepsilon\||A^{-1}|H\|_\infty<1$, and $A+E=A(1_n+A^{-1}E)$
is invertible by {prf:ref}`prop-neumann-series`. From $(A+E)y=b+f$ and $Ax=b$ we get $A(y-x)=f-Ey=f-Ex-E(y-x)$, and therefore
$y-x=A^{-1}\bigl(f-Ex-E(y-x)\bigr)$. So

$$
|y-x|\leq\varepsilon|A^{-1}|(H|x|+h)+\varepsilon|A^{-1}|H|y-x| ,
$$

and the first claim follows if we take the maximum norm. If $H=|A|$ and $h=|b|$, then $h=|Ax|\leq|A||x|$, so
$|A^{-1}|(H|x|+h)\leq2|A^{-1}||A||x|$.
:::

For example, $A=\operatorname{diag}(1,10^{-6})$ has $\kappa_\infty(A)=10^6$ and $\operatorname{cond}(A)=1$. The solution of a diagonal
system is sensitive to small absolute changes of the matrix, but not to small relative changes of its entries.

(sec-rounded-arithmetic)=
## Rounded arithmetic

A computer stores a real number with a fixed number of digits. If the digits are binary and there are $53$ of them, as in the double
precision of the usual standard, each rounding to the nearest number of this kind changes a number by a relative amount of at most
$2^{-53}$, as long as the number is neither too large nor too small for the format. For the analysis of algorithms only this property is
needed. In the following definition $u$ is this greatest relative error of one operation.

:::{prf:definition} Standard model of rounded arithmetic
:label: def-standard-model-of-rounded-arithmetic

Let $0<u<1$. A computation with real numbers is *carried out in the standard model with the unit roundoff $u$* if it consists of
finitely many additions, subtractions, multiplications, divisions, and square roots, and if the result $z$ of each of these operations
with the numbers that have been computed before is replaced by a number $z(1+\delta)$ with $|\delta|\leq u$. The number $\delta$ may be
different for each operation, and it is assumed that no division by $0$ and no square root of a negative number occurs. For $k\in\mathbb{N}$ with $ku<1$ let

$$
\gamma_k=\frac{ku}{1-ku} .
$$
:::

The results of such a computation are not determined by the data, and the theorems hold for all possible results. They are called
*computed* values, and written with a hat. Changes of sign are exact.

:::{prf:lemma} Products of rounding factors
:label: lem-products-of-rounding-factors

Let $0<u<1$ and $j,k\in\mathbb{N}$.

1. If $|\delta_i|\leq u$ and $\rho_i\in\{1,-1\}$ for $1\leq i\leq k$, and $ku<1$, then
   $\prod_{i=1}^k(1+\delta_i)^{\rho_i}=1+\theta$ with $|\theta|\leq\gamma_k$.
1. If $(j+k)u<1$, then $\gamma_j+\gamma_k+\gamma_j\gamma_k\leq\gamma_{j+k}$. If $j\geq1$ and $jku<1$, then $j\gamma_k\leq\gamma_{jk}$.
1. Let $x,y\in\mathbb{R}^n$ and $nu<1$. If $\sum_ix_iy_i$ is computed in the standard model, with the additions in any order, the
   computed value is $\sum_ix_iy_i(1+\theta_i)$ with $|\theta_i|\leq\gamma_n$. So its error is at most $\gamma_n\sum_i|x_i||y_i|$.
:::

:::{prf:proof}
(1) Each factor is at least $1-u$ and at most $(1-u)^{-1}$, because $(1+u)^{-1}\geq1-u$ and $1+u\leq(1-u)^{-1}$. By Bernoulli's inequality
$(1-u)^k\geq1-ku$. So the product is at least $1-ku\geq1-\gamma_k$ and at most $(1-ku)^{-1}=1+\gamma_k$.

(2) We have $1+\gamma_k=(1-ku)^{-1}$, and $(1-ju)(1-ku)\geq1-(j+k)u$. So $(1+\gamma_j)(1+\gamma_k)\leq1+\gamma_{j+k}$. For $j\geq1$ we have
$1-ku\geq1-jku$, and so $j\gamma_k=jku/(1-ku)\leq\gamma_{jk}$.

(3) The product $x_iy_i$ gets a factor $1+\delta$ when it is computed. The sum of $n$ numbers needs $n-1$ additions, and each of them that
involves the term with the index $i$, or a partial sum with this term, gives one more factor of this kind. So the term gets at most $n$
factors, and (1) applies. If there are fewer factors, we add factors $1$.
:::

A method for linear systems is called *backward stable* if the backward error of the computed solution is at most of the order of the
unit roundoff, with a factor that depends only moderately on $n$. Then the relative error of the computed solution is at most of the order
of $\kappa(A)u$. So for $\kappa(A)=10^k$ one has to expect the loss of about $k$ decimal digits. Error bounds of this kind for Gaussian
elimination are on the page on the LU factorisation ([](#sec-lu-factorisation)).

(sec-condition-number-examples)=
## Examples

:::{prf:example} Hilbert matrix
:label: ex-hilbert-matrix

The *Hilbert matrix* $H_n=\bigl(1/(i+j-1)\bigr)_{i,j=1}^n$ is the matrix of the inner products $\int_0^1t^{i-1}t^{j-1}\,dt$. So
$x^{\mathsf T}H_nx=\int_0^1p(t)^2\,dt$ for $x\in\mathbb{R}^n$ and $p(t)=\sum_ix_it^{i-1}$, and $H_n$ is positive definite. For $k\geq0$ let

$$
p_k(t)=\frac1{k!}\,\frac{d^k}{dt^k}(t^2-t)^k=\sum_{j=0}^k(-1)^{k-j}\binom kj\binom{k+j}jt^j .
$$

The second formula follows from the binomial theorem for $(t^2-t)^k=\sum_j\binom kj(-1)^{k-j}t^{k+j}$. If $q$ is a polynomial, $k$
integrations by parts give

$$
\int_0^1q(t)p_k(t)\,dt=\frac1{k!}\int_0^1q^{(k)}(t)(t-t^2)^k\,dt ,
$$

because $(t^2-t)^k$ has zeros of order $k$ at $0$ and $1$. This is $0$ if $\deg q<k$. For $q=p_k$ we have $p_k^{(k)}=(2k)!/k!$, and
$\int_0^1(t-t^2)^k\,dt=(k!)^2/(2k+1)!$, by $k$ integrations by parts again. So $\int_0^1p_k^2=1/(2k+1)$.

1. *The inverse.* Let $C$ be the matrix whose rows contain the coefficients of $p_0,\dots,p_{n-1}$. The entries of $CH_nC^{\mathsf T}$ are
   the integrals $\int_0^1p_ip_j$ for $0\leq i,j<n$. So $CH_nC^{\mathsf T}=\operatorname{diag}(1,\frac13,\dots,\frac1{2n-1})$, and
   $H_n^{-1}=C^{\mathsf T}\operatorname{diag}(1,3,\dots,2n-1)C$ has integral entries. For example,

   $$
   H_3=\begin{pmatrix}1&\frac12&\frac13\\[2pt]\frac12&\frac13&\frac14\\[2pt]\frac13&\frac14&\frac15\end{pmatrix},\qquad
   H_3^{-1}=\begin{pmatrix}9&-36&30\\-36&192&-180\\30&-180&180\end{pmatrix},
   $$

   and $\kappa_\infty(H_3)=\frac{11}6\cdot408=748$.
1. *Exponential growth.* Let $x$ be the vector of the coefficients of $p_{n-1}$. Its last entry is $\binom{2n-2}{n-1}$, so
   $x^{\mathsf T}H_nx/x^{\mathsf T}x\leq\frac1{2n-1}\binom{2n-2}{n-1}^{-2}$, and this is an upper bound for the least eigenvalue of $H_n$. The greatest eigenvalue
   is at least $e_1^{\mathsf T}H_ne_1=1$. Since $\binom{2k}k\geq4^k/(2\sqrt k)$ for $k\geq1$, we get

   $$
   \kappa_2(H_n)\geq(2n-1)\binom{2n-2}{n-1}^2\geq\tfrac12\,16^{\,n-1}\qquad(n\geq2).
   $$

   The inequality for the binomial coefficient holds by induction: it is an equality for $k=1$, and
   $\binom{2k+2}{k+1}/\binom{2k}k=4\cdot\frac{2k+1}{2k+2}\geq4\sqrt{\frac k{k+1}}$, because $(2k+1)^2\geq4k(k+1)$.
1. *Values.* The condition numbers are still greater than this bound. Rounded to four digits, they are

   $$
   \begin{array}{c|ccccc}
   n&2&3&4&5&6\\\hline
   \kappa_2(H_n)&19.28&524.1&1.551\cdot10^4&4.766\cdot10^5&1.495\cdot10^7
   \end{array}
   $$
:::

With the Legendre polynomials $P_k$ of {prf:ref}`thm-legendre-polynomials`, the polynomials of this example are $p_k(t)=P_k(2t-1)$.

:::{prf:example} Second differences and a triangular matrix
:label: ex-condition-number-of-second-differences

1. Let $L_n$ be the matrix with the entries $2$ on the diagonal, $-1$ directly above and below it, and $0$ elsewhere. It belongs to the
   approximation of $-v''$ by second differences. Let $\varphi_k=k\pi/(n+1)$ for $1\leq k\leq n$, and let $v_k$ be the vector with the entries
   $\sin(i\varphi_k)$, $1\leq i\leq n$. Since $\sin(0)=\sin((n+1)\varphi_k)=0$ and
   $\sin((i-1)\varphi)+\sin((i+1)\varphi)=2\cos\varphi\sin(i\varphi)$, we have $L_nv_k=(2-2\cos\varphi_k)v_k$. So the eigenvalues of $L_n$ are
   the $n$ different numbers $2-2\cos\varphi_k=4\sin^2(\varphi_k/2)$. The least is $4\sin^2\frac\pi{2(n+1)}$ and the greatest is
   $4\sin^2\frac{n\pi}{2(n+1)}=4\cos^2\frac\pi{2(n+1)}$. By {prf:ref}`prop-properties-of-the-condition-number`(3),

   $$
   \kappa_2(L_n)=\cot^2\frac\pi{2(n+1)},\qquad\lim_{n\to\infty}\frac{\kappa_2(L_n)}{n^2}=\frac4{\pi^2} .
   $$

   For $n=99$ this is about $4052$. The growth is much slower than for the Hilbert matrix.
1. Let $T_n$ be the upper triangular matrix with the entries $1$ on the diagonal and $-1$ above it. Then $\det T_n=1$. Its inverse has
   the entries $1$ on the diagonal and $2^{j-i-1}$ at $(i,j)$ for $i<j$. In fact, if $S$ is this matrix, the entry of $T_nS$ at $(i,j)$
   for $i<j$ is $2^{j-i-1}-\sum_{k=i+1}^{j-1}2^{j-k-1}-1=0$. The first rows have the greatest sums of absolute values, so
   $\|T_n\|_\infty=n$, $\|T_n^{-1}\|_\infty=1+1+2+\dots+2^{n-2}=2^{n-1}$ for $n\geq2$, and $\kappa_\infty(T_n)=n2^{n-1}$. So the matrix becomes singular if it is
   changed by a suitable matrix $E$ with $\|E\|_\infty=2^{1-n}$, by {prf:ref}`thm-distance-to-the-singular-matrices`. A change of one entry is
   also enough: if one puts $-2^{2-n}$ in the lower left corner in place of $0$, a change of twice this size, the matrix $T_n$ becomes singular
   for $n\geq2$.
:::

% history

According to Higham, the condition number of a matrix appears to have been introduced explicitly
first by Turing, in 1948 (p. 126 of {cite}`Higham1996`). The bounds for the change of the solution and for the error
in terms of the residual are in the textbooks (Section 3-4, pp. 136–138 of {cite}`Hager1988`;
Section 8.4, pp. 530–536 of {cite}`Atkinson1989`; Theorem 7.2, p. 133 of {cite}`Higham1996`).
Higham calls the formula for the distance to the singular matrices the theorem of Gastinel and
Kahan. It was proved by Kahan in 1966, who attributes it to Gastinel, and for the Euclidean norm
it is in the paper of Eckart and Young of 1936 (Theorem 6.5, p. 123, and pp. 126–127 of
{cite}`Higham1996`). The textbook of Atkinson states the formula and refers to Kahan for the proof
(Theorem 8.3, p. 533 of {cite}`Atkinson1989`). The inequalities of
{prf:ref}`prop-comparison-of-matrix-norms` are in Higham's book, without proof (Table 6.2, p. 122,
and (6.19), p. 125 of {cite}`Higham1996`).

The formula for the backward error for norms is a theorem of Rigal and Gaches of 1967, and the
formula for the entries is a theorem of Oettli and Prager of 1964 (Theorem 7.1, p. 132, and
Theorem 7.3, p. 135 of {cite}`Higham1996`). The condition numbers of
{prf:ref}`def-skeel-condition-number` were introduced by Skeel in 1979 (p. 135 of
{cite}`Higham1996`). The constants $\gamma_k$ and the first two parts of
{prf:ref}`lem-products-of-rounding-factors` follow Higham's book, which traces the first part to
the textbook of Stoer and Bulirsch of 1972 (Section 3.1, p. 69, and p. 84 of {cite}`Higham1996`).
The same book has more about the Hilbert matrix, without proofs: its inverse has integral entries,
and its condition number grows like $e^{3.5n}$
(Section 26.1, pp. 514–515 of {cite}`Higham1996`). The proof above with Legendre polynomials gives
a smaller rate of growth, but is short. The table of Atkinson has the same condition numbers
(Table 8.2, p. 534 of {cite}`Atkinson1989`).

% formalisation-note

Mathlib contains the norms of matrices in the file `Mathlib/Analysis/Matrix/Normed.lean`, and the
polynomials $(-1)^kp_k$ of {prf:ref}`ex-hilbert-matrix`, the shifted Legendre polynomials, in
`Mathlib/RingTheory/Polynomial/ShiftedLegendre.lean`. A condition number was not found in Mathlib
at this commit. The other links point to Tau Ceti (by the Tau Ceti contributors). The condition
number of an element of a normed ring is in the file `StableSequence.lean` of
`TauCeti/Analysis/Normed/Ring`. The files `DistanceToNonunits.lean`, `PerturbedSystem.lean`, and
`ApproximateInverse.lean` of `TauCeti/Analysis/Normed/Operator` contain the distance to the
singular matrices and bounds for the error, `TauCeti/Analysis/Normed/Ring/Units.lean` contains the
bound for the change of the inverse, and Skeel's condition numbers are in
`TauCeti/Analysis/Matrix/SkeelCondition.lean`. The rounding factors are in the directory
`TauCeti/NumericalAnalysis/FloatingPoint`. No declaration was found for the two formulas for the
backward error or for the condition numbers of the two families of matrices in the examples.
