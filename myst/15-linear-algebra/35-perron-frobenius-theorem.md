(sec-perron-frobenius-theorem)=
# The Perron–Frobenius theorem

The Perron–Frobenius theorem says that the greatest absolute value of an eigenvalue of a square matrix with nonnegative entries is itself
an eigenvalue, and that it has an eigenvector with nonnegative entries. If the matrix is irreducible, then this eigenvalue is a simple zero
of the characteristic polynomial, and its eigenvector is positive and unique up to factors. For example, the matrix with the rows $(1,2)$
and $(3,2)$ has the eigenvalues $4$ and $-1$, and the column with the entries $2$ and $3$ is an eigenvector for $4$. No eigenvector for
$-1$ has nonnegative entries. The theorem describes the growth of the powers of such matrices, and so the long-term behaviour of Markov
chains and of models for populations.

This page contains the following statements.

- {prf:ref}`lem-positive-power-of-one-plus-a`: a positive power for irreducible matrices.
- {prf:ref}`thm-perron-frobenius-irreducible`: the eigenvalue $r(A)$ of an irreducible matrix, and its positive eigenvectors.
- {prf:ref}`thm-perron-frobenius-nonnegative`: the eigenvalue $r(A)$ of a nonnegative matrix.
- {prf:ref}`thm-collatz-wielandt-formula`: the number $r(A)$ as a maximum of minima and as an infimum of maxima.
- {prf:ref}`cor-spectral-radius-and-row-sums`: bounds for $r(A)$ by the sums of the rows.
- {prf:ref}`thm-monotonicity-of-the-spectral-radius`: comparison of $r(A)$ with $r(C)$ if $|c_{ij}|\leq a_{ij}$ for all $i,j$.
- {prf:ref}`thm-eigenvalues-on-the-spectral-circle`: the eigenvalues of absolute value $r(A)$, and the cyclic form of a matrix.
- {prf:ref}`thm-primitive-matrices-and-powers`: characterisations of primitive matrices, and the limit of their powers.
- {prf:ref}`cor-perron-theorem-positive-matrices`: Perron's theorem for matrices with positive entries.
- {prf:ref}`thm-nonnegative-inverses`: when $\lambda1_n-A$ has a nonnegative inverse.
- {prf:ref}`prop-nonnegative-off-the-diagonal`: matrices that are nonnegative off the diagonal, and their exponentials.
- {prf:ref}`prop-analytic-dependence-of-the-spectral-radius`: $r(A)$ as a function of parameters.
- {prf:ref}`ex-perron-frobenius`: stochastic matrices, a model for a population, and the role of the hypotheses.

**Conventions.** Let $n\geq1$ and $I=\{1,\dots,n\}$. Inequalities between real matrices or between real columns of the same size are
meant for each entry: $A\leq B$ says that $a_{ij}\leq b_{ij}$ for all $i,j$, and $A>0$ says that all entries of $A$ are positive. So $A$ is
nonnegative ({prf:ref}`def-matrix-digraph`) if $A\geq0$. For a complex matrix $C$ or a column $z\in\mathbb{C}^n$ let $|C|$ and $|z|$
have the entries $|c_{ij}|$ and $|z_i|$. Then $|CC'|\leq|C|\,|C'|$ and $|Cz|\leq|C|\,|z|$. The column with all entries $1$ is $e$. A real
matrix is regarded as a complex one, and $r(A)$ is its spectral radius, the greatest absolute value of a complex eigenvalue
({prf:ref}`def-power-bounded-matrix`). A zero of the characteristic polynomial $\chi_A$ is simple if its multiplicity is $1$. The
digraph $D(A)$ of a nonnegative matrix $A$ has the arrows $i\to j$ with $a_{ij}>0$, and $A$ is irreducible if for all $i,j\in I$ there is a
path of positive length from $i$ to $j$ ({prf:ref}`def-irreducible-matrix`). In particular the matrix $0$ is not irreducible, and
every row of an irreducible matrix contains a positive entry. If $z\geq0$ and $z\neq0$, then $Bz>0$ for every matrix $B>0$, and
$y^{\mathsf T}z>0$ for every column $y>0$. If $z>0$ and $u\in\mathbb{R}^n$ is arbitrary, then $\delta u<z$ for all sufficiently small
$\delta>0$.

(sec-spectral-radius-as-an-eigenvalue)=
## The spectral radius as an eigenvalue

:::{prf:lemma} A positive power
:label: lem-positive-power-of-one-plus-a

Let $A\in M_n(\mathbb{R})$ be nonnegative and irreducible. Then $(1_n+A)^{n-1}>0$.
:::

:::{prf:proof}
We have $(1_n+A)^{n-1}=\sum_{0\leq k<n}\binom{n-1}kA^k$. The summand for $k=0$ is $1_n$, so the diagonal entries are positive. For $i\neq j$
there is a path from $i$ to $j$ in $D(A)$. A path of least length has no repeated vertex, so its length $k$ is at most $n-1$, and
$(A^k)_{ij}>0$ by {prf:ref}`thm-matrix-powers-paths`.
:::

:::{prf:theorem} Perron–Frobenius theorem for irreducible matrices
:label: thm-perron-frobenius-irreducible

Let $A\in M_n(\mathbb{R})$ be nonnegative and irreducible, and let $r=r(A)$.

1. We have $r>0$, and $r$ is a simple zero of $\chi_A$. There are columns $x>0$ and $y>0$ with $Ax=rx$ and
   $y^{\mathsf T}A=ry^{\mathsf T}$.
1. Every $z\in\mathbb{C}^n$ with $Az=rz$ is a multiple of $x$.
1. If $z\geq0$ is an eigenvector of $A$ for any eigenvalue $\mu$, then $\mu=r$, and $z$ is a positive multiple of $x$.
1. If $z\in\mathbb{R}^n$ and $rz\leq Az$ or $rz\geq Az$, then $Az=rz$.
:::

:::{prf:proof}
*A maximum.* For $z\geq0$ with $z\neq0$ let

$$
c(z)=\min_{z_i>0}\frac{(Az)_i}{z_i}.
$$

Since $Az\geq0$, this is the greatest real number $c$ with $cz\leq Az$. Moreover $c(tz)=c(z)$ for $t>0$. Let $P=(1_n+A)^{n-1}$. By
{prf:ref}`lem-positive-power-of-one-plus-a` $P>0$, so $Pz>0$. As $P$ commutes with $A$, the inequality $c(z)z\leq Az$ gives
$c(z)Pz\leq A(Pz)$, and thus $c(z)\leq c(Pz)$. The set $K$ of all $z\geq0$ with $z_1+\dots+z_n=1$ is compact, so $PK$ is compact, and it
consists of positive columns. On the set of positive columns $c$ is continuous. So $c$ has a greatest value $\rho$ on $PK$, say
$\rho=c(x)$. By the inequalities above, $c(z)\leq\rho$ for all $z\geq0$ with $z\neq0$. Since every row of $A$ has a positive entry,
$\rho\geq c(e)>0$.

*Extremal columns.* We show: if $z\geq0$, $z\neq0$, and $\rho z\leq Az$, then $Az=\rho z$ and $z>0$. Let $u=Az-\rho z\geq0$. If
$u\neq0$, then $A(Pz)-\rho Pz=Pu>0$, and hence $c(Pz)>\rho$, which is impossible. So $u=0$, and $(1+\rho)^{n-1}z=Pz>0$. In particular
$Ax=\rho x$ and $x>0$.

*We have $\rho=r$.* Let $\lambda\in\mathbb{C}$, and let $z\neq0$ with $Az=\lambda z$. Then $|\lambda|\,|z|=|Az|\leq A|z|$, so
$|\lambda|\leq c(|z|)\leq\rho$. Since $\rho$ is an eigenvalue, $\rho=r$. The matrix $A^{\mathsf T}$ is irreducible
({prf:ref}`prop-irreducible-matrix-transpose`) and has the characteristic polynomial $\chi_A$
({prf:ref}`prop-characteristic-polynomial`(2)). So the same argument for $A^{\mathsf T}$ gives a column $y>0$ with
$A^{\mathsf T}y=ry$.

(4) Let $w=Az-rz$. Then $y^{\mathsf T}w=ry^{\mathsf T}z-ry^{\mathsf T}z=0$. If $w\geq0$ or $w\leq0$, then $w=0$, as $y>0$.

(2) The real and the imaginary parts of the entries of $z$ give columns with the same property, so we may assume that $z$ is real. Let
$t=\max_iz_i/x_i$. Then $tx-z\geq0$, one entry of $tx-z$ is $0$, and $A(tx-z)=r(tx-z)$. As $\rho=r$, the second step shows $tx-z=0$.

(3) We have $\mu y^{\mathsf T}z=y^{\mathsf T}Az=ry^{\mathsf T}z$ and $y^{\mathsf T}z>0$, so $\mu=r$. By (2) $z=tx$, and $t>0$.

(1) It remains to show that $r$ is a simple zero. Let $(A-r)^2z=0$. By (2) $(A-r)z=tx$ for some $t\in\mathbb{C}$, and
$ty^{\mathsf T}x=y^{\mathsf T}(A-r)z=0$, so $t=0$. This shows $\ker(A-r)^2=\ker(A-r)$, and hence $\ker(A-r)^n=\ker(A-r)$. This space has the
dimension $1$ by (2), and its dimension is the multiplicity of $r$ ({prf:ref}`prop-generalised-eigenspaces`(3)).
:::

:::{prf:theorem} Perron–Frobenius theorem for nonnegative matrices
:label: thm-perron-frobenius-nonnegative

Let $A\in M_n(\mathbb{R})$ be nonnegative. Then $r(A)$ is an eigenvalue of $A$, and there are columns $x\geq0$ and $y\geq0$, both different
from $0$, with $Ax=r(A)x$ and $y^{\mathsf T}A=r(A)y^{\mathsf T}$.
:::

:::{prf:proof}
For $k\geq1$ let $A_k=A+\frac1kE$, where $E$ is the matrix with all entries $1$. The matrix $A_k$ is irreducible, as all its entries are
positive. Let $r_k=r(A_k)$. By {prf:ref}`thm-perron-frobenius-irreducible` there are columns $x_k>0$ and $y_k>0$ with $A_kx_k=r_kx_k$ and
$y_k^{\mathsf T}A_k=r_ky_k^{\mathsf T}$, and we choose $x_k$ such that the sum of its entries is $1$. Then $r_k$ is the sum of the entries
of $A_kx_k$, so $0<r_k\leq\sum_{i,j}a_{ij}+n^2$. We pass to a subsequence such that $r_k\to s$ and $x_k\to x$. Then $x\geq0$, the sum of the
entries of $x$ is $1$, and $Ax=sx$. So $s$ is an eigenvalue, and $0\leq s\leq r(A)$. Now let $\lambda$ be an eigenvalue with
$|\lambda|=r(A)$, and let $Az=\lambda z$ with $z\neq0$. Then $|\lambda|\,|z|\leq A|z|\leq A_k|z|$, and hence
$|\lambda|\,y_k^{\mathsf T}|z|\leq r_ky_k^{\mathsf T}|z|$. As $y_k^{\mathsf T}|z|>0$, we get $r(A)\leq r_k$ for all $k$, so $r(A)\leq s$.
This proves $r(A)=s$ and the statement on $x$. The statement on $y$ is the one on $x$ for the matrix $A^{\mathsf T}$, which has the same
eigenvalues.
:::

:::{prf:theorem} Collatz–Wielandt formula
:label: thm-collatz-wielandt-formula

Let $A\in M_n(\mathbb{R})$ be nonnegative, let $r=r(A)$, and let $s\in\mathbb{R}$.

1. If $z\geq0$, $z\neq0$, and $sz\leq Az$, then $s\leq r$.
1. If $z>0$ and $Az\leq sz$, then $r\leq s$. If even $sz-Az>0$, then $r<s$.
1. We have

   $$
   r=\max_{\substack{z\geq0\\z\neq0}}\ \min_{z_i>0}\frac{(Az)_i}{z_i}=\inf_{z>0}\ \max_{i\in I}\frac{(Az)_i}{z_i}.
   $$

   If $A$ is irreducible, then the infimum is attained, and in both formulas it is attained exactly for the positive multiples of the column
   $x$ in {prf:ref}`thm-perron-frobenius-irreducible`.
:::

:::{prf:proof}
(1) We may assume $s>0$, since $r\geq0$. From $sz\leq Az$ we get $s^kz\leq A^kz$ for all $k\geq0$ by induction. Let $\varepsilon>0$, and
let $\|\cdot\|$ be a norm on $\mathbb{C}^n$ with $\|A\|\leq r+\varepsilon$ ({prf:ref}`lem-norm-close-to-the-spectral-radius`). Let $j$ be
an index with $z_j>0$. All norms on $\mathbb{C}^n$ are equivalent ({prf:ref}`thm-finite-dimensional-norms`), so there is a number $C$
with $|u_j|\leq C\|u\|$ for all $u\in\mathbb{C}^n$. Hence $s^kz_j\leq C\|A^kz\|\leq C(r+\varepsilon)^k\|z\|$ for all $k$, and therefore
$s\leq r+\varepsilon$. This holds for all $\varepsilon>0$.

(2) By {prf:ref}`thm-perron-frobenius-nonnegative` there is a column $y\geq0$ with $y\neq0$ and $y^{\mathsf T}A=ry^{\mathsf T}$. So
$ry^{\mathsf T}z=y^{\mathsf T}Az\leq sy^{\mathsf T}z$ and $y^{\mathsf T}z>0$, which gives $r\leq s$. If $sz-Az>0$, then
$y^{\mathsf T}(sz-Az)>0$, and we get $r<s$.

(3) By (1) all the minima are at most $r$, and the value $r$ is attained for an eigenvector $z\geq0$ for the eigenvalue $r$. By (2) all the
maxima are at least $r$. Let $\delta>0$. Then $B=(r+\delta)^{-1}A$ has the spectral radius $r/(r+\delta)<1$, so the series
$z=\sum_{k\geq0}B^ke$ converges and $(1_n-B)z=e$ ({prf:ref}`thm-powers-tending-to-zero`). We have $z\geq e>0$ and
$Az=(r+\delta)(z-e)\leq (r+\delta)z$. So the infimum is at most $r+\delta$. Let $A$ be irreducible. For $z=x$ both the minimum and the
maximum are $r$. If the minimum for $z$ is $r$, then $rz\leq Az$, and if the maximum for $z$ is $r$, then $rz\geq Az$. In both cases $z$ is
a positive multiple of $x$ by {prf:ref}`thm-perron-frobenius-irreducible`(4) and (3).
:::

For matrices that are not irreducible the infimum need not be attained. For the matrix with the rows $(0,1)$ and $(0,0)$ we have $r=0$, and
the maxima $z_2/z_1$ are positive.

:::{prf:corollary} Bounds by the sums of the rows
:label: cor-spectral-radius-and-row-sums

Let $A\in M_n(\mathbb{R})$ be nonnegative, and let $z>0$. Then

$$
\min_{i\in I}\frac{(Az)_i}{z_i}\leq r(A)\leq\max_{i\in I}\frac{(Az)_i}{z_i}.
$$

In particular $r(A)$ lies between the least and the greatest sum of a row of $A$, and between the least and the greatest sum of a column. If
$A$ is irreducible and $r(A)$ is the least or the greatest sum of a row, then all rows have the sum $r(A)$.
:::

:::{prf:proof}
The inequalities are {prf:ref}`thm-collatz-wielandt-formula`(1) and (2) for the minimum and the maximum in place of $s$. The entries of
$Ae$ are the sums of the rows. For the columns we use $A^{\mathsf T}$, which has the same eigenvalues. If $r=r(A)$ is the least or the
greatest sum of a row, then $re\leq Ae$ or $re\geq Ae$, and $Ae=re$ by {prf:ref}`thm-perron-frobenius-irreducible`(4).
:::

:::{prf:theorem} Monotonicity of the spectral radius
:label: thm-monotonicity-of-the-spectral-radius

Let $A\in M_n(\mathbb{R})$ be nonnegative, and let $C\in M_n(\mathbb{C})$ with $|C|\leq A$.

1. We have $r(C)\leq r(|C|)\leq r(A)$.
1. Let $A$ be irreducible, and let $r=r(A)$. If $C$ has an eigenvalue $re^{i\varphi}$ with $\varphi\in\mathbb{R}$, then there is a
   diagonal matrix $D$ whose diagonal entries have the absolute value $1$ such that $C=e^{i\varphi}DAD^{-1}$. In particular $|C|=A$. So if
   $|C|\neq A$, then $r(C)<r(A)$.
1. Let $B$ be the principal submatrix of $A$ for a nonempty set $J\subseteq I$ of indices. Then $r(B)\leq r(A)$. If $A$ is irreducible
   and $J\neq I$, then $r(B)<r(A)$.
:::

:::{prf:proof}
(1) Let $Cz=\lambda z$ with $z\neq0$ and $|\lambda|=r(C)$. Then $|\lambda|\,|z|\leq|C|\,|z|$, so $r(C)\leq r(|C|)$ by
{prf:ref}`thm-collatz-wielandt-formula`(1). The second inequality is the first one for the pair $|C|$ and $A$ in place of $C$ and $|C|$,
since $|\lambda|\,|z|\leq|C|\,|z|\leq A|z|$ if $|C|z=\lambda z$.

(2) Let $Cz=re^{i\varphi}z$ with $z\neq0$. Then $r|z|\leq|C|\,|z|\leq A|z|$. By {prf:ref}`thm-perron-frobenius-irreducible`(4)
$A|z|=r|z|$, so $|z|>0$ by part (3) there, and $(A-|C|)|z|=0$. As $A-|C|\geq0$, we get $|C|=A$. Let $D$ be the diagonal matrix with the
entries $z_i/|z_i|$, so that $z=D|z|$. The matrix $F=e^{-i\varphi}D^{-1}CD$ satisfies $|F|=|C|=A$ and
$F|z|=e^{-i\varphi}D^{-1}Cz=rD^{-1}z=r|z|=|F|\,|z|$. The real parts give $\sum_j(|f_{ij}|-\operatorname{Re}f_{ij})|z_j|=0$ for all $i$. All
summands are nonnegative, so $\operatorname{Re}f_{ij}=|f_{ij}|$ and $f_{ij}=|f_{ij}|=a_{ij}$ for all $i,j$. Hence $F=A$. The last statement
follows, since $r(C)\leq r$ by (1).

(3) Let $B'\in M_n(\mathbb{R})$ have the entries $a_{ij}$ for $i,j\in J$ and the entries $0$ elsewhere. After a renumbering of the indices
$B'$ is block diagonal with the blocks $B$ and $0$. So $\chi_{B'}=t^{n-|J|}\chi_B$, and $r(B')=r(B)$. As $0\leq B'\leq A$, (1) gives
$r(B)\leq r(A)$. If $J\neq I$, then $B'$ has a row without positive entries, so $B'\neq A$ if $A$ is irreducible, and $r(B')<r(A)$ by (2).
:::

(sec-eigenvalues-of-greatest-absolute-value)=
## Eigenvalues of greatest absolute value and powers

:::{prf:theorem} Eigenvalues on the spectral circle
:label: thm-eigenvalues-on-the-spectral-circle

Let $A\in M_n(\mathbb{R})$ be nonnegative and irreducible, let $r=r(A)$, let $h$ be the number of eigenvalues $\lambda$ of $A$ with
$|\lambda|=r$, and let $\omega=e^{2\pi i/h}$.

1. The eigenvalues of absolute value $r$ are $r,\omega r,\dots,\omega^{h-1}r$, and they are simple zeros of $\chi_A$.
1. There is a diagonal matrix $D$, whose diagonal entries are $h$-th roots of unity, with $A=\omega DAD^{-1}$. So
   $\chi_A(\omega t)=\omega^n\chi_A(t)$, and the eigenvalues $\lambda$ and $\omega\lambda$ have the same multiplicity.
1. There is a partition of $I$ into nonempty sets $I_0,\dots,I_{h-1}$ such that $a_{ij}>0$ only if there is a number $k$ with $i\in I_k$
   and $j\in I_{k+1}$, where $I_h=I_0$.
1. The number $h$ is the greatest common divisor of the lengths of the closed paths of positive length in $D(A)$.
:::

If the indices are numbered such that those in $I_0$ come first, then those in $I_1$, and so on, then (3) says for $h=3$ that $A$ has the
form

$$
A=\begin{pmatrix}0&A_0&0\\0&0&A_1\\A_2&0&0\end{pmatrix}
$$

with square blocks $0$ on the diagonal, and similarly for other $h$.

:::{prf:proof}
Let $G$ be the set of the complex numbers $\zeta$ with $|\zeta|=1$ such that $\zeta r$ is an eigenvalue of $A$. Then $1\in G$, and $G$ has
$h$ elements. By {prf:ref}`thm-monotonicity-of-the-spectral-radius`(2) for $C=A$ there is for every $\zeta\in G$ an invertible diagonal
matrix $D_\zeta$ with $A=\zeta D_\zeta AD_\zeta^{-1}$. So

$$
\chi_A(\zeta t)=\det\big(\zeta t1_n-\zeta D_\zeta AD_\zeta^{-1}\big)=\zeta^n\chi_A(t).
$$

Therefore the multiplicity of $\zeta r$ is that of $r$, which is $1$. For $\zeta,\eta\in G$ the matrices $D_\zeta$ and $D_\eta$ commute, and
$A=\zeta\eta(D_\zeta D_\eta)A(D_\zeta D_\eta)^{-1}$. So $\zeta\eta r$ is an eigenvalue, and $\zeta\eta\in G$. A finite set of nonzero
complex numbers that is closed under products is a group: the powers of $\zeta$ are not all different, so some power with a positive
exponent is $1$. As $G$ has $h$ elements, $\zeta^h=1$ for all $\zeta\in G$, and $G$ is the set of all $h$-th roots of unity. This proves
(1).

(2), (3) Let $D=D_\omega$. We may multiply $D$ by a number and assume that its first diagonal entry $d_1$ is $1$. If $a_{ij}>0$, then
$a_{ij}=\omega d_ia_{ij}d_j^{-1}$ shows $d_j=\omega d_i$. Every index is the end of a path that begins at $1$, so all $d_i$ are powers of
$\omega$. The formula for $\chi_A$ was shown above. Let $I_k=\{i\in I:d_i=\omega^k\}$ for $0\leq k<h$. If $i\in I_k$ and $a_{ij}>0$, then
$j\in I_{k+1}$. Since every row of $A$ has a positive entry and $1\in I_0$, no set $I_k$ is empty.

(4) Let $d$ be the greatest common divisor in the statement. By (3) a path of length $l$ that begins in $I_0$ ends in $I_k$ with $k\equiv l$
modulo $h$, and similarly for the other sets. So $h$ divides the length of every closed path, and $h$ divides $d$. Conversely, any two paths
from $1$ to $i$ have lengths that are congruent modulo $d$, since both can be completed by the same path from $i$ to $1$. Let
$l_i\in\mathbb{Z}/d\mathbb{Z}$ be the class of these lengths. If $a_{ij}>0$, then $l_j=l_i+1$. So for the diagonal matrix $D$ with the
entries $e^{2\pi il_j/d}$ we have $A=e^{2\pi i/d}DAD^{-1}$. This implies that $e^{2\pi i/d}r$ is an eigenvalue of $A$, so $e^{2\pi i/d}$ is
an $h$-th root of unity by (1), and $d$ divides $h$.
:::

:::{prf:theorem} Primitive matrices and their powers
:label: thm-primitive-matrices-and-powers

Let $A\in M_n(\mathbb{R})$ be nonnegative and irreducible, let $r=r(A)$, and let $x,y>0$ with $Ax=rx$, $y^{\mathsf T}A=ry^{\mathsf T}$, and
$y^{\mathsf T}x=1$. The following are equivalent:

- (a) $A$ is primitive, that is, $A^k>0$ for some $k>0$;
- (b) every eigenvalue $\lambda\neq r$ of $A$ satisfies $|\lambda|<r$;
- (c) the greatest common divisor of the lengths of the closed paths of positive length in $D(A)$ is $1$;
- (d) $A^k$ is irreducible for every $k\geq1$;
- (e) there is a number $k_0$ with $A^k>0$ for all $k\geq k_0$;
- (f) the sequence $(r^{-k}A^k)_{k\geq0}$ converges.

In this case

$$
\lim_{k\to\infty}r^{-k}A^k=xy^{\mathsf T}>0,
$$

and if $s>0$ and $|\lambda|<s$ for every eigenvalue $\lambda\neq r$ of $A$, then there is a number $C$ such that all entries of
$r^{-k}A^k-xy^{\mathsf T}$ have an absolute value of at most $C(s/r)^k$ for all $k\geq1$.
:::

:::{prf:proof}
The equivalence of (b) and (c) is {prf:ref}`thm-eigenvalues-on-the-spectral-circle`(4).

*The limit.* Suppose that (b) holds, and let $s$ be as in the last statement. Let $Q=xy^{\mathsf T}$ and $B=r^{-1}A-Q$. Then $Q^2=Q$
and $r^{-1}AQ=Q=r^{-1}QA$, so $BQ=QB=0$, and $r^{-k}A^k=(B+Q)^k=B^k+Q$ for all $k\geq1$. Let $Bz=\mu z$ with $z\neq0$ and $\mu\neq0$. Then
$\mu Qz=QBz=0$, so $Qz=0$ and $Az=r\mu z$. If $r\mu=r$, then $z$ is a multiple of $x$ by {prf:ref}`thm-perron-frobenius-irreducible`(2),
and $Qx=x$ gives $z=Qz=0$, a contradiction. So $|r\mu|<s$. This shows $r(B)<s/r$. By {prf:ref}`lem-norm-close-to-the-spectral-radius`
there is a norm on $\mathbb{C}^n$ with $\|B\|\leq s/r$, and $\|B^k\|\leq(s/r)^k$. All norms on $M_n(\mathbb{C})$ are equivalent
({prf:ref}`thm-finite-dimensional-norms`), and we get the last statement. As there are finitely many eigenvalues, we can choose $s<r$. So
$r^{-k}A^k\to Q=xy^{\mathsf T}>0$, and (f) and (e) hold.

*The other implications.* Clearly (e) implies (a). Suppose that (a) holds, and let $A^k>0$. Then $A^{k+1}=AA^k>0$, since every row of
$A$ has a positive entry. By {prf:ref}`thm-matrix-powers-paths` there are closed paths of the lengths $k$ and $k+1$, so (c) holds. If
(e) holds and $k\geq1$, then $(A^k)^m>0$ for $mk\geq k_0$, and (d) follows from {prf:ref}`thm-irreducible-matrix-powers`. Suppose that
(b) does not hold. Then $h\geq2$ in {prf:ref}`thm-eigenvalues-on-the-spectral-circle`. By part (3) there, a path whose length is a
multiple of $h$ ends in the set $I_k$ in which it begins. So for $i\in I_0$ and $j\in I_1$ no power of $A^h$ has a positive entry at
$(i,j)$, and $A^h$ is not irreducible, again by {prf:ref}`thm-irreducible-matrix-powers`. So (d) implies (b). Moreover $A$ has an
eigenvalue $\zeta r$ with $|\zeta|=1$ and $\zeta\neq1$. If $Az=\zeta rz$ with $z\neq0$, then the sequence $r^{-k}A^kz=\zeta^kz$ does not
converge. So (f) implies (b).
:::

By {prf:ref}`ex-irreducible-matrices`(2) an irreducible matrix with a positive entry on the diagonal is primitive. This also follows from
(c).

:::{prf:corollary} Perron's theorem for matrices with positive entries
:label: cor-perron-theorem-positive-matrices

Let $A\in M_n(\mathbb{R})$ with $A>0$. Then $r=r(A)$ is positive, it is a simple zero of $\chi_A$, and all other eigenvalues have an
absolute value less than $r$. There is a column $x>0$ with $Ax=rx$, and every eigenvector $z\geq0$ of $A$ is a positive multiple of $x$.
The matrices $r^{-k}A^k$ converge to a matrix with positive entries.
:::

:::{prf:proof}
Every arrow $i\to j$ belongs to $D(A)$, so $A$ is irreducible, and it is primitive since $A^1>0$. The statements are contained in
{prf:ref}`thm-perron-frobenius-irreducible` and {prf:ref}`thm-primitive-matrices-and-powers`.
:::

(sec-nonnegative-inverses-and-exponentials)=
## Inverses, exponentials, and parameters

:::{prf:theorem} Nonnegative inverses
:label: thm-nonnegative-inverses

Let $A\in M_n(\mathbb{R})$ be nonnegative, and let $\lambda\in\mathbb{R}$. The following are equivalent:

- (a) $\lambda>r(A)$;
- (b) the matrix $\lambda1_n-A$ is invertible, and its inverse is nonnegative;
- (c) there is a column $z>0$ with $\lambda z-Az>0$;
- (d) for $1\leq k\leq n$ the determinant of the matrix of the first $k$ rows and columns of $\lambda1_n-A$ is positive.

In this case all principal minors of $\lambda1_n-A$ are positive, and

$$
(\lambda1_n-A)^{-1}=\sum_{k\geq0}\lambda^{-k-1}A^k.
$$

If moreover $A$ is irreducible, then $(\lambda1_n-A)^{-1}>0$.
:::

:::{prf:proof}
Suppose that (a) holds. Then $\lambda>0$ and $r(\lambda^{-1}A)<1$, so {prf:ref}`thm-powers-tending-to-zero` for $\lambda^{-1}A$ gives the
formula for the inverse. All summands are nonnegative, which proves (b), and if $A$ is irreducible, then for all $i,j$ the entry at $(i,j)$
of some summand is positive ({prf:ref}`thm-irreducible-matrix-powers`). Let $B$ be a principal submatrix of $A$ with $m$ rows. By
{prf:ref}`thm-monotonicity-of-the-spectral-radius`(3) $r(B)\leq r(A)<\lambda$. So the monic polynomial $\chi_B(t)=\det(t1_m-B)$ has no
zero $t\geq\lambda$, and it is positive for large $t$. Hence $\chi_B(\lambda)>0$. So all principal minors of $\lambda1_n-A$ are positive,
and (d) holds.

Suppose that (b) holds, and let $z=(\lambda1_n-A)^{-1}e$. No row of an invertible matrix is $0$, so $z>0$. Moreover $\lambda z-Az=e>0$.
This is (c). By {prf:ref}`thm-collatz-wielandt-formula`(2), (c) implies (a).

We show by induction on $n$ that (d) implies (b). For $n=1$ this is clear. Let $n\geq2$ and

$$
M=\lambda1_n-A=\begin{pmatrix}M'&-b\\-c^{\mathsf T}&m\end{pmatrix}
$$

with $M'=\lambda1_{n-1}-A'$, where $A'$ is a nonnegative matrix, $b,c\geq0$ are columns, and $m\in\mathbb{R}$. By induction $M'$ is
invertible and $M'^{-1}\geq0$. Let $\sigma=m-c^{\mathsf T}M'^{-1}b$. Then

$$
M=\begin{pmatrix}1_{n-1}&0\\-c^{\mathsf T}M'^{-1}&1\end{pmatrix}\begin{pmatrix}M'&-b\\0&\sigma\end{pmatrix},
$$

so $\det M=\sigma\det M'$, and $\sigma>0$. With $u=M'^{-1}b\geq0$ and $v^{\mathsf T}=c^{\mathsf T}M'^{-1}\geq0$ one checks that

$$
M^{-1}=\begin{pmatrix}M'^{-1}+\sigma^{-1}uv^{\mathsf T}&\sigma^{-1}u\\\sigma^{-1}v^{\mathsf T}&\sigma^{-1}\end{pmatrix}\geq0.
$$
:::

For matrices whose entries off the diagonal are at most $0$ and whose rows have positive sums,
{prf:ref}`thm-nonpositive-entries-off-the-diagonal` contains the implication from (c) for $z=e$ to (b).

:::{prf:proposition} Matrices with nonnegative entries off the diagonal
:label: prop-nonnegative-off-the-diagonal

Let $C\in M_n(\mathbb{R})$ with $c_{ij}\geq0$ for all $i\neq j$, let $s(C)$ be the greatest real part of an eigenvalue of $C$, and let
$e^{tC}=\sum_{k\geq0}\frac{t^k}{k!}C^k$ for $t\in\mathbb{R}$.

1. The number $s(C)$ is an eigenvalue of $C$, it has an eigenvector $x\geq0$, and all other eigenvalues have a real part less than
   $s(C)$.
1. We have $s(C)<0$ if and only if $C$ is invertible and $-C^{-1}\geq0$, and if and only if for $1\leq k\leq n$ the determinant of the
   matrix of the first $k$ rows and columns of $-C$ is positive.
1. We have $e^{tC}\geq0$ for all $t\geq0$. Conversely, if $C'\in M_n(\mathbb{R})$ and $e^{tC'}\geq0$ for all $t\geq0$, then
   $c'_{ij}\geq0$ for all $i\neq j$.
1. Suppose that for all $i\neq j$ there is a path from $i$ to $j$ in the digraph with the arrows $i\to j$ for $i\neq j$ and $c_{ij}>0$.
   Then $s(C)$ is a simple zero of $\chi_C$ with an eigenvector $x>0$, every eigenvector $z\geq0$ is a positive multiple of $x$, and
   $e^{tC}>0$ for all $t>0$.
:::

:::{prf:proof}
Let $c>0$ be a number with $c+c_{ii}>0$ for all $i$, and let $A=C+c1_n$. Then $A\geq0$. The numbers $\lambda$ and $\lambda+c$ are at the
same time eigenvalues of $C$ and of $A$, with the same eigenvectors and the same multiplicity.

(1) By {prf:ref}`thm-perron-frobenius-nonnegative` $r(A)$ is an eigenvalue of $A$ with an eigenvector $x\geq0$. Every eigenvalue $\mu$ of
$A$ satisfies $\operatorname{Re}\mu\leq|\mu|\leq r(A)$, and $\operatorname{Re}\mu=r(A)$ only if $\mu=r(A)$. So $s(C)=r(A)-c$, and the
statement follows.

(2) We have $s(C)<0$ if and only if $c>r(A)$, and $-C=c1_n-A$. So this is {prf:ref}`thm-nonnegative-inverses` for $\lambda=c$.

(3) The series converges, and $e^{X+Y}=e^Xe^Y$ for commuting matrices $X$ and $Y$, by the binomial formula and the product of absolutely
convergent series. So $e^{tC}=e^{-tc}e^{tA}$, and $e^{tA}\geq0$ for $t\geq0$. For $i\neq j$ the entry of $e^{tC'}$ at $(i,j)$ is
$tc'_{ij}+t^2R(t)$ with a function $R$ that is bounded for $0<t\leq1$. If these entries are nonnegative, then $c'_{ij}\geq0$.

(4) The matrix $A$ has positive entries on the diagonal, so $A$ is irreducible by the hypothesis, and the statements on eigenvectors follow
from {prf:ref}`thm-perron-frobenius-irreducible`. For all $i,j$ there is a number $k$ with $(A^k)_{ij}>0$
({prf:ref}`thm-irreducible-matrix-powers`). So $e^{tA}>0$ for $t>0$.
:::

:::{prf:proposition} Analytic dependence on parameters
:label: prop-analytic-dependence-of-the-spectral-radius

A real function on an open subset of $\mathbb{R}^m$ is *real analytic* if near every point it is the sum of a convergent power series.
Let $U\subseteq\mathbb{R}^m$ be open, and let $A\colon U\to M_n(\mathbb{R})$ be a map with real analytic entries such that $A(u)$ is
nonnegative and irreducible for every $u\in U$. Then the function $u\mapsto r(A(u))$ is real analytic. So are the entries of $x(u)$, where
$x(u)>0$ is the eigenvector of $A(u)$ for $r(A(u))$ with the sum $1$ of the entries. If $y(u)>0$ with
$y(u)^{\mathsf T}A(u)=r(A(u))y(u)^{\mathsf T}$, then

$$
\frac{\partial}{\partial u_j}\,r(A(u))=\frac{y(u)^{\mathsf T}\,\frac{\partial A}{\partial u_j}(u)\,x(u)}{y(u)^{\mathsf T}x(u)}
\qquad(1\leq j\leq m).
$$
:::

:::{prf:proof}
Let $u_0\in U$, $A_0=A(u_0)$, $x_0=x(u_0)$, and $r_0=r(A_0)$. By {prf:ref}`cor-spectral-radius-and-row-sums` $r(A(u))$ lies between the
least and the greatest of the numbers $(A(u)x_0)_i/(x_0)_i$, which are continuous functions of $u$ with the value $r_0$ at $u_0$. So
$r(A(u))\to r_0$ for $u\to u_0$. By {prf:ref}`thm-perron-frobenius-irreducible` $r_0$ is a simple zero of $\chi_{A_0}$. Let $\lambda$ be
the holomorphic function on a neighbourhood of $A_0$ in {prf:ref}`thm-simple-eigenvalues-are-holomorphic`. For $u$ close to $u_0$ the
number $\lambda(A(u))$ is the only eigenvalue of $A(u)$ in a fixed neighbourhood of $r_0$, so $r(A(u))=\lambda(A(u))$. The power series of
the entries of $A$ at $u_0$ define a holomorphic map $\tilde A$ on a neighbourhood of $u_0$ in $\mathbb{C}^m$, and $\lambda\circ\tilde A$ is
holomorphic near $u_0$, so it has a power series at $u_0$ ({prf:ref}`thm-osgood-lemma`). Its coefficients are real, since they are
multiples of the partial derivatives at $u_0$, and the values of the function at real points are real. This proves the first statement. The
formula for the derivative follows from the chain rule and {prf:ref}`thm-simple-eigenvalues-are-holomorphic`(2) for the real columns
$x(u_0)$ and $y(u_0)$.

Now let $B(u)=\operatorname{adj}\big(r(A(u))1_n-A(u)\big)$. Its entries are real analytic. Let $u\in U$, $r=r(A(u))$, and $B=B(u)$. As
$r1_n-A(u)$ has the determinant $0$, {prf:ref}`thm-adjugate-inverse` gives $(r1_n-A(u))B=0$ and $B(r1_n-A(u))=0$. So every column of $B$
is a multiple of $x(u)$, and every row is a multiple of $y(u)^{\mathsf T}$, that is, $B=cx(u)y(u)^{\mathsf T}$ with $c\in\mathbb{R}$. By
{prf:ref}`prop-characteristic-polynomial`(1) for the matrix $A(u)-r1_n$ the derivative of $\chi_{A(u)}$ at $r$ is the sum of the
principal minors of $r1_n-A(u)$ with $n-1$ rows, which is $\operatorname{tr}B$. As $r$ is a simple zero, $c\neq0$. So the first column of
$B(u)$ divided by the sum of its entries is $x(u)$, and the entries of this quotient are real analytic.
:::

:::{prf:example} Stochastic matrices and populations
:label: ex-perron-frobenius

As before, $e$ is the column with all entries $1$.

1. Let $A\in M_n(\mathbb{R})$ be row stochastic ({prf:ref}`def-stochastic-matrix`). Then $Ae=e$, and $r(A)=1$ by
   {prf:ref}`cor-spectral-radius-and-row-sums`. If $A$ is irreducible, then the stationary distribution of
   {prf:ref}`thm-stationary-distributions` is $y^{\mathsf T}$ for the column $y>0$ with $y^{\mathsf T}A=y^{\mathsf T}$ and
   $y^{\mathsf T}e=1$. If $A$ is primitive, then $A^k\to ey^{\mathsf T}$, so all rows of $A^k$ converge to the stationary distribution. For
   $n=2$ let $p,q\in(0,1]$ and

   $$
   A=\begin{pmatrix}1-p&p\\q&1-q\end{pmatrix}.
   $$

   The eigenvalues are $1$ and $1-p-q$, and $y=\frac1{p+q}\binom qp$. For all $k\geq0$ we have

   $$
   A^k=ey^{\mathsf T}+(1-p-q)^k(1_2-ey^{\mathsf T}),
   $$

   since both sides agree on $e$ and on the eigenvector $\binom p{-q}$ for $1-p-q$. The matrix is primitive unless $p=q=1$.
1. In a population with three age classes let $u_k\in\mathbb{R}^3$ be the numbers of individuals in the classes at the time $k$, and let
   $u_{k+1}=Lu_k$ with

   $$
   L=\begin{pmatrix}0&4&3\\\tfrac12&0&0\\0&\tfrac14&0\end{pmatrix}.
   $$

   So the members of the second and of the third class have on average $4$ and $3$ offspring, and one half of the first class and one quarter
   of the second class reach the next class. The digraph $D(L)$ has the closed paths $1\to2\to1$ and $1\to3\to2\to1$ of the lengths $2$
   and $3$, so $L$ is irreducible and primitive. We have $\chi_L=t^3-2t-\frac38=(t-\frac32)(t^2+\frac32t+\frac14)$, and the zeros of the
   second factor are $\frac{-3\pm\sqrt5}4$. So $r(L)=\frac32$, with the eigenvectors $x=(18,6,1)^{\mathsf T}$ and $y=(1,3,2)^{\mathsf T}$,
   and $y^{\mathsf T}x=38$. For every $u_0\geq0$ with $u_0\neq0$ the population grows in the long run by the factor $\frac32$ in each step,
   and $(\tfrac23)^ku_k$ converges to $\frac{y^{\mathsf T}u_0}{38}x$. So the proportions of the age classes tend to $18:6:1$.
1. The matrix $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ is not irreducible. Its spectral radius $1$ is not a simple zero of the
   characteristic polynomial, and there is no eigenvector with positive entries. The matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ is
   irreducible with $h=2$ in {prf:ref}`thm-eigenvalues-on-the-spectral-circle`. Its eigenvalues are $1$ and $-1$, and its powers do not
   converge.
:::

% history

In a paper of 1907 Perron proved that the characteristic equation of a matrix with positive
entries has a simple positive root that is greater than the absolute values of all other roots. He
obtained this root as the limit of the quotients of corresponding entries of two consecutive
powers, and remarked that the theorem remains true for nonnegative matrices with a positive power
(Section 5, pp. 259–262 of {cite}`Perron1907`). The books of Gantmacher and Schaefer attribute the
theorem to him (Vol. 2, Chapter XIII, Section 2, p. 53 of {cite}`Gantmacher1959`; Chapter I,
Section 6, p. 19 of {cite}`Schaefer1974`). In a paper of 1912 Frobenius refers to two papers of
his own, of 1908 and 1909, in which he had developed the properties of positive matrices and
carried them over to nonnegative ones by limits (p. 456 of {cite}`Frobenius1912`). The paper of
1912 introduces irreducible matrices. It shows that the greatest nonnegative root $r$ of the
characteristic equation of such a matrix is simple (Section 4, p. 460 of {cite}`Frobenius1912`),
that the matrix has positive eigenvectors for $r$ and no nonnegative ones for other eigenvalues
(Section 7, pp. 464–465 of {cite}`Frobenius1912`), that the roots of absolute value $r$ are simple
and are $r$ times the roots of unity of an order $k$ (Section 8, pp. 466–468 of
{cite}`Frobenius1912`), and that the matrix can then be brought to the cyclic form in
{prf:ref}`thm-eigenvalues-on-the-spectral-circle`(3) (Section 9, pp. 469–470 of
{cite}`Frobenius1912`). Frobenius calls an irreducible matrix primitive if $r$ is greater than the
absolute values of all other roots, and proves that this holds if and only if some power is
positive. He notes that one direction is already at the end of Perron's paper, and derives the
other one also from the limit of $r^{-k}A^k$ (Section 6, p. 463 of {cite}`Frobenius1912`).

The proof of {prf:ref}`thm-perron-frobenius-irreducible` by the greatest value of $c(z)$, and the
comparison with complex matrices in {prf:ref}`thm-monotonicity-of-the-spectral-radius`(2), are due
to Wielandt according to Gantmacher, whose presentation we follow Vol. 2, Chapter XIII, Section 2,
pp. 54–59 of {cite}`Gantmacher1959`. The characterisation of $r$ by maxima and minima, the bounds
by the sums of the rows, and the criteria with determinants are in the same chapter (Vol. 2,
Chapter XIII, Sections 2 and 3, pp. 63–65 and 74 of {cite}`Gantmacher1959`). For a Markov chain
with an irreducible and aperiodic matrix, the convergence in {prf:ref}`ex-perron-frobenius`(1) is
the convergence theorem in the book of Levin and Peres, with a different proof (Theorem 4.9, p. 52
of {cite}`LevinPeres2017`).

% formalisation-note

The definitions of irreducible and of primitive matrices are in Mathlib, in the file `Mathlib/LinearAlgebra/Matrix/Irreducible/Defs.lean`,
and the fact that a matrix and its transpose have the same spectral radius is in `Mathlib/Analysis/Matrix/Spectrum.lean`. The other links
point to Tau Ceti (by the Tau Ceti contributors). There the theorems for nonnegative, for positive, and for irreducible matrices, the
comparison of spectral radii, the eigenvalues and the powers of primitive matrices, and the criterion for nonnegative inverses are in the
directory `TauCeti/LinearAlgebra/Matrix/PerronFrobenius`. The spectral radius in these files is the one of the matrix over the complex
numbers, with values in $[0,\infty]$. The exponentials of matrices with nonnegative entries off the diagonal are in the file
`TauCeti/Analysis/Matrix/Exponential/Metzler.lean`, and a criterion for the inverse of a difference of two matrices is in
`TauCeti/Analysis/Matrix/WeakRegularSplitting.lean`. No declaration was found for the cyclic form in
{prf:ref}`thm-eigenvalues-on-the-spectral-circle`(3) or for the criterion by determinants in {prf:ref}`thm-nonnegative-inverses`.
