(sec-singular-value-decomposition)=
# Singular value decomposition

The singular value decomposition writes a real or complex matrix, square or not, as a product of a unitary matrix, a diagonal matrix with
nonnegative entries, and another unitary matrix. The diagonal entries, the singular values, are determined by the matrix. For example,

$$
\begin{pmatrix}3&0\\4&5\end{pmatrix}=\frac1{\sqrt{10}}\begin{pmatrix}1&3\\3&-1\end{pmatrix}\begin{pmatrix}3\sqrt5&0\\0&\sqrt5\end{pmatrix}
\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
$$

so this matrix maps the unit circle to an ellipse with half axes of the lengths $3\sqrt5$ and $\sqrt5$. Since the singular values do not
change if the matrix is multiplied by unitary matrices, they give the value of every norm with this invariance, the distance to the
matrices of a given rank, and bounds that depend only on norms for the change of the matrix.

This page contains the following statements.

- {prf:ref}`thm-singular-value-decomposition`: existence of the decomposition, and uniqueness of the singular values.
- {prf:ref}`prop-singular-vectors-and-norms`: image, kernel, norms, determinant, and inverse.
- {prf:ref}`thm-uniqueness-of-singular-vectors`: how far the unitary matrices are determined.
- {prf:ref}`prop-hermitian-dilation`: the singular values as eigenvalues of a Hermitian matrix.
- {prf:ref}`thm-von-neumann-trace-inequality`: von Neumann's inequality for the trace of a product.
- {prf:ref}`def-unitarily-invariant-norm` and {prf:ref}`thm-unitarily-invariant-norms`: unitarily invariant norms.
- {prf:ref}`thm-lidskii-wielandt`: the Lidskii–Wielandt inequality for the eigenvalues of a sum.
- {prf:ref}`thm-perturbation-of-singular-values`: the change of the singular values.
- {prf:ref}`thm-best-approximation-by-matrices-of-rank-k`: the best approximation by matrices of rank at most $k$.
- {prf:ref}`prop-numerical-rank`: the rank of a matrix that is known up to an error.
- {prf:ref}`thm-orthogonal-procrustes`: the orthogonal Procrustes problem and the nearest unitary matrix.
- {prf:ref}`thm-wedin-singular-subspaces`: Wedin's theorem on the change of spaces of singular vectors.
- {prf:ref}`thm-reduction-to-bidiagonal-form`: the reduction to a bidiagonal matrix by reflections.
- {prf:ref}`ex-singular-value-decomposition`: a matrix with two rows, compression, and best approximations that are not unique.

**Conventions.** Let $m,n\geq1$ and $p=\min(m,n)$. The space $M_{m,n}(\mathbb{C})$ of matrices with $m$ rows and $n$ columns is
identified with the space of linear maps $\mathbb{C}^n\to\mathbb{C}^m$. The spaces $\mathbb{C}^n$ have the inner product
$\langle x,y\rangle=y^*x$ and the norm $\|x\|=(x^*x)^{1/2}$, $\|A\|$ is the operator norm of a matrix, and
$\|A\|_F=\operatorname{tr}(A^*A)^{1/2}= \big(\sum_{i,j}|a_{ij}|^2\big)^{1/2}$ is its Frobenius norm. The *singular values*
$s_1(A)\geq s_2(A)\geq\dots\geq s_n(A)$ are the square roots of the eigenvalues of the positive semidefinite matrix
$A^*A\in M_n(\mathbb{C})$, each as often as its multiplicity says, and $s_k(A)=0$ for $k>n$
({prf:ref}`def-finite-dimensional-singular-values`). Then $s_k(A)>0$ if and only if $k\leq\operatorname{rank}A$
({prf:ref}`prop-singular-values`), and $s_k(A)$ is the approximation number in {prf:ref}`def-approximation-numbers`
({prf:ref}`cor-singular-values-eigenvalues`(1)). For $a\in\mathbb{R}^p$ let $\operatorname{diag}(a)\in M_{m,n}(\mathbb{R})$ be the
matrix with the entry $a_i$ at $(i,i)$ for $i\leq p$ and the entries $0$ elsewhere. The columns of the matrix $1_n$ are $e_1,\dots,e_n$.
The eigenvalues of a Hermitian matrix $H$ are $\lambda_1(H)\geq\lambda_2(H)\geq\dots$, as on the page on eigenvalue inequalities
({prf:ref}`thm-min-max-eigenvalues`). The results hold in the same way for real matrices, with orthogonal matrices in place of unitary
ones: the inequalities are special cases, and the matrices that attain them can be chosen real by part (3) of the first theorem.

(sec-singular-value-decomposition-existence)=
## The decomposition

:::{prf:theorem} Singular value decomposition
:label: thm-singular-value-decomposition

Let $A\in M_{m,n}(\mathbb{C})$, and let $r$ be the rank of $A$.

1. There are unitary matrices $U\in M_m(\mathbb{C})$ and $V\in M_n(\mathbb{C})$ with

   $$
   A=USV^*,\qquad S=\operatorname{diag}\big(s_1(A),\dots,s_p(A)\big).
   $$

   If $u_1,\dots,u_m$ and $v_1,\dots,v_n$ are the columns of $U$ and $V$, this says that $Av_i=s_i(A)u_i$ for $i\leq p$ and $Av_i=0$ for
   $i>p$, and also that $A=\sum_{i=1}^rs_i(A)\,u_iv_i^*$.
1. Conversely, if $A=U\operatorname{diag}(\sigma_1,\dots,\sigma_p)V^*$ with unitary matrices $U$ and $V$ and with
   $\sigma_1\geq\dots\geq\sigma_p\geq0$, then $\sigma_i=s_i(A)$ for all $i\leq p$.
1. If $A$ is real, then $U$ and $V$ in (1) can be chosen real.

A factorisation as in (1) is a *singular value decomposition* of $A$. The columns $u_i$ and $v_i$ are *left* and *right
singular vectors* for $s_i(A)$.
:::

:::{prf:proof}
(1) Let $s_i=s_i(A)$. By {prf:ref}`thm-finite-dimensional-spectral-theorem` there is an orthonormal basis $v_1,\dots,v_n$ of
$\mathbb{C}^n$ with $A^*Av_i=s_i^2v_i$. We have $s_i>0$ exactly for $i\leq r$. Let $u_i=s_i^{-1}Av_i$ for $i\leq r$. Then
$u_j^*u_i=s_i^{-1}s_j^{-1}v_j^*A^*Av_i=s_is_j^{-1}v_j^*v_i$, so $u_1,\dots,u_r$ are orthonormal, and we extend them to an orthonormal basis
$u_1,\dots,u_m$ of $\mathbb{C}^m$ ({prf:ref}`thm-gram-schmidt`). For $i>r$ we have $\|Av_i\|^2=v_i^*A^*Av_i=0$. So $Av_i=s_iu_i$ for
$i\leq p$ and $Av_i=0$ for $i>p$. This says that $AV=US$, and hence $A=USV^*=\sum_{i\leq r}s_iu_iv_i^*$.

(2) Let $S=\operatorname{diag}(\sigma_1,\dots,\sigma_p)$. Then $A^*A=VS^*SV^*$ has the eigenvalues of the diagonal matrix $S^*S$, which are
$\sigma_1^2,\dots,\sigma_p^2$ and $n-p$ times $0$.

(3) If $A$ is real, then $A^*A$ is a real symmetric matrix, and $v_1,\dots,v_n$ can be chosen in $\mathbb{R}^n$
({prf:ref}`thm-finite-dimensional-spectral-theorem` for $\mathbb{R}^n$). Then $u_1,\dots,u_r$ are real, and so is a suitable extension
to a basis.
:::

The expansion $A=\sum_{i\leq r}s_i(A)u_iv_i^*$ is the case of matrices in {prf:ref}`thm-schmidt-decomposition`.

:::{prf:proposition} Image, kernel, norms, and determinant
:label: prop-singular-vectors-and-norms

Let $A=USV^*$ be a singular value decomposition of $A\in M_{m,n}(\mathbb{C})$ with the singular vectors $u_i$ and $v_i$, and let $r$ be the
rank of $A$.

1. The columns $u_1,\dots,u_r$ are an orthonormal basis of $\operatorname{im}A$, and the columns $u_{r+1},\dots,u_m$ are an
   orthonormal basis of $\ker A^*=(\operatorname{im}A)^\perp$. The columns $v_1,\dots,v_r$ are an orthonormal basis of
   $\operatorname{im}A^*=(\ker A)^\perp$, and the columns $v_{r+1},\dots,v_n$ are an orthonormal basis of $\ker A$.
1. We have $A^*=VS^{\mathsf T}U^*$. So $A^*u_i=s_i(A)v_i$ for $i\leq p$, and $s_i(A^*)=s_i(A)$ for all $i$.
1. We have $\|A\|=s_1(A)$ and $\|A\|_F^2=\sum_{i=1}^ps_i(A)^2$.
1. If $m=n$, then $|\det A|=s_1(A)\cdots s_n(A)$. If moreover $A$ is invertible, then $s_i(A^{-1})=1/s_{n+1-i}(A)$ for $i\leq n$, and
   $\|A^{-1}\|=1/s_n(A)$.
:::

:::{prf:proof}
(1), (2) The formula for $A^*$ follows from $A=USV^*$, and $S^{\mathsf T}$ is the matrix $\operatorname{diag}(s_1(A),\dots,s_p(A))$ with $n$
rows and $m$ columns. So $A^*=VS^{\mathsf T}U^*$ is a singular value decomposition, and {prf:ref}`thm-singular-value-decomposition`(2)
gives $s_i(A^*)=s_i(A)$ for $i\leq p$. For $i>p$ both numbers are $0$. By $A=\sum_{i\leq r}s_i(A)u_iv_i^*$ the image of $A$ is contained in
the span of $u_1,\dots,u_r$, and it contains $u_i=s_i(A)^{-1}Av_i$. The kernel of $A$ is the orthogonal complement of the span of
$v_1,\dots,v_r$, since $u_1,\dots,u_r$ are linearly independent. The other statements in (1) are those for $A^*$.

(3) For $x=\sum_i\xi_iv_i$ we have $\|Ax\|^2=\sum_{i\leq p}s_i(A)^2|\xi_i|^2\leq s_1(A)^2\|x\|^2$, with equality for $x=v_1$. Moreover
$\|A\|_F^2=\operatorname{tr}(A^*A)$ is the sum of the eigenvalues of $A^*A$, and $s_i(A)=0$ for $i>p$.

(4) We have $|\det U|=|\det V|=1$, since $|\det U|^2=\det(UU^*)=1$, and similarly for $V$. This gives the first statement. If $A$ is
invertible, then $A^{-1}=VS^{-1}U^*$. If we reverse the order of the columns of $V$ and of $U$, then we get a decomposition as in
{prf:ref}`thm-singular-value-decomposition`(2). Its diagonal entries are $s_n(A)^{-1}\geq\dots\geq s_1(A)^{-1}$.
:::

:::{prf:theorem} Uniqueness of the singular vectors
:label: thm-uniqueness-of-singular-vectors

Let $A\in M_{m,n}(\mathbb{C})$ have the rank $r$.

1. A matrix $B\in M_{m,n}(\mathbb{C})$ has the same singular values as $A$ if and only if there are unitary matrices
   $P\in M_m(\mathbb{C})$ and $Q\in M_n(\mathbb{C})$ with $B=PAQ$.
1. Let $A=USV^*=U'SV'^*$ be two singular value decompositions, let $\sigma>0$ be a singular value of $A$, and let $J$ be the set of the
   indices $i$ with $s_i(A)=\sigma$. Then there is a unitary matrix $(w_{ij})_{i,j\in J}$ with

   $$
   v'_j=\sum_{i\in J}w_{ij}v_i\quad\text{and}\quad u'_j=\sum_{i\in J}w_{ij}u_i\qquad(j\in J).
   $$

   In particular, if $J=\{i\}$, then $v'_i=\zeta v_i$ and $u'_i=\zeta u_i$ for some $\zeta\in\mathbb{C}$ with $|\zeta|=1$.
:::

:::{prf:proof}
(1) If $B=PAQ$ and $A=USV^*$, then $B=(PU)S(Q^*V)^*$, and the singular values agree by {prf:ref}`thm-singular-value-decomposition`(2).
Conversely, let $A=USV^*$ and $B=U_1SV_1^*$. Then $B=(U_1U^*)A(VV_1^*)$.

(2) The families $(v_i)_{i\in J}$ and $(v'_j)_{j\in J}$ are orthonormal bases of the space $\ker(A^*A-\sigma^2)$. So there is a unitary
matrix $(w_{ij})$ with $v'_j=\sum_{i\in J}w_{ij}v_i$. Hence
$u'_j=\sigma^{-1}Av'_j=\sum_{i\in J}w_{ij}\sigma^{-1}Av_i=\sum_{i\in J}w_{ij}u_i$.
:::

:::{prf:proposition} Hermitian dilation
:label: prop-hermitian-dilation

Let $A\in M_{m,n}(\mathbb{C})$, and let

$$
\hat A=\begin{pmatrix}0&A\\A^*&0\end{pmatrix}\in M_{m+n}(\mathbb{C}).
$$

The matrix $\hat A$ is Hermitian. Its eigenvalues, repeated according to their multiplicity, are $s_1(A),\dots,s_p(A)$,
$-s_1(A),\dots,-s_p(A)$, and $|m-n|$ times $0$. So $\lambda_i(\hat A)=s_i(A)$ and $\lambda_{m+n+1-i}(\hat A)=-s_i(A)$ for $i\leq p$. If
$u_i$ and $v_i$ are singular vectors for $s_i(A)$ as in {prf:ref}`thm-singular-value-decomposition`(1), then $\binom{u_i}{\pm v_i}$ is
an eigenvector of $\hat A$ for the eigenvalue $\pm s_i(A)$.
:::

:::{prf:proof}
Let $w_i^\pm=\frac1{\sqrt2}\binom{u_i}{\pm v_i}$ for $i\leq p$. By $Av_i=s_i(A)u_i$ and $A^*u_i=s_i(A)v_i$ we have
$\hat Aw_i^\pm=\pm s_i(A)w_i^\pm$. For $i>p$ the columns $\binom{u_i}0$, if $m>n$, and $\binom0{v_i}$, if $n>m$, are in the kernel of
$\hat A$. All these columns together are $2p+|m-n|=m+n$ orthonormal eigenvectors of $\hat A$.
:::

(sec-unitarily-invariant-norms)=
## Norms and inequalities

:::{prf:theorem} Von Neumann's trace inequality
:label: thm-von-neumann-trace-inequality

Let $A,B\in M_{m,n}(\mathbb{C})$. Then

$$
|\operatorname{tr}(B^*A)|\leq\sum_{i=1}^ps_i(A)s_i(B).
$$

More precisely, the right side is the maximum of $|\operatorname{tr}(B^*PAQ)|$ for unitary matrices $P\in M_m(\mathbb{C})$ and
$Q\in M_n(\mathbb{C})$. If $A=USV^*$ and $B=U'TV'^*$ are singular value decompositions, then this maximum is attained at $P=U'U^*$ and
$Q=VV'^*$.
:::

:::{prf:proof}
Let $B=\sum_{i\leq p}s_i(B)u'_iv_i'^*$, and let $E_k=\sum_{i\leq k}u'_iv_i'^*$ for $k\leq p$. With $s_{p+1}(B)=0$ we have
$B=\sum_{k\leq p}(s_k(B)-s_{k+1}(B))E_k$. Moreover $\operatorname{tr}(E_k^*A)=\sum_{i\leq k}u_i'^*Av'_i$, and the absolute value of this
number is at most $s_1(A)+\dots+s_k(A)$ by {prf:ref}`thm-ky-fan-maximum-principle`(1). So

$$
|\operatorname{tr}(B^*A)|\leq\sum_{k=1}^p\big(s_k(B)-s_{k+1}(B)\big)\big(s_1(A)+\dots+s_k(A)\big)=\sum_{i=1}^ps_i(A)s_i(B).
$$

The matrices $PAQ$ have the same singular values as $A$, so the inequality holds for them. For $P=U'U^*$ and $Q=VV'^*$ we get $PAQ=U'SV'^*$
and $\operatorname{tr}(B^*PAQ)=\operatorname{tr}(V'T^{\mathsf T}SV'^*)=\operatorname{tr}(T^{\mathsf T}S)$, which is the right side.
:::

:::{prf:definition} Unitarily invariant norm
:label: def-unitarily-invariant-norm

A norm $N$ on the complex vector space $M_{m,n}(\mathbb{C})$ is *unitarily invariant* if $N(PAQ)=N(A)$ for all
$A\in M_{m,n}(\mathbb{C})$ and all unitary matrices $P\in M_m(\mathbb{C})$ and $Q\in M_n(\mathbb{C})$. A norm $g$ on $\mathbb{R}^p$ is
*symmetric* if $g(\varepsilon_1a_{\pi(1)},\dots,\varepsilon_pa_{\pi(p)})=g(a)$ for all $a\in\mathbb{R}^p$, all permutations $\pi$ of
$\{1,\dots,p\}$, and all signs $\varepsilon_i\in\{1,-1\}$.
:::

For example, the operator norm and the Frobenius norm are unitarily invariant, with $g(a)=\max_i|a_i|$ and $g(a)=(\sum_ia_i^2)^{1/2}$ in
the next theorem, and so are the Ky Fan norms $\|A\|_{(k)}=s_1(A)+\dots+s_k(A)$ ({prf:ref}`def-ky-fan-norm`). If $\Phi$ is a
symmetric gauge function in the sense of {prf:ref}`def-symmetric-gauge-function`, then $a\mapsto\Phi(|a_1|,\dots,|a_p|,0,0,\dots)$ is
a symmetric norm on $\mathbb{R}^p$.

:::{prf:theorem} Unitarily invariant norms and symmetric norms
:label: thm-unitarily-invariant-norms

1. If $g$ is a symmetric norm on $\mathbb{R}^p$, then $N_g(A)=g(s_1(A),\dots,s_p(A))$ is a unitarily invariant norm on
   $M_{m,n}(\mathbb{C})$. The map $g\mapsto N_g$ is a bijection from the set of the symmetric norms on $\mathbb{R}^p$ to the set of the
   unitarily invariant norms on $M_{m,n}(\mathbb{C})$. The inverse map sends $N$ to $a\mapsto N(\operatorname{diag}(a))$.
1. For $A,B\in M_{m,n}(\mathbb{C})$ the following are equivalent: $\|A\|_{(k)}\leq\|B\|_{(k)}$ for $1\leq k\leq p$; $N(A)\leq N(B)$ for
   every unitarily invariant norm $N$ on $M_{m,n}(\mathbb{C})$.
1. If $N$ is a unitarily invariant norm on $M_{m,n}(\mathbb{C})$, then $N(XAY)\leq\|X\|\,N(A)\,\|Y\|$ for all $X\in M_m(\mathbb{C})$,
   $A\in M_{m,n}(\mathbb{C})$, and $Y\in M_n(\mathbb{C})$.
:::

:::{prf:proof}
*A comparison.* Let $g$ be a symmetric norm on $\mathbb{R}^p$, and let $a,b\in\mathbb{R}^p$ with $a_1\geq\dots\geq a_p\geq0$ and
$b_1\geq\dots\geq b_p\geq0$ such that $a_1+\dots+a_k\leq b_1+\dots+b_k$ for all $k\leq p$. We show $g(a)\leq g(b)$. Let
$g'(c)=\max\{\sum_ia_i'c_i:g(a')\leq1\}$ be the dual norm on $\mathbb{R}^p$. It is symmetric, $\sum_ia'_ic_i\leq g(a')g'(c)$, and
$g(a)=\max\{\sum_ia_ic_i:g'(c)\leq1\}$ ({prf:ref}`cor-norming-functionals`). For given $c$ let $c^*$ be the decreasing rearrangement of
$(|c_1|,\dots,|c_p|)$. Then $g'(c^*)=g'(c)$, and $\sum_ia_ic_i\leq\sum_ia_ic^*_i$, as $a$ is decreasing and nonnegative. With $c^*_{p+1}=0$
we get

$$
\sum_{i=1}^pa_ic_i^*=\sum_{k=1}^p(c^*_k-c^*_{k+1})\sum_{i=1}^ka_i\leq\sum_{k=1}^p(c^*_k-c^*_{k+1})\sum_{i=1}^kb_i=\sum_{i=1}^pb_ic_i^*\leq
g(b)g'(c).
$$

The maximum over all $c$ with $g'(c)\leq1$ gives $g(a)\leq g(b)$.

(1) Let $g$ be a symmetric norm. Clearly $N_g(\lambda A)=|\lambda|N_g(A)$, and $N_g(A)=0$ only for $A=0$. By
{prf:ref}`cor-ky-fan-norms`(1) $\|A+B\|_{(k)}\leq\|A\|_{(k)}+\|B\|_{(k)}$, so the comparison for the numbers $s_i(A+B)$ and
$s_i(A)+s_i(B)$ gives $N_g(A+B)\leq g\big((s_i(A)+s_i(B))_i\big)\leq N_g(A)+N_g(B)$. By {prf:ref}`thm-uniqueness-of-singular-vectors`(1)
$N_g$ is unitarily invariant. For $a\in\mathbb{R}^p$ the singular values of $\operatorname{diag}(a)$ are the numbers $|a_i|$ in decreasing
order, so $N_g(\operatorname{diag}(a))=g(a)$. Conversely let $N$ be unitarily invariant, and let $g(a)=N(\operatorname{diag}(a))$. This is
a norm on $\mathbb{R}^p$. For a permutation $\pi$ and signs $\varepsilon_i$ there are unitary matrices $P$ and $Q$, which permute the first
$p$ basis vectors and change signs, with
$P\operatorname{diag}(a)Q=\operatorname{diag}(\varepsilon_1a_{\pi(1)},\dots,\varepsilon_pa_{\pi(p)})$. So $g$ is symmetric. If $A=USV^*$ is
a singular value decomposition, then $N(A)=N(S)=N_g(A)$.

(2) By (1) and the comparison, the first condition implies the second one. Conversely, $\|\cdot\|_{(k)}$ is itself a unitarily invariant
norm, by {prf:ref}`cor-ky-fan-norms`(1) and {prf:ref}`thm-uniqueness-of-singular-vectors`(1).

(3) By {prf:ref}`prop-approximation-numbers`(3) $s_i(XAY)\leq\|X\|\,s_i(A)\,\|Y\|$ for all $i$. So the matrix $\|X\|\,\|Y\|\,A$ in
place of $B$ and $XAY$ in place of $A$ satisfy the first condition in (2).
:::

For operators between Hilbert spaces and symmetric gauge functions, compare Ky Fan's dominance theorem in
{prf:ref}`thm-gauge-operator-ideal`(2) with item (2). The comparison at the beginning of the proof is the analogue of
{prf:ref}`lem-weak-majorisation`(1) for norms on $\mathbb{R}^p$.

:::{prf:theorem} Lidskii–Wielandt inequality
:label: thm-lidskii-wielandt

Let $A,B\in M_n(\mathbb{C})$ be Hermitian, and let $i_1,\dots,i_k$ be pairwise different elements of $\{1,\dots,n\}$. Then

$$
\sum_{j=1}^k\big(\lambda_{i_j}(A+B)-\lambda_{i_j}(A)\big)\leq\sum_{j=1}^k\lambda_j(B).
$$
:::

:::{prf:proof}
Let $\mu=\lambda_k(B)$ and $C=B-\mu1_n$, and let $C_+$ be the Hermitian matrix with the same orthonormal basis of eigenvectors as $C$ and
with the eigenvalues $\max(\lambda_j(C),0)$. Then $C_+$ and $C_+-C$ are positive semidefinite. By
{prf:ref}`thm-weyl-eigenvalue-inequalities`(4) we have for every $i$

$$
\lambda_i(A+B)=\mu+\lambda_i(A+C)\leq\mu+\lambda_i(A+C_+)\qquad\text{and}\qquad\lambda_i(A)\leq\lambda_i(A+C_+).
$$

So the left side of the assertion is at most $k\mu$ plus the sum of the nonnegative numbers $\lambda_i(A+C_+)-\lambda_i(A)$ over all
$i\leq n$. This sum is $\operatorname{tr}(A+C_+)-\operatorname{tr}(A)=\operatorname{tr}(C_+)$
({prf:ref}`cor-trace-determinant-eigenvalues`). Since $\lambda_j(C)\geq0$ for $j\leq k$ and $\lambda_j(C)\leq0$ for $j>k$, we have
$\operatorname{tr}(C_+)=\sum_{j\leq k}(\lambda_j(B)-\mu)$. This gives the assertion.
:::

For $i_j=j$ this is {prf:ref}`thm-sums-of-largest-eigenvalues`(3).

:::{prf:theorem} Perturbation of singular values
:label: thm-perturbation-of-singular-values

Let $A,B\in M_{m,n}(\mathbb{C})$.

1. We have $s_{i+j-1}(A+B)\leq s_i(A)+s_j(B)$ for all $i,j\geq1$, and $|s_i(A)-s_i(B)|\leq\|A-B\|$ for all $i$.
1. If $i_1,\dots,i_k$ are pairwise different elements of $\{1,\dots,p\}$, then

   $$
   \sum_{j=1}^k|s_{i_j}(A)-s_{i_j}(B)|\leq\sum_{j=1}^ks_j(A-B).
   $$

1. For every unitarily invariant norm $N$ on $M_{m,n}(\mathbb{C})$ we have

   $$
   N\big(\operatorname{diag}(s_1(A)-s_1(B),\dots,s_p(A)-s_p(B))\big)\leq N(A-B).
   $$

   In particular $\sum_{i=1}^p|s_i(A)-s_i(B)|^2\leq\|A-B\|_F^2$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-approximation-numbers`(2).

(2) Let $\hat A$, $\hat B$, and $\hat A-\hat B$ be the Hermitian dilations of $A$, $B$, and $A-B$
({prf:ref}`prop-hermitian-dilation`). For every $j$ let $l_j=i_j$ if $s_{i_j}(A)\geq s_{i_j}(B)$, and $l_j=m+n+1-i_j$ otherwise.
Since $i_j\leq p$, these indices are pairwise different, and $|s_{i_j}(A)-s_{i_j}(B)|=\lambda_{l_j}(\hat A)-\lambda_{l_j}(\hat B)$.
{prf:ref}`thm-lidskii-wielandt` for $\hat B$ and $\hat A-\hat B$ shows that the sum is at most
$\sum_{j\leq k}\lambda_j(\hat A-\hat B)=\sum_{j\leq k}s_j(A-B)$.

(3) The singular values of $D=\operatorname{diag}(s_1(A)-s_1(B),\dots,s_p(A)-s_p(B))$ are the numbers $|s_i(A)-s_i(B)|$ in decreasing
order. So (2) says that $\|D\|_{(k)}\leq\|A-B\|_{(k)}$ for all $k\leq p$, and {prf:ref}`thm-unitarily-invariant-norms`(2) applies. The
last statement is the case of the Frobenius norm.
:::

(sec-approximation-by-singular-values)=
## Approximation

:::{prf:theorem} Best approximation of given rank
:label: thm-best-approximation-by-matrices-of-rank-k

Let $A=USV^*$ be a singular value decomposition of $A\in M_{m,n}(\mathbb{C})$ with the singular vectors $u_i$ and $v_i$, let $s_i=s_i(A)$,
let $0\leq k\leq p$, and let $A_k=\sum_{i\leq k}s_iu_iv_i^*$.

1. For every unitarily invariant norm $N$ and every $B\in M_{m,n}(\mathbb{C})$ of rank at most $k$ we have

   $$
   N(A-B)\geq N(A-A_k)=N\big(\operatorname{diag}(s_{k+1},\dots,s_p,0,\dots,0)\big).
   $$

1. In particular $\|A-B\|\geq\|A-A_k\|=s_{k+1}$ and $\|A-B\|_F^2\geq\|A-A_k\|_F^2=\sum_{i=k+1}^ps_i^2$ for these $B$.
1. If $1\leq k<p$ and $s_k>s_{k+1}$, then $A_k$ is the only matrix $B$ of rank at most $k$ with $\|A-B\|_F=\|A-A_k\|_F$.
:::

:::{prf:proof}
(1) We have $A-A_k=\sum_{k<i\leq p}s_iu_iv_i^*$. After a permutation of the columns of $U$ and $V$ we can apply
{prf:ref}`thm-singular-value-decomposition`(2), so the singular values of $A-A_k$ are $s_{k+1},\dots,s_p$ and zeros. Let $B$ have rank
at most $k$, so that $s_{k+1}(B)=0$. By {prf:ref}`prop-approximation-numbers`(2) $s_{i+k}(A)\leq s_i(A-B)+s_{k+1}(B)=s_i(A-B)$ for
all $i\geq1$. So $\|A-A_k\|_{(j)}\leq\|A-B\|_{(j)}$ for all $j$, and {prf:ref}`thm-unitarily-invariant-norms`(2) gives (1). Part (2) is
the case of the operator norm and the Frobenius norm.

(3) Let $\|A-B\|_F=\|A-A_k\|_F$, let $M$ be a subspace of $\mathbb{C}^m$ of dimension $k$ that contains $\operatorname{im}B$, and let $P$
be the orthogonal projection onto $M$. The columns of $A-PA$ are orthogonal to $M$, and those of $PA-B$ are in $M$. So

$$
\|A-B\|_F^2=\|A-PA\|_F^2+\|PA-B\|_F^2=\|A\|_F^2-\|PA\|_F^2+\|PA-B\|_F^2.
$$

Let $t_i=\|Pu_i\|^2$. Then $0\leq t_i\leq1$, $\sum_{i\leq m}t_i=\operatorname{tr}P=k$, and
$\|PA\|_F^2=\operatorname{tr}(PAA^*P)=\sum_{i\leq p}s_i^2t_i$. With $s_i=0$ for $p<i\leq m$ and $\sum_{i\leq k}(1-t_i)=\sum_{k<i\leq m}t_i$
we get

$$
\sum_{i\leq k}s_i^2-\|PA\|_F^2=\sum_{i\leq k}(s_i^2-s_k^2)(1-t_i)+\sum_{k<i\leq m}(s_k^2-s_i^2)t_i\geq0.
$$

By assumption $\|A-B\|_F^2=\|A\|_F^2-\sum_{i\leq k}s_i^2$. So $PA=B$, and the last sum is $0$, which implies $t_i=0$ for $i>k$, as
$s_k>s_{k+1}$. Hence $t_i=1$ for $i\leq k$, and $P$ is the projection onto the span of $u_1,\dots,u_k$. Therefore $B=PA=A_k$.
:::

For the operator norm there is no such uniqueness ({prf:ref}`ex-singular-value-decomposition`(3)). For compact operators between Hilbert
spaces the best approximation in the operator norm is {prf:ref}`cor-singular-values-eigenvalues`(3).

:::{prf:proposition} Numerical rank
:label: prop-numerical-rank

Let $A,E\in M_{m,n}(\mathbb{C})$, let $A$ have the rank $r\geq1$, and let $\varepsilon>0$ with $\|E\|\leq\varepsilon$ and
$s_r(A)>2\varepsilon$. Then exactly $r$ singular values of $A+E$ are greater than $\varepsilon$. If $B$ is the sum of the terms
$s_iu_iv_i^*$ of a singular value decomposition of $A+E$ with $s_i>\varepsilon$, then $B$ has the rank $r$, and $\|B-A\|\leq2\varepsilon$.
:::

:::{prf:proof}
By {prf:ref}`thm-perturbation-of-singular-values`(1) $s_r(A+E)\geq s_r(A)-\varepsilon>\varepsilon$ and
$s_{r+1}(A+E)\leq s_{r+1}(A)+\varepsilon=\varepsilon$. So $B$ is the matrix $(A+E)_r$ of
{prf:ref}`thm-best-approximation-by-matrices-of-rank-k`, and $\|B-(A+E)\|=s_{r+1}(A+E)\leq\varepsilon$.
:::

:::{prf:theorem} Orthogonal Procrustes problem and nearest unitary matrix
:label: thm-orthogonal-procrustes

Let $Q\in M_n(\mathbb{C})$ be any unitary matrix, and let $N$ be a unitarily invariant norm on $M_n(\mathbb{C})$.

1. Let $A,B\in M_{m,n}(\mathbb{C})$, and let $B^*A=USV^*$ be a singular value decomposition. Then

   $$
   \|A-BQ\|_F^2\geq\|A\|_F^2+\|B\|_F^2-2\sum_{i=1}^ns_i(B^*A),
   $$

   and equality holds for $Q=UV^*$.
1. Let $A\in M_n(\mathbb{C})$, let $A=USV^*$ be a singular value decomposition, and let $Q_0=UV^*$. Then $N(A-Q)\geq N(A-Q_0)=N(S-1_n)$.
   Moreover $A=Q_0H$, where the matrix $H=VSV^*$ is positive semidefinite.
:::

:::{prf:proof}
(1) As $\|BQ\|_F=\|B\|_F$, we have

$$
\|A-BQ\|_F^2=\|A\|_F^2+\|B\|_F^2-2\operatorname{Re}\operatorname{tr}(Q^*B^*A).
$$

All singular values of $Q$ are $1$. So $|\operatorname{tr}(Q^*B^*A)|\leq\sum_is_i(B^*A)$ by {prf:ref}`thm-von-neumann-trace-inequality`.
For $Q=UV^*$ we get $\operatorname{tr}(Q^*B^*A)=\operatorname{tr}(VU^*USV^*)=\operatorname{tr}(S)$.

(2) By {prf:ref}`thm-perturbation-of-singular-values`(3) $N(A-Q)\geq N\big(\operatorname{diag}(s_1(A)-1,\dots,s_n(A)-1)\big)=N(S-1_n)$,
and $A-Q_0=U(S-1_n)V^*$. The last statement is clear.
:::

The matrix $H$ in (2) is the positive semidefinite square root of $A^*A$, so $A=Q_0H$ is a polar decomposition as in
{prf:ref}`thm-polar-decomposition`, except that $Q_0$ is unitary also if $A$ is not invertible.

For the next theorem let $M$ and $\tilde M$ be subspaces of $\mathbb{C}^n$ of the same dimension $k$, let the columns of
$X\in M_{n,k}(\mathbb{C})$ be an orthonormal basis of $M$, and let $P$ be the orthogonal projection onto $\tilde M$. Then $\|(1_n-P)X\|$ is
the greatest distance of a unit vector of $M$ to $\tilde M$. If the columns of $\tilde X$ are an orthonormal basis of $\tilde M$, then
$X^*(1_n-P)X=1_k-(\tilde X^*X)^*(\tilde X^*X)$. So the singular values of $(1_n-P)X$ are $\sin\theta_i$ for the angles
$\theta_i\in[0,\frac\pi2]$ whose cosines are the singular values of $\tilde X^*X$. These are the *principal angles* between $M$ and
$\tilde M$.

:::{prf:theorem} Wedin's theorem on singular subspaces
:label: thm-wedin-singular-subspaces

Let $A=USV^*$ and $B=\tilde U\tilde S\tilde V^*$ be singular value decompositions of $A,B\in M_{m,n}(\mathbb{C})$, let $1\leq k\leq p$, and
suppose that there are real numbers $a\geq0$ and $d>0$ with

$$
s_k(A)\geq a+d\qquad\text{and}\qquad s_{k+1}(B)\leq a.
$$

Let $U_1\in M_{m,k}(\mathbb{C})$ and $V_1\in M_{n,k}(\mathbb{C})$ consist of the first $k$ columns of $U$ and $V$, and let $P$ and $Q$ be
the orthogonal projections onto the spans of the first $k$ columns of $\tilde U$ and of $\tilde V$. Let $Y=(1_m-P)U_1$, $X=(1_n-Q)V_1$,
$R=(A-B)V_1$, and $R'=(A-B)^*U_1$.

1. $\max(\|X\|,\|Y\|)\leq\frac1d\max(\|R\|,\|R'\|)\leq\frac1d\|A-B\|$.
1. $\|X\|_F^2+\|Y\|_F^2\leq\frac1{d^2}\big(\|R\|_F^2+\|R'\|_F^2\big)$.
:::

:::{prf:proof}
Let $S_1$ be the diagonal matrix with the entries $s_1(A),\dots,s_k(A)$. Then $AV_1=U_1S_1$ and $A^*U_1=V_1S_1$. Let $P'=1_m-P$,
$Q'=1_n-Q$, and $B'=P'B$. By the singular value decomposition of $B$ we have $P'B=BQ'=P'BQ'$, and $\|B'\|=s_{k+1}(B)\leq a$. Hence

$$
\begin{aligned}
P'R&=P'U_1S_1-P'BV_1=YS_1-B'X,\\
Q'R'&=Q'V_1S_1-Q'B^*U_1=XS_1-B'^*Y.
\end{aligned}
$$

The diagonal entries of $S_1$ are at least $a+d$, so $\|S_1^{-1}\|\leq1/(a+d)$. Hence $\|YS_1\|\geq(a+d)\|Y\|$ and
$\|YS_1\|_F\geq(a+d)\|Y\|_F$, and similarly for other matrices with $k$ columns.

(1) Let $\xi=\max(\|X\|,\|Y\|)$ and $\varrho=\max(\|R\|,\|R'\|)$. Then $(a+d)\|Y\|\leq\|P'R\|+\|B'X\|\leq\varrho+a\xi$, and in the same way
$(a+d)\|X\|\leq\varrho+a\xi$. So $(a+d)\xi\leq\varrho+a\xi$, that is, $d\xi\leq\varrho$. As $\|U_1\|=\|V_1\|=1$, we have
$\varrho\leq\|A-B\|$.

(2) Let $Z=\binom YX$ and $T=\binom{P'R}{Q'R'}$, and let $\hat B$ be the dilation of $B'$ as in {prf:ref}`prop-hermitian-dilation`.
Then $T=ZS_1-\hat BZ$ and $\|\hat B\|=\|B'\|\leq a$. So $(a+d)\|Z\|_F\leq\|ZS_1\|_F\leq\|T\|_F+a\|Z\|_F$, and $d\|Z\|_F\leq\|T\|_F$. Since
$\|P'R\|_F\leq\|R\|_F$ and $\|Q'R'\|_F\leq\|R'\|_F$, this gives (2).
:::

By {prf:ref}`thm-perturbation-of-singular-values`(1) the hypothesis holds for $a=s_{k+1}(A)+\|A-B\|$ and $d=s_k(A)-s_{k+1}(A)-\|A-B\|$
if this number is positive. So the spaces of the first $k$ singular vectors change little if $\|A-B\|$ is small compared with the gap
$s_k(A)-s_{k+1}(A)$.

(sec-bidiagonal-form)=
## Computation

:::{prf:theorem} Reduction to bidiagonal form
:label: thm-reduction-to-bidiagonal-form

Let $m\geq n$ and $A\in M_{m,n}(\mathbb{C})$. A *reflection* is a matrix $1_l-2ww^*$ with $w\in\mathbb{C}^l$ and $\|w\|=1$. It is
unitary and Hermitian.

1. There are a product $P\in M_m(\mathbb{C})$ of at most $n$ reflections and a product $Q\in M_n(\mathbb{C})$ of at most $n-1$
   reflections with $Qe_1=e_1$ such that $PAQ=(b_{ij})$ is upper bidiagonal, that is, $b_{ij}=0$ unless $j=i$ or $j=i+1$.
1. There are unitary matrices $U\in M_m(\mathbb{C})$ and $V\in M_n(\mathbb{C})$ and an upper bidiagonal matrix $B$ with real nonnegative
   entries such that $A=UBV^*$. Then $A$ and $B$ have the same singular values, $A^*A=VTV^*$, and $T=B^*B$ is a real symmetric tridiagonal
   matrix. If $d_1,\dots,d_n$ and $f_1,\dots,f_{n-1}$ are the entries of $B$ on and above the diagonal and $f_0=0$, then $T$ has the
   diagonal entries $d_i^2+f_{i-1}^2$ and the entries $d_if_i$ at $(i,i+1)$ and $(i+1,i)$.
:::

:::{prf:proof}
*Reflections.* Let $x,y\in\mathbb{C}^l$ with $x\neq y$, $\|x\|=\|y\|$, and $y^*x\in\mathbb{R}$, and let $w=(x-y)/\|x-y\|$. Then
$\|x-y\|^2=2(\|x\|^2-y^*x)=2(x-y)^*x$, so $(1_l-2ww^*)x=x-(x-y)=y$. For $x\in\mathbb{C}^l$ with $x\neq0$ let $\theta\in\mathbb{C}$ with
$|\theta|=1$ and $x_1=\theta|x_1|$, and let $y=-\theta\|x\|e_1$. Then $y^*x=-\|x\|\,|x_1|$ is real and $x\neq y$. So there is a reflection
that maps $x$ to a multiple of $e_1$.

(1) We use induction on $n$. Let $H$ be a reflection that maps the first column of $A$ to a multiple of $e_1$, or $H=1_m$ if this column is
$0$. For $n=1$ we take $P=H$ and $Q=1$. Let $n\geq2$. Then

$$
HA=\begin{pmatrix}\alpha&b^*\\0&A'\end{pmatrix}
$$

with $\alpha\in\mathbb{C}$, $b\in\mathbb{C}^{n-1}$, and $A'\in M_{m-1,n-1}(\mathbb{C})$. Let $K$ be a reflection with $Kb=\beta e_1$, or
$K=1_{n-1}$ if $b=0$, where then $\beta=0$. Since $K^*=K$, we have $b^*K=\bar\beta e_1^*$. By induction there are products $P'$ and $Q'$ of
at most $n-1$ and at most $n-2$ reflections such that $B'=P'(A'K)Q'$ is upper bidiagonal and $Q'e_1=e_1$. Then also $Q'^*e_1=e_1$, that is,
$e_1^*Q'=e_1^*$. So

$$
\begin{pmatrix}1&0\\0&P'\end{pmatrix}HA\begin{pmatrix}1&0\\0&KQ'\end{pmatrix}
=\begin{pmatrix}\alpha&\bar\beta e_1^*\\0&B'\end{pmatrix}
$$

is upper bidiagonal. If $W$ is a reflection, then so is the block diagonal matrix with the blocks $1$ and $W$, and it fixes $e_1$. This
proves (1).

(2) Let $B_0=PAQ$ be as in (1). We choose diagonal unitary matrices $D$ and $D'$ such that $DB_0D'$ has nonnegative entries: we begin with
the first entry $\delta'_1=1$ of $D'$, and then choose in the order $\delta_1,\delta_2',\delta_2,\delta_3',\dots$ the entries $\delta_i$ of
$D$ and $\delta'_i$ of $D'$ such that the entries of $DB_0D'$ at $(1,1),(1,2),(2,2),(2,3),\dots$ are nonnegative. The other entries of $D$
are $1$. Then $B=DB_0D'$, $U=(DP)^*$, and $V=QD'$ have the required properties. By {prf:ref}`thm-uniqueness-of-singular-vectors`(1) $A$
and $B$ have the same singular values. The formula for $T=B^*B$ is clear.
:::

So the singular values of $A$ are the square roots of the eigenvalues of a real symmetric tridiagonal matrix, and they can be computed from
the $2n-1$ numbers $d_i$ and $f_i$.

:::{prf:example} An ellipse and compression of images
:label: ex-singular-value-decomposition

1. Let

   $$
   A=\begin{pmatrix}3&0\\4&5\end{pmatrix},\qquad\text{so that}\qquad A^*A=\begin{pmatrix}25&20\\20&25\end{pmatrix}.
   $$

   The matrix $A^*A$ has the eigenvectors $v_1=\frac1{\sqrt2}\binom11$ for $45$ and $v_2=\frac1{\sqrt2}\binom1{-1}$ for $5$. So
   $s_1(A)=3\sqrt5$, $s_2(A)=\sqrt5$, $u_1=\frac1{\sqrt{10}}\binom13$, and $u_2=\frac1{\sqrt{10}}\binom3{-1}$. The image of the unit circle
   in $\mathbb{R}^2$ is the ellipse of all $xu_1+yu_2$ with $\frac{x^2}{45}+\frac{y^2}5=1$. The eigenvalues of $A$ are $3$ and $5$. The
   matrix of rank $1$ that is nearest to $A$ in the Frobenius norm is

   $$
   A_1=s_1(A)u_1v_1^*=\frac32\begin{pmatrix}1&1\\3&3\end{pmatrix},
   $$

   and $\|A-A_1\|=\|A-A_1\|_F=\sqrt5$.
1. A grey image with $m$ rows and $n$ columns of points is a matrix $A\in M_{m,n}(\mathbb{R})$. The matrix $A_k$ of
   {prf:ref}`thm-best-approximation-by-matrices-of-rank-k` is determined by $k(m+n+1)$ numbers, the entries of $u_i$ and $v_i$ and the
   $s_i$ for $i\leq k$, instead of $mn$ numbers. For $m=n=1000$ and $k=50$ this is about one tenth. The square of the relative error in the
   Frobenius norm is $\sum_{i>k}s_i(A)^2/\sum_is_i(A)^2$, and no other matrix of rank at most $k$ has a smaller error.
1. Let $A=\begin{pmatrix}2&0\\0&1\end{pmatrix}$ and $B_t=\begin{pmatrix}t&0\\0&0\end{pmatrix}$. Then $A_1=B_2$, but $\|A-B_t\|=1=s_2(A)$
   for all $t\in[1,3]$. So the best approximation of rank $1$ in the operator norm is not unique.
:::

% history

Stewart describes the early history. Beltrami published the decomposition for real square matrices
in 1873, and Jordan in 1874 (Sections 2 and 3 of {cite}`Stewart1993`). The decomposition is in
many textbooks (for example Section 7.2, Theorem 7.5, p. 478 of {cite}`Atkinson1989` and 7.70,
p. 273 of {cite}`Axler2024`). Sylvester gave an iterative method in 1889 (Section 4 of
{cite}`Stewart1993`). In 1907 Schmidt treated integral operators, and proved that the partial sums
of the expansion are the best approximations by sums of products of functions of one variable
(Section 18, pp. 467–470 of {cite}`Schmidt1907`; Section 5 of {cite}`Stewart1993`). In 1912 Weyl
proved the first inequality in {prf:ref}`thm-perturbation-of-singular-values`(1) for the singular
values of integral operators with symmetric kernels (Satz I, pp. 445–446 of {cite}`Weyl1912`;
Section 6 of {cite}`Stewart1993`), and derived the result of Schmidt from it (Satz II and III, pp.
446–447 of {cite}`Weyl1912`). Ky Fan proved the inequality for square matrices in a paper of 1951
(Section 3 of {cite}`Moslehian2012`). Autonne extended the decomposition to complex matrices in 1913.
Eckart and Young extended it to rectangular matrices in papers of 1936 and 1939, and found
Schmidt's approximation theorem again (Section 7 of {cite}`Stewart1993`). The matrix $\hat A$ of
{prf:ref}`prop-hermitian-dilation` is in Jordan's paper (Section 3 of {cite}`Stewart1993`).

Von Neumann proved the trace inequality in 1937 (p. 303 of {cite}`Mirsky1975`), and in the same
year he described the unitarily invariant norms by symmetric gauge functions (Section 7 of
{cite}`Stewart1993`). The proof above by the
maximum principle of Ky Fan is different from Mirsky's proof, which uses doubly stochastic
matrices (pp. 304–305 of {cite}`Mirsky1975`). The equivalence in
{prf:ref}`thm-unitarily-invariant-norms`(2) is a theorem of Ky Fan of 1951, and the nearest
unitary matrix was determined by Ky Fan and Hoffman in 1955 (Section 3 of {cite}`Moslehian2012`).
The orthogonal Procrustes problem comes from factor analysis in statistics, and was solved by
Green in 1952 and by Schönemann in 1966 (Section 7 of {cite}`Stewart1993`). Mirsky proved
{prf:ref}`thm-perturbation-of-singular-values`(3) and
{prf:ref}`thm-best-approximation-by-matrices-of-rank-k`(1) for all unitarily invariant norms in
1960 (Sections 2 and 3, pp. 3–5 of {cite}`Stewart1990SVD`). Wedin's theorem is of 1972 (Section 7, pp. 10–11 of
{cite}`Stewart1990SVD`), and Bhatia and Kittaneh prove related bounds for the singular vectors
(Theorem 3, p. 277 of {cite}`BhatiaKittaneh1988`). The reduction to bidiagonal form is the first
phase of an algorithm that goes back to a paper of Golub and Kahan of 1965 (Section 6-11, pp.
300–302 of {cite}`Hager1988`; Section 7 of {cite}`Stewart1993`).

% formalisation-note

Mathlib contains the singular values of a linear map between finite-dimensional inner product spaces, in the file
`SingularValues.lean` of the directory `Mathlib/Analysis/InnerProductSpace`. The other links point to files of Tau Ceti
(by the Tau Ceti contributors). In the directory `TauCeti/Analysis/Matrix` the decomposition is in the file
`SingularValues/Decomposition.lean`, the classification by singular values in `SingularValues.lean`, and the best approximation in the
operator norm and in the Frobenius norm in `EckartYoung.lean`. The directory `TauCeti/Analysis/InnerProductSpace` contains the dilation,
the unitarily invariant seminorms with their symmetric gauges, and Wedin's theorem. Tau Ceti also contains forms of the trace inequality,
the unitary polar factor as a nearest unitary matrix, and the reflections that map a given vector to a multiple of a basis vector. No
declaration was found for the Lidskii–Wielandt inequality, for item (3) of {prf:ref}`thm-perturbation-of-singular-values` for general
norms, or for the reduction to bidiagonal form.
