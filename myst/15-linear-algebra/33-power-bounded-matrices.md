(sec-power-bounded-matrices)=
# Power-bounded matrices

A square matrix of complex numbers is power-bounded if its powers form a bounded set. This holds if and only if no eigenvalue has an
absolute value greater than $1$ and every eigenvalue of absolute value $1$ has as many independent eigenvectors as its multiplicity. For
example, the powers of the matrix with the rows $(1,1)$ and $(0,1)$ have the entry $k$ in the right upper corner and are not bounded,
although $1$ is the only eigenvalue. The powers with positive exponents of the matrix with the rows $(1,1)$ and $(0,0)$ are all equal. The
same condition decides whether all solutions of a linear recurrence with constant coefficients are bounded, and whether small errors in the
steps of such a recurrence remain small.

This page contains the following statements.

- {prf:ref}`def-power-bounded-matrix`: power-bounded matrices, spectral radius, and semisimple eigenvalues.
- {prf:ref}`lem-index-and-jordan-blocks`: the index in terms of the Jordan form and of kernels.
- {prf:ref}`lem-norm-close-to-the-spectral-radius`: a norm in which a matrix is hardly greater than its spectral radius.
- {prf:ref}`thm-powers-tending-to-zero`: matrices whose powers tend to $0$, and the geometric series.
- {prf:ref}`thm-growth-of-matrix-powers`: the exact order of growth of the powers.
- {prf:ref}`thm-power-bounded-matrices`: characterisations of power-bounded matrices, and convergence of the powers.
- {prf:ref}`cor-norm-equal-to-the-spectral-radius`: when some norm of a matrix is equal to its spectral radius.
- {prf:ref}`def-root-condition`: the root condition for a polynomial.
- {prf:ref}`prop-powers-of-companion-matrices`: the powers of a companion matrix.
- {prf:ref}`thm-bounded-solutions-of-a-recurrence`: recurrences all of whose solutions are bounded, or tend to $0$.
- {prf:ref}`thm-perturbed-recurrences`: a bound for recurrences with errors.
- {prf:ref}`prop-root-condition-in-degree-two`: the root condition for real polynomials of degree $2$.
- {prf:ref}`lem-arc-length-of-a-rational-function`: the length of the image of a circle under a rational function.
- {prf:ref}`thm-kreiss-matrix-theorem`: the Kreiss matrix theorem, with a constant that cannot be replaced by a smaller multiple of
  the size of the matrix.
- {prf:ref}`cor-uniformly-power-bounded-families`: sets of matrices with a common bound for all powers.
- {prf:ref}`ex-power-bounded-matrices`: matrices and recurrences in which the conditions fail.

**Conventions.** Let $n\geq1$. The matrices in $M_n(\mathbb{C})$ act on $\mathbb{C}^n$, the space of columns, and a real matrix is
regarded as a complex one. For a norm $\|\cdot\|$ on $\mathbb{C}^n$ we also write $\|A\|$ for the operator norm of $A\in M_n(\mathbb{C})$
({prf:ref}`def-operator-norm`), so $\|AB\|\leq\|A\|\,\|B\|$ and $\|1_n\|=1$. All norms on $M_n(\mathbb{C})$ are equivalent
({prf:ref}`thm-finite-dimensional-norms`). So it does not depend on the norm whether a sequence of matrices is bounded or convergent.
Moreover $A^0=1_n$ and $0\in\mathbb{N}$.

(sec-powers-and-eigenvalues)=
## Powers and eigenvalues

:::{prf:definition} Power-bounded matrix and semisimple eigenvalue
:label: def-power-bounded-matrix

Let $A\in M_n(\mathbb{C})$. The matrix $A$ is *power-bounded* if $\sup_{k\geq0}\|A^k\|<\infty$. The *spectral radius* $r(A)$ is
the greatest absolute value of an eigenvalue of $A$. The *index* of an eigenvalue $\lambda$ of $A$ is the multiplicity of $\lambda$ as
a zero of the minimal polynomial $\mu_A$. The eigenvalue is *semisimple* if its index is $1$.
:::

By {prf:ref}`thm-eigenvalues-as-zeros`, $A$ has an eigenvalue, and the eigenvalues are the zeros of $\mu_A$. So $r(A)$ is defined, and
every index is at least $1$.

:::{prf:lemma} Index and Jordan blocks
:label: lem-index-and-jordan-blocks

Let $\lambda$ be an eigenvalue of $A\in M_n(\mathbb{C})$.

1. The index of $\lambda$ is the greatest size of a block with the eigenvalue $\lambda$ in the Jordan normal form of $A$
   ({prf:ref}`thm-rational-canonical-form`(5)).
1. The following are equivalent: $\lambda$ is semisimple; $\ker(A-\lambda)^2=\ker(A-\lambda)$; the dimension of $\ker(A-\lambda)$ is
   the multiplicity of $\lambda$ as a zero of the characteristic polynomial $\chi_A$.

In particular, a simple zero of $\chi_A$ is a semisimple eigenvalue of $A$.
:::

:::{prf:proof}
Similar matrices have the same minimal polynomial, the same characteristic polynomial, and kernels of the same dimensions. So we may assume
that $A$ is block diagonal with the blocks $J_{e_i}(\lambda_i)$, $1\leq i\leq t$. Let $J=J_e(\kappa)$ be such a block, and let
$N=J-\kappa$. The matrix $N^j$ has the entries $1$ in the places $(i,i+j)$ and zeros elsewhere. So $N^{e-1}\neq0=N^e$, and hence
$\mu_J=(X-\kappa)^e$, because $\mu_J$ divides $(X-\kappa)^e$ ({prf:ref}`prop-minimal-polynomial-endomorphism`(1)). For a polynomial
$p$ we have $p(A)=0$ if and only if $p(J_{e_i}(\lambda_i))=0$ for all $i$, that is, if and only if $(X-\lambda_i)^{e_i}$ divides $p$ for
all $i$. So $\mu_A$ is the least common multiple of the polynomials $(X-\lambda_i)^{e_i}$. This is (1).

The matrix $J-\lambda$ is invertible if $\kappa\neq\lambda$, and for $\kappa=\lambda$ the kernels of $J-\lambda$ and $(J-\lambda)^2$ have
the dimensions $1$ and $\min(e,2)$. So the dimensions of $\ker(A-\lambda)$ and $\ker(A-\lambda)^2$ are the sums of $1$ and of $\min(e_i,2)$
over all $i$ with $\lambda_i=\lambda$, and the multiplicity of $\lambda$ as a zero of $\chi_A$ is the sum of these $e_i$
({prf:ref}`prop-characteristic-polynomial`(3)). Each of the two equalities in (2) holds if and only if all these $e_i$ are $1$. By
(1) this means that $\lambda$ is semisimple. If $\lambda$ is a simple zero of $\chi_A$, then the sum of these $e_i$ is $1$.
:::

:::{prf:lemma} Norms close to the spectral radius
:label: lem-norm-close-to-the-spectral-radius

Let $A\in M_n(\mathbb{C})$.

1. For every norm on $\mathbb{C}^n$ and every $k\geq1$ we have $r(A)\leq\|A^k\|^{1/k}$.
1. For every $\varepsilon>0$ there is a norm on $\mathbb{C}^n$ with $\|A\|\leq r(A)+\varepsilon$.
:::

:::{prf:proof}
(1) Let $Ax=\lambda x$ with $x\neq0$ and $|\lambda|=r(A)$. Then $r(A)^k\|x\|=\|A^kx\|\leq\|A^k\|\,\|x\|$.

(2) By {prf:ref}`thm-rational-canonical-form`(5) there is an invertible matrix $S$ such that $J=S^{-1}AS$ is block diagonal with Jordan
blocks. Let $D$ be the diagonal matrix with the diagonal entries $1,\varepsilon,\dots,\varepsilon^{n-1}$. The entry of $D^{-1}JD$ in the
place $(i,j)$ is $\varepsilon^{j-i}$ times that of $J$. So $D^{-1}JD$ arises from $J$ when the entries $1$ above the diagonal are replaced
by $\varepsilon$. Let $\|x\|=\|D^{-1}S^{-1}x\|_\infty$, where $\|y\|_\infty=\max_i|y_i|$. Then $\|Ax\|=\|(D^{-1}JD)y\|_\infty$ with
$y=D^{-1}S^{-1}x$, and in each row of $D^{-1}JD$ the sum of the absolute values is at most $r(A)+\varepsilon$. So
$\|Ax\|\leq(r(A)+\varepsilon)\|x\|$.
:::

By (1) and (2), $r(A)$ is the infimum of the numbers $\|A\|$ for all norms on $\mathbb{C}^n$. For one fixed norm,
$r(A)=\lim_{k\to\infty}\|A^k\|^{1/k}$ by the spectral radius formula ({prf:ref}`prop-spectral-radius`). The next results say more
about $\|A^k\|$ itself.

:::{prf:theorem} Powers that tend to zero
:label: thm-powers-tending-to-zero

For $A\in M_n(\mathbb{C})$ the following are equivalent:

1. $r(A)<1$;
1. there is a norm on $\mathbb{C}^n$ with $\|A\|<1$;
1. the series $\sum_{k\geq0}A^k$ converges;
1. $A^k\to0$ for $k\to\infty$;
1. $A^kx\to0$ for $k\to\infty$ for every $x\in\mathbb{C}^n$.

In this case $1_n-A$ is invertible and $(1_n-A)^{-1}=\sum_{k\geq0}A^k$, and for every norm with $q=\|A\|<1$ we have

$$
\Big\|(1_n-A)^{-1}-\sum_{0\leq j<k}A^j\Big\|\leq\frac{q^k}{1-q}\qquad(k\geq0).
$$
:::

:::{prf:proof}
(1)$\Rightarrow$(2): Apply {prf:ref}`lem-norm-close-to-the-spectral-radius`(2) with $\varepsilon=(1-r(A))/2$.
(2)$\Rightarrow$(3): This is {prf:ref}`prop-neumann-series`, which also says that the sum is $(1_n-A)^{-1}$. The estimate follows
from $\|\sum_{j\geq k}A^j\|\leq\sum_{j\geq k}q^j$. (3)$\Rightarrow$(4): The terms of a convergent series tend to $0$. (4)$\Rightarrow$(5):
This is clear. (5)$\Rightarrow$(1): Let $Ax=\lambda x$ with $x\neq0$ and $|\lambda|=r(A)$. Then $r(A)^k\|x\|=\|A^kx\|\to0$, so $r(A)<1$.
:::

:::{prf:theorem} Growth of the powers of a matrix
:label: thm-growth-of-matrix-powers

Let $A\in M_n(\mathbb{C})$, let $r=r(A)$, and let $m$ be the greatest index of an eigenvalue $\lambda$ of $A$ with $|\lambda|=r$.

1. If $r=0$, then $A^k=0$ if and only if $k\geq m$.
1. If $r>0$, then for every norm on $M_n(\mathbb{C})$ there are real numbers $c,C>0$ such that

   $$
   c\,k^{m-1}r^k\leq\|A^k\|\leq C\,k^{m-1}r^k\qquad\text{for all }k\geq1.
   $$
:::

:::{prf:proof}
If $r=0$, then $0$ is the only eigenvalue, so $\mu_A=X^m$, and (1) follows. Let $r>0$, and let $J=S^{-1}AS$ be block diagonal with Jordan
blocks. The map $B\mapsto S^{-1}BS$ is an automorphism of the vector space $M_n(\mathbb{C})$, so the greatest absolute value of an entry of
$S^{-1}BS$ is a norm of $B$. By {prf:ref}`thm-finite-dimensional-norms` it suffices to prove (2) for this norm. So we have to estimate
the entries of $J^k=S^{-1}A^kS$.

Let $J_e(\lambda)=\lambda+N$ be a block. Since $N^e=0$, we have

$$
J_e(\lambda)^k=\sum_{0\leq j<e,\ j\leq k}\binom kj\lambda^{k-j}N^j,
$$

and the entries of this matrix are $0$ and the numbers $\binom kj\lambda^{k-j}$ with $0\leq j<e$ and $j\leq k$. Here $\binom kj\leq k^j$. If
$|\lambda|=r$, then $e\leq m$ by {prf:ref}`lem-index-and-jordan-blocks`(1), so these entries are at most $k^{m-1}r^k\max(1,r^{-n})$ in
absolute value. If $0<|\lambda|<r$, they are at most $k^{n}|\lambda|^k\max(1,|\lambda|^{-n})$, and $k^n(|\lambda|/r)^k$ is bounded. If
$\lambda=0$, the power is $0$ for $k\geq e$. So the upper bound holds with a suitable $C$.

For the lower bound we take a block with $|\lambda|=r$ and $e=m$. For $k\geq m-1$ the matrix $J^k$ has the entry
$\binom k{m-1}\lambda^{k-m+1}$. We have $\binom k0=1$, and $\binom k{m-1}\geq(k/(m-1))^{m-1}$ for $m\geq2$, because
$\binom kj=\prod_{0\leq i<j}\frac{k-i}{j-i}$ and $\frac{k-i}{j-i}\geq\frac kj$ for $0\leq i<j\leq k$. This gives the lower bound for
$k\geq\max(1,m-1)$. For the finitely many other $k\geq1$ we have $A^k\neq0$, because $r>0$, and we make $c$ smaller if necessary.
:::

:::{prf:theorem} Characterisation of power-bounded matrices
:label: thm-power-bounded-matrices

The following are equivalent for a matrix $A\in M_n(\mathbb{C})$:

1. $A$ is power-bounded;
1. $r(A)\leq1$, and every eigenvalue $\lambda$ of $A$ with $|\lambda|=1$ is semisimple;
1. for every $x\in\mathbb{C}^n$ the sequence $(A^kx)_{k\geq0}$ is bounded;
1. there is a norm on $\mathbb{C}^n$ with $\|A\|\leq1$.

The sequence $(A^k)$ converges if and only if $A$ is power-bounded and has no eigenvalue $\lambda\neq1$ with $|\lambda|=1$. In this case the
limit is the projection onto $\ker(A-1)$ with the kernel $\operatorname{im}(A-1)$.
:::

:::{prf:proof}
(1)$\Leftrightarrow$(2): If $r(A)<1$, then $A^k\to0$ by {prf:ref}`thm-powers-tending-to-zero`, and both conditions hold. Let
$r(A)\geq1$, and let $m$ be as in {prf:ref}`thm-growth-of-matrix-powers`. By that theorem, $\|A^k\|$ lies between two positive multiples
of $k^{m-1}r(A)^k$. So the sequence is bounded if and only if $r(A)=1$ and $m=1$, which is (2).

(1)$\Rightarrow$(3): This is clear. (3)$\Rightarrow$(4): Let $|\cdot|$ be a norm on $\mathbb{C}^n$, and let $\|x\|=\sup_{k\geq0}|A^kx|$.
This number is finite by (3), it is at least $|x|$, and it is a norm. Moreover $\|Ax\|=\sup_{k\geq1}|A^kx|\leq\|x\|$. (4)$\Rightarrow$(1):
For this norm $\|A^k\|\leq\|A\|^k\leq1$ for all $k\geq0$.

Now let $(A^k)$ converge. Then $A$ is power-bounded. If $Ax=\lambda x$ with $x\neq0$ and $|\lambda|=1$, then $\lambda^kx$ converges, so
$|\lambda-1|\,\|x\|=\|\lambda^{k+1}x-\lambda^kx\|\to0$, and $\lambda=1$. Conversely, let $A$ be power-bounded without eigenvalues
$\lambda\neq1$ of absolute value $1$. By (2) and {prf:ref}`lem-index-and-jordan-blocks`(1) there is an invertible matrix $S$ such that
$S^{-1}AS$ is block diagonal with the blocks $1_d$ and $B$, where $d\geq0$ and $r(B)<1$ if $d<n$. By
{prf:ref}`thm-powers-tending-to-zero`, $S^{-1}A^kS$ tends to the matrix $P$ with the diagonal blocks $1_d$ and $0$. The matrix $P$ is
the projection onto $\ker(S^{-1}AS-1)$ with the kernel $\operatorname{im}(S^{-1}AS-1)$, because $B-1$ is invertible. The assertion on $A$
follows.
:::

:::{prf:corollary} A norm equal to the spectral radius
:label: cor-norm-equal-to-the-spectral-radius

Let $A\in M_n(\mathbb{C})$. There is a norm on $\mathbb{C}^n$ with $\|A\|=r(A)$ if and only if every eigenvalue $\lambda$ of $A$ with
$|\lambda|=r(A)$ is semisimple.
:::

:::{prf:proof}
If $r(A)=0$, then both conditions say that $A=0$ ({prf:ref}`thm-growth-of-matrix-powers`(1)). Let $r(A)>0$. By
{prf:ref}`lem-norm-close-to-the-spectral-radius`(1), $\|A\|=r(A)$ is equivalent to $\|A\|\leq r(A)$, that is, to $\|r(A)^{-1}A\|\leq1$. So
the assertion follows from {prf:ref}`thm-power-bounded-matrices` for the matrix $r(A)^{-1}A$, which has the spectral radius $1$.
:::

(sec-recurrences-with-constant-coefficients)=
## Recurrences with constant coefficients

:::{prf:definition} Root condition
:label: def-root-condition

A monic polynomial $p\in\mathbb{C}[X]$ satisfies the *root condition* if every zero $\zeta$ of $p$ in $\mathbb{C}$ has absolute value
$|\zeta|\leq1$, and every zero $\zeta$ with $|\zeta|=1$ is simple.
:::

:::{prf:proposition} Powers of companion matrices
:label: prop-powers-of-companion-matrices

Let $p\in\mathbb{C}[X]$ be monic of degree $m\geq1$, and let $C(p)\in M_m(\mathbb{C})$ be its companion matrix
({prf:ref}`thm-rational-canonical-form`). The index of an eigenvalue of $C(p)$ is its multiplicity as a zero of $p$. So $C(p)$ is
power-bounded if and only if $p$ satisfies the root condition, and $C(p)^k\to0$ if and only if all zeros $\zeta$ of $p$ have absolute value
$|\zeta|<1$. The same holds for the transposed matrix $C(p)^{\mathsf T}$.
:::

:::{prf:proof}
For the matrix $C(p)$ the sequence of polynomials in {prf:ref}`thm-rational-canonical-form`(1) has the only member $p$. So the
characteristic polynomial and the minimal polynomial of $C(p)$ are both $p$ by part (3) of that theorem, and the first claim follows. The
next two claims are {prf:ref}`thm-power-bounded-matrices` and {prf:ref}`thm-powers-tending-to-zero`. The powers of $C(p)^{\mathsf T}$ are
the transposed powers of $C(p)$.
:::

:::{prf:theorem} Bounded solutions of a linear recurrence
:label: thm-bounded-solutions-of-a-recurrence

Let $(a_i)_{0\leq i<m}$ be a linear recurrence over $\mathbb{C}$ with the characteristic polynomial $\chi=X^m-\sum_{0\leq i<m}a_iX^i$.

1. All solutions of the recurrence are bounded if and only if $\chi$ satisfies the root condition.
1. All solutions tend to $0$ if and only if $|\zeta|<1$ for every zero $\zeta$ of $\chi$.
:::

:::{prf:proof}
If $m=0$, then $0$ is the only solution, and $\chi=1$ has no zeros. Let $m\geq1$. For a sequence $u$ let
$U_k=(u(k),u(k+1),\dots,u(k+m-1))^{\mathsf T}$. The matrix $C=C(\chi)^{\mathsf T}$ has the entries $1$ directly above the diagonal, the
last row $a_0,\dots,a_{m-1}$, and zeros elsewhere. So $u$ is a solution if and only if $U_{k+1}=CU_k$ for all $k\geq0$, and then
$U_k=C^kU_0$. By {prf:ref}`thm-linear-recurrence-dimension`, every vector in $\mathbb{C}^m$ is $U_0$ for a solution $u$. So all
solutions are bounded if and only if $(C^kx)_k$ is bounded for every $x\in\mathbb{C}^m$, and all solutions tend to $0$ if and only if
$C^kx\to0$ for every $x\in\mathbb{C}^m$. By {prf:ref}`thm-power-bounded-matrices` the first property means that $C$ is power-bounded,
and by {prf:ref}`thm-powers-tending-to-zero` the second one means that $C^k\to0$. Now we apply
{prf:ref}`prop-powers-of-companion-matrices`.
:::

:::{prf:theorem} Recurrences with errors
:label: thm-perturbed-recurrences

1. Let $A\in M_n(\mathbb{C})$ be power-bounded, let $\|\cdot\|$ be a norm on $\mathbb{C}^n$, and let $M=\sup_{k\geq0}\|A^k\|$. Let
   $\eta\geq0$ and $d_k\geq0$ be real numbers, and let $(x_k)_{k\geq0}$ be a sequence in $\mathbb{C}^n$ with

   $$
   \|x_{k+1}-Ax_k\|\leq\eta\|x_k\|+d_k\qquad(k\geq0).
   $$

   Then

   $$
   \|x_k\|\leq M\Big(\|x_0\|+\sum_{0\leq j<k}d_j\Big)e^{kM\eta}\qquad(k\geq0).
   $$

1. Let $(a_i)_{0\leq i<m}$ be a linear recurrence over $\mathbb{C}$ of order $m\geq1$ whose characteristic polynomial satisfies the root
   condition. Then there is a real number $M\geq1$ that depends only on the $a_i$, with the following property. Let $\eta\geq0$ and
   $d_k\geq0$ be real numbers, let $(y_k)_{k\geq0}$ be a sequence in $\mathbb{C}$, and let $Y_k=\max_{0\leq i<m}|y_{k+i}|$. If

   $$
   \Big|y_{k+m}-\sum_{0\leq i<m}a_iy_{k+i}\Big|\leq\eta\,Y_k+d_k\qquad(k\geq0),
   $$

   then $Y_k\leq M\big(Y_0+\sum_{0\leq j<k}d_j\big)e^{kM\eta}$ for all $k\geq0$.
:::

:::{prf:proof}
(1) Induction on $k$ shows that $x_k=A^kx_0+\sum_{0\leq j<k}A^{k-1-j}(x_{j+1}-Ax_j)$. Hence $\|x_k\|\leq b_k$, where

$$
b_k=M\|x_0\|+M\sum_{0\leq j<k}(\eta\|x_j\|+d_j).
$$

So $b_{k+1}=b_k+M\eta\|x_k\|+Md_k\leq(1+M\eta)b_k+Md_k$. By induction on $k$,

$$
b_k\leq(1+M\eta)^kM\Big(\|x_0\|+\sum_{0\leq j<k}d_j\Big),
$$

and $1+M\eta\leq e^{M\eta}$.

(2) Let $x_k=(y_k,\dots,y_{k+m-1})^{\mathsf T}$, and let $A=C(\chi)^{\mathsf T}$, where $\chi$ is the characteristic polynomial. The first
$m-1$ entries of $x_{k+1}-Ax_k$ are $0$, and the last one is $y_{k+m}-\sum_ia_iy_{k+i}$. By
{prf:ref}`prop-powers-of-companion-matrices`, $A$ is power-bounded. So the assertion is (1) for the norm $\|x\|_\infty=\max_i|x_i|$.
Here $M\geq\|A^0\|=1$.
:::

In numerical analysis, $\eta$ is proportional to the length of a step and $d_k$ is the error made in the step $k$. The theorem says that
the errors accumulate at most linearly, up to a constant factor, as long as $k\eta$ remains bounded. The root condition cannot be omitted:
for $\eta=0$ and $d_k=0$ the sequence $(y_k)$ is any solution of the recurrence.

:::{prf:proposition} Root condition in degree two
:label: prop-root-condition-in-degree-two

Let $p=X^2+bX+c$ with $b,c\in\mathbb{R}$.

1. All complex zeros $\zeta$ of $p$ satisfy $|\zeta|\leq1$ if and only if $|c|\leq1$ and $|b|\leq1+c$.
1. All complex zeros $\zeta$ of $p$ satisfy $|\zeta|<1$ if and only if $|c|<1$ and $|b|<1+c$.
1. The polynomial $p$ satisfies the root condition if and only if $|c|\leq1$, $|b|\leq1+c$, and $(b,c)\neq(\pm2,1)$.
:::

:::{prf:proof}
Note that $|b|\leq1+c$ means $p(1)\geq0$ and $p(-1)\geq0$, and $|b|<1+c$ means $p(1)>0$ and $p(-1)>0$. Let $\zeta_1,\zeta_2$ be the zeros of
$p$, so $c=\zeta_1\zeta_2$. If they are not real, then $\zeta_2=\overline{\zeta_1}$, $|\zeta_1|^2=|\zeta_2|^2=c$, and $p$ is positive on
$\mathbb{R}$. So (1) and (2) hold in this case.

(1) Let $\zeta_1\leq\zeta_2$ be real. If they lie in $[-1,1]$, then $|c|\leq1$, and $p(1)=(1-\zeta_1)(1-\zeta_2)$ and
$p(-1)=(1+\zeta_1)(1+\zeta_2)$ are not negative. Conversely, let these three conditions hold. If $\zeta_2>1$, then $p(1)\geq0$ gives
$\zeta_1\geq1$, and so $c>1$, a contradiction. If $\zeta_1<-1$, then $p(-1)\geq0$ gives $\zeta_2\leq-1$, and again $c>1$. So both zeros lie
in $[-1,1]$.

(2) If real zeros lie in the open interval $(-1,1)$, then $|c|<1$, $p(1)>0$, and $p(-1)>0$. Conversely, if these conditions hold, then both
zeros lie in $[-1,1]$ by (1), and they are not $\pm1$.

(3) By (1) it remains to see when $p$ has a double zero $\zeta$ with $|\zeta|=1$. A double zero is $-b/2$, so it is real, and
$p=(X\mp1)^2$, that is, $(b,c)=(\mp2,1)$.
:::

(sec-resolvent-and-power-bounds)=
## The resolvent and the Kreiss matrix theorem

For a large matrix the criterion with eigenvalues gives no bound for the powers, since the constants depend on the Jordan form. The next
theorem gives such a bound in terms of the matrices $(z-A)^{-1}$ for $|z|>1$. Its proof uses the following lemma on rational functions.

:::{prf:lemma} Arc length of a rational function on a circle
:label: lem-arc-length-of-a-rational-function

Let $n\geq0$, let $\rho>0$, and let $q$ be a quotient of two complex polynomials of degree at most $n$ without a pole on the circle
$|z|=\rho$. Then

$$
\int_0^{2\pi}|q'(\rho e^{it})|\,\rho\,dt\leq2\pi n\max_{|z|=\rho}|q(z)|.
$$
:::

:::{prf:proof}
Let $w(t)=\frac{d}{dt}q(\rho e^{it})=i\rho e^{it}q'(\rho e^{it})$ and $M=\max_{|z|=\rho}|q(z)|$. We have to show that the integral of
$|w|$ over $[0,2\pi]$ is at most $2\pi nM$. For $\theta\in\mathbb{R}$ let $g_\theta(t)=\operatorname{Re}(e^{-i\theta}q(\rho e^{it}))$. We
claim that

$$
\int_0^{2\pi}|g_\theta'(t)|\,dt\leq4nM.
$$

Let $q=P/Q$ with polynomials $P$ and $Q$ of degree at most $n$, where $Q$ has no zero on the circle. For $|z|=\rho$ we have
$\bar z=\rho^2/z$. So there are polynomials $P^\sharp$ and $Q^\sharp$ of degree at most $n$ with $P^\sharp(z)=z^n\overline{P(z)}$ and
$Q^\sharp(z)=z^n\overline{Q(z)}$ for $|z|=\rho$, and $\overline{q(z)}=P^\sharp(z)/Q^\sharp(z)$ on the circle. Let $c\in\mathbb{R}$ and
$z=\rho e^{it}$. Then $g_\theta(t)=c$ if and only if

$$
e^{-i\theta}P(z)Q^\sharp(z)+e^{i\theta}P^\sharp(z)Q(z)=2c\,Q(z)Q^\sharp(z).
$$

This is an equation between polynomials of degree at most $2n$. So either it holds for all $z$, and then $g_\theta$ is constant and the
claim is clear, or it has at most $2n$ solutions $z$. Now let $g=g_\theta$ not be constant. Then $g$ takes every value at most $2n$ times
on an interval $[t_0,t_0+2\pi)$. The function $g'$ is a rational function of $z=\rho e^{it}$ by the formula for $\overline{q(z)}$, and it
is not identically $0$. So it has finitely many zeros on such an interval. We choose $t_0<t_1<\dots<t_s=t_0+2\pi$ such that $g$ is strictly
monotone on each $I_i=[t_{i-1},t_i]$. Then

$$
\int_{t_0}^{t_0+2\pi}|g'(t)|\,dt=\sum_{i=1}^s|g(t_i)-g(t_{i-1})|=\int_{-M}^{M}\#\{i:c\in g(I_i)\}\,dc,
$$

because $g(I_i)$ is an interval in $[-M,M]$ of length $|g(t_i)-g(t_{i-1})|$. If $c$ is not one of the finitely many values $g(t_i)$, then
the number in the last integral is the number of the $t\in[t_0,t_0+2\pi)$ with $g(t)=c$, which is at most $2n$. This proves the claim.

Finally, $g_\theta'(t)=\operatorname{Re}(e^{-i\theta}w(t))$, and

$$
\int_0^{2\pi}|\operatorname{Re}(e^{-i\theta}w)|\,d\theta=|w|\int_0^{2\pi}|\cos\theta|\,d\theta=4|w|
$$

for every $w\in\mathbb{C}$. So integration of the claim over $\theta\in[0,2\pi]$, with the order of the integrals exchanged, gives
$4\int_0^{2\pi}|w(t)|\,dt\leq2\pi\cdot4nM$.
:::

The bound is attained by $q(z)=z^n$, whose values run $n$ times round a circle.

:::{prf:theorem} Kreiss matrix theorem
:label: thm-kreiss-matrix-theorem

Let $\|\cdot\|$ be the Euclidean norm on $\mathbb{C}^n$ and its operator norm on $M_n(\mathbb{C})$. For $A\in M_n(\mathbb{C})$ let

$$
p(A)=\sup_{k\geq0}\|A^k\|,\qquad K(A)=\sup_{|z|>1}\,(|z|-1)\,\|(z-A)^{-1}\|,
$$

where $K(A)=\infty$ if $r(A)>1$.

1. We have $K(A)\leq p(A)\leq e\,n\,K(A)$. In particular $A$ is power-bounded if and only if $K(A)<\infty$.
1. If $n\geq2$ and $C<n\big(\frac n{n-1}\big)^{n-1}$, then there is a matrix $A\in M_n(\mathbb{C})$ with $C\,K(A)<p(A)<\infty$. So for
   no real number $C<e$ does the inequality $p(A)\leq C\,n\,K(A)$ hold for all $n\geq1$ and all $A\in M_n(\mathbb{C})$.
:::

:::{prf:proof}
(1) For the first inequality let $p(A)<\infty$. Then $r(A)\leq1$, since $r(A)^k\leq\|A^k\|$ for all $k$
({prf:ref}`lem-norm-close-to-the-spectral-radius`(1)). For $|z|>1$ we have $r(z^{-1}A)<1$, so {prf:ref}`thm-powers-tending-to-zero`
gives $(z-A)^{-1}=\sum_{k\geq0}z^{-k-1}A^k$. Hence
$\|(z-A)^{-1}\|\leq p(A)\sum_{k\geq0}|z|^{-k-1}=p(A)/(|z|-1)$.

For the second inequality let $K=K(A)<\infty$. Then $r(A)\leq1$. Let $k\geq0$, let $u,v\in\mathbb{C}^n$ be unit vectors, and let
$q(z)=u^*(z-A)^{-1}v$. By {prf:ref}`cor-invertible-matrices`(1), $q$ is the quotient of a polynomial of degree at most $n-1$ by the
characteristic polynomial $\chi_A$. Let $\rho=1+\frac1{k+1}$. The series $\sum_{j\geq0}z^{-j-1}A^j$ converges uniformly on the circle
$|z|=\rho$ with the sum $(z-A)^{-1}$, by {prf:ref}`thm-powers-tending-to-zero` for $\rho^{-1}A$. We multiply it by $z^k$ and integrate
each term:

$$
u^*A^kv=\frac1{2\pi i}\oint_{|z|=\rho}z^kq(z)\,dz=-\frac1{2\pi i(k+1)}\oint_{|z|=\rho}z^{k+1}q'(z)\,dz.
$$

The second equality holds because the integral of the derivative of $z^{k+1}q(z)$ over the closed path is $0$. On the circle we have
$|z^{k+1}|=(1+\frac1{k+1})^{k+1}<e$ and $|q(z)|\leq\|(z-A)^{-1}\|\leq K/(\rho-1)=(k+1)K$. So
{prf:ref}`lem-arc-length-of-a-rational-function` gives

$$
|u^*A^kv|\leq\frac e{2\pi(k+1)}\cdot2\pi n\,(k+1)K=e\,n\,K.
$$

The supremum over $u$ and $v$ is $\|A^k\|$, by {prf:ref}`prop-cauchy-schwarz`.

(2) Let $N$ be the Jordan block $J_n(0)$ of {prf:ref}`thm-rational-canonical-form`, let $\gamma\geq1$, and let $A=\gamma N$. The matrix $N$
maps the unit vectors $e_1,\dots,e_n$ to $0,e_1,\dots,e_{n-1}$. So $\|N^j\|=1$ for $0\leq j<n$ and $N^n=0$. Hence $p(A)=\gamma^{n-1}$, and
$(z-A)^{-1}=\sum_{0\leq j<n}\gamma^jz^{-j-1}N^j$ for $z\neq0$. It follows that

$$
K(A)\leq\sum_{0\leq j<n}\gamma^js_j,\qquad s_j=\sup_{\rho>1}(\rho-1)\rho^{-j-1}.
$$

Here $s_j\leq1$, and the function $(\rho-1)\rho^{-n}$ has its maximum at $\rho=\frac n{n-1}$. So

$$
\frac1{s_{n-1}}=(n-1)\Big(\frac n{n-1}\Big)^n=n\Big(\frac n{n-1}\Big)^{n-1}
$$

and

$$
\frac{K(A)}{p(A)}\leq s_{n-1}+\sum_{0\leq j<n-1}\gamma^{j-n+1}.
$$

For $\gamma\to\infty$ the last sum tends to $0$. So $C\,K(A)<p(A)$ if $\gamma$ is large enough. The last claim follows, because
$\big(1+\frac1{n-1}\big)^{n-1}$ tends to $e$ for $n\to\infty$.
:::

:::{prf:corollary} Uniformly power-bounded sets of matrices
:label: cor-uniformly-power-bounded-families

Let $\mathcal F$ be a set of matrices in $M_n(\mathbb{C})$, and let $\|\cdot\|$ be the operator norm for the Euclidean norm.

1. There is a real number $M$ with $\|A^k\|\leq M$ for all $A\in\mathcal F$ and $k\geq0$ if and only if there is a real number $K$ such
   that $r(A)\leq1$ and $\|(z-A)^{-1}\|\leq K/(|z|-1)$ for all $A\in\mathcal F$ and all $z\in\mathbb{C}$ with $|z|>1$.
1. If $\mathcal F$ is compact and $r(A)<1$ for all $A\in\mathcal F$, then there are real numbers $M$ and $q<1$ with $\|A^k\|\leq Mq^k$
   for all $A\in\mathcal F$ and $k\geq0$.
:::

:::{prf:proof}
(1) This follows from {prf:ref}`thm-kreiss-matrix-theorem`(1).

(2) By {prf:ref}`thm-powers-tending-to-zero` there is for every $A\in\mathcal F$ a norm $\|\cdot\|_A$ on $\mathbb{C}^n$ with
$\|A\|_A<1$. Let $q_A$ be a real number with $\|A\|_A<q_A<1$. The set of the $B\in M_n(\mathbb{C})$ with $\|B\|_A<q_A$ is an open
neighbourhood of $A$, and $\|B^k\|\leq M_A\|B^k\|_A\leq M_Aq_A^k$ for all these $B$ and all $k\geq0$, with a real number $M_A$ that exists
by {prf:ref}`thm-finite-dimensional-norms`. Finitely many of these neighbourhoods cover $\mathcal F$. Let $M$ be the greatest of the
corresponding numbers $M_A$, and let $q$ be the greatest of the $q_A$. If $\mathcal F$ is empty, there is nothing to prove.
:::

:::{prf:example} Powers that are not bounded, and large powers
:label: ex-power-bounded-matrices

1. For $a\in\mathbb{C}$ and $b\in\mathbb{C}\setminus\{0\}$ the matrix $A$ with the rows $(a,b)$ and $(0,a)$ has the powers $A^k$ with
   the rows $(a^k,ka^{k-1}b)$ and $(0,a^k)$ for $k\geq1$. So $A$ is power-bounded if and only if $|a|<1$. For $a=\frac12$ and $b=100$ the
   entries in the right upper corner are $100$, $100$, $75$, $50$ for $k=1,2,3,4$. So powers that tend to $0$ may be large at the beginning.
1. For $j\geq1$ let $A_j$ be the matrix in (1) for $a=1-\frac1j$ and $b=1$. Every $A_j$ is power-bounded, and $A_j^k\to0$ for
   $k\to\infty$. But the entry of $A_j^j$ in the right upper corner is $j(1-\frac1j)^{j-1}\geq j/e$. So the set of the $A_j$ has no common
   bound for all powers. This shows that the compactness of $\mathcal F$ cannot be omitted in
   {prf:ref}`cor-uniformly-power-bounded-families`(2). If the limit of the matrices $A_j$ is added, then the set is compact, but the limit
   has the eigenvalue $1$.
1. The recurrence $u(k+2)=2u(k+1)-u(k)$ has the characteristic polynomial $(X-1)^2$ and the unbounded solution $u(k)=k$. The recurrence
   $u(k+2)=-4u(k+1)+5u(k)$ has the characteristic polynomial $(X-1)(X+5)$, and $u(k)=1+\varepsilon(-5)^k$ is a solution for every
   $\varepsilon$. So the constant solution $1$ is not stable: the absolute value of an error in the initial values is multiplied by $5$ in
   every step.
1. The recurrence $u(k+2)=bu(k+1)-u(k)$ with $b\in\mathbb{R}$ has the characteristic polynomial $X^2-bX+1$. By
   {prf:ref}`prop-root-condition-in-degree-two`(3) all its solutions are bounded if and only if $|b|<2$. For $b=1$ all solutions have
   the period $6$, because $X^2-X+1$ divides $X^6-1$.
:::

% history

Atkinson proves that the powers of a matrix tend to $0$ if and only if its spectral radius is less
than $1$, and derives the statement on the geometric series (Theorems 7.9 and 7.10, pp. 490–492 of
{cite}`Atkinson1989`). He also states the existence of a norm in which a matrix is hardly greater
than its spectral radius (Theorem 7.8, p. 489 of {cite}`Atkinson1989`). Higham describes how the
behaviour of the powers of a matrix for large exponents follows from the Jordan normal form. He
also reviews several bounds for their norms, among them one of the order in
{prf:ref}`thm-growth-of-matrix-powers`, which he attributes to a paper of Gautschi of 1953
(Section 17.1, pp. 346–353 of {cite}`Higham1996`).

The root condition belongs to the theory of multistep methods for the numerical solution of
ordinary differential equations. Atkinson proves that such a method is stable if and only if its
polynomial satisfies this condition (Theorem 6.7, pp. 398–400 of {cite}`Atkinson1989`).

The Kreiss matrix theorem was published by Kreiss in 1962 (p. 136 of {cite}`WegertTrefethen1994`).
In a report of 1983 LeVeque and Trefethen say, with reference to Tadmor, that the bound of the
original proof grows very fast with the size of the matrix, while Tadmor obtained a bound that is
linear in the size (Section 1 of {cite}`LeVequeTrefethen1983`). Wegert and Trefethen list the
later improvements, due to Morton, Miller, Strang, Laptev, Tadmor, LeVeque, Trefethen, Smith, and
Spijker (p. 136 of {cite}`WegertTrefethen1994`). LeVeque and Trefethen proved the inequality with
the constant $2en$, by an argument with a contour integral that is used here and that they
describe as essentially the one of Tadmor, and gave the matrices of
{prf:ref}`thm-kreiss-matrix-theorem`(2) (Sections 1 to 3 of {cite}`LeVequeTrefethen1983`). They
remark that the factor $2$ is probably unnecessary (Section 3 of
{cite}`LeVequeTrefethen1983`). This follows from the estimate in
{prf:ref}`lem-arc-length-of-a-rational-function`, which is due to Spijker (Theorem 1, p. 133 of
{cite}`WegertTrefethen1994`). Wegert and Trefethen proved an analogous inequality for the length
on the sphere and related both to the needle problem of Buffon: the length of a curve is a mean
value of the numbers of its intersections with lines, or with great circles (pp. 133–135 of
{cite}`WegertTrefethen1994`).

% formalisation-note

The spectral radius of an element of an algebra is defined in `Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, the geometric series in a
normed ring is in `Mathlib/Analysis/SpecificLimits/Normed.lean`, and an inequality of the kind that is used in the proof of
{prf:ref}`thm-perturbed-recurrences` is in `Mathlib/Analysis/ODE/DiscreteGronwall.lean`. The equivalence of (1) and (4) in
{prf:ref}`thm-powers-tending-to-zero` and a uniform bound for the powers of a real matrix are in
`TauCeti/Analysis/Matrix/SpectralPower.lean`, and the solutions of a linear recurrence with constant coefficients are described in
`TauCeti/Algebra/LinearRecurrence/ClosedForm.lean`. The index of an eigenvalue is in
`TauCeti/LinearAlgebra/Matrix/JordanBlock/Polynomial.lean`, and the minimal polynomial of a companion matrix is in
`TauCeti/LinearAlgebra/Matrix/Charpoly/Companion.lean`. Power-bounded elements of a ring with a topology are defined in
`TauCeti/RingTheory/Huber/PowerBounded.lean`. A bound for the powers of a sum of two elements of a normed ring, which gives
{prf:ref}`thm-perturbed-recurrences`(1) for the sequences with $x_{k+1}=(A+B)x_k$ for a fixed matrix $B$, is in
`TauCeti/Analysis/Normed/Ring/PowerPerturbation.lean`. These six files are by the Tau Ceti contributors. No declaration was found for the
root condition, for the characterisations of power-bounded matrices, or for the Kreiss matrix theorem.
