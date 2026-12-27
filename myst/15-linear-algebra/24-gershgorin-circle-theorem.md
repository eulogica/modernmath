(sec-gershgorin-circle-theorem)=
# Gershgorin's circle theorem and dominant diagonals

Gershgorin's circle theorem says that every eigenvalue of a square matrix lies in one of the discs whose centres are the diagonal entries
and whose radii are the sums of the absolute values of the other entries in the same row. So a few additions give bounds for all
eigenvalues. The theorem is another form of a criterion for invertibility: a matrix is invertible if in every row the absolute value of
the diagonal entry is greater than the sum of the absolute values of the other entries. For example, the complex eigenvalues of the matrix
with the rows $(5,1,2)$, $(0,4,1)$, and $(1,-1,7)$ lie in the discs with the centres $5$, $4$, $7$ and the radii $3$, $1$, $2$. The number
$0$ is in none of these discs, so the matrix is invertible, and all its eigenvalues have real parts between $2$ and $9$.

This page contains the criterion for invertibility ({prf:ref}`thm-strictly-diagonally-dominant-matrices`), a version in which some of
the inequalities need not be strict ({prf:ref}`thm-weakly-diagonally-dominant-matrices`), the circle theorem for rows, for columns, for
scaled matrices, and for non-Archimedean absolute values ({prf:ref}`thm-gershgorin-circle-theorem`), the number of the eigenvalues in a
union of discs that is disjoint from the other discs ({prf:ref}`thm-eigenvalues-in-separated-gershgorin-discs`), examples in which
these results are applied ({prf:ref}`ex-gershgorin-discs`), and the determinant and the adjugate of a matrix over an ordered ring whose
entries off the diagonal are not positive ({prf:ref}`thm-nonpositive-entries-off-the-diagonal`).

**Conventions.** The notation for matrices and determinants is that of the page Determinants ([](#sec-determinants)), and
$n\geq0$ is an integer. Absolute values on fields are those of {prf:ref}`def-absolute-value`; the field need not be complete, and
the fields $\mathbb{R}$ and $\mathbb{C}$ have the usual absolute value. An empty sum is $0$, an empty product is $1$, and the maximum of
an empty set of absolute values is $0$. A *disc* in a field with an absolute value is a set $\{x:|x-c|\leq r\}$ with a real number
$r\geq0$; so discs are closed, and a disc of radius $0$ is a point.

(sec-dominant-diagonals)=
## Matrices with a dominant diagonal

:::{prf:theorem} Strictly diagonally dominant matrices
:label: thm-strictly-diagonally-dominant-matrices

Let $K$ be a field with an absolute value $|\cdot|$, and let $A=(a_{ij})\in M_n(K)$.

1. If $|a_{ii}|>\sum_{j\neq i}|a_{ij}|$ for every $i$, or if $|a_{jj}|>\sum_{i\neq j}|a_{ij}|$ for every $j$, then $\det A\neq0$. So
   $A$ is invertible.
1. Let the absolute value be non-Archimedean. If $|a_{ii}|>\max_{j\neq i}|a_{ij}|$ for every $i$, or if
   $|a_{jj}|>\max_{i\neq j}|a_{ij}|$ for every $j$, then $|\det A|=|a_{11}a_{22}\cdots a_{nn}|\neq0$. So $A$ is invertible.
:::

:::{prf:proof}
The conditions on the columns of $A$ are the conditions on the rows of $A^{\mathsf T}$, and $\det A^{\mathsf T}=\det A$ by
{prf:ref}`prop-determinant-transpose`. So it is enough to consider the rows. A matrix over a field is invertible if and only if its
determinant is not $0$ ({prf:ref}`cor-invertible-matrices`(1)).

(1) Suppose that $\det A=0$. By {prf:ref}`cor-invertible-matrices`(2) there is $x\in K^n$ with $x\neq0$ and $Ax=0$. Let $i$ be an
index for which $|x_i|$ is as large as possible. Then $|x_i|>0$. From $a_{ii}x_i=-\sum_{j\neq i}a_{ij}x_j$ we get

$$
|a_{ii}||x_i|\leq\sum_{j\neq i}|a_{ij}||x_j|\leq\Bigl(\sum_{j\neq i}|a_{ij}|\Bigr)|x_i|<|a_{ii}||x_i|,
$$

a contradiction.

(2) All $|a_{ii}|$ are positive. Let $\sigma\in S_n$ be different from the identity. If $\sigma(j)=j$, then
$|a_{\sigma(j)j}|=|a_{\sigma(j)\sigma(j)}|$. If $\sigma(j)\neq j$, then $|a_{\sigma(j)j}|<|a_{\sigma(j)\sigma(j)}|$ by the assumption on
the row $\sigma(j)$, and there is at least one such $j$. Therefore

$$
|a_{\sigma(1)1}a_{\sigma(2)2}\cdots a_{\sigma(n)n}|<\prod_{j=1}^n|a_{\sigma(j)\sigma(j)}|=|a_{11}a_{22}\cdots a_{nn}|.
$$

So the Leibniz formula gives $\det A=b+c$ with $b=a_{11}a_{22}\cdots a_{nn}\neq0$ and $|c|<|b|$, because the absolute value of a sum is at
most the maximum of the absolute values of the summands. Then $|b+c|\leq|b|$ and $|b|\leq\max\{|b+c|,|c|\}$, and this maximum is $|b+c|$
because $|c|<|b|$. Hence $|\det A|=|b|$.
:::

A matrix that satisfies the first condition in (1) is called *strictly diagonally dominant by rows*; if it satisfies the second one,
it is strictly diagonally dominant by columns. The matrix with the rows $(1,1)$ and $(1,1)$ shows that the strict inequality cannot be
replaced by $\geq$. The statement is about matrices over a field: the matrix $(2)\in M_1(\mathbb{Z})$ is strictly diagonally dominant and
is not invertible over $\mathbb{Z}$.

For $K=\mathbb{R}$ the determinant of a strictly diagonally dominant matrix has the same sign as $a_{11}a_{22}\cdots a_{nn}$. For
$0\leq t\leq1$ the matrix with the diagonal entries $a_{ii}$ and the entries $ta_{ij}$ for $i\neq j$ is strictly diagonally dominant too.
So its determinant, which is a continuous function of $t$, has no zero for $0\leq t\leq1$. Hence it has the same sign for $t=0$, where it
is $a_{11}a_{22}\cdots a_{nn}$, and for $t=1$, where it is $\det A$.

:::{prf:theorem} Weakly diagonally dominant matrices
:label: thm-weakly-diagonally-dominant-matrices

Let $K$ be a field with an absolute value $|\cdot|$, and let $A=(a_{ij})\in M_n(K)$ be a matrix with

$$
|a_{ii}|\geq\sum_{j\neq i}|a_{ij}|\qquad(i=1,\dots,n).
$$

Let $T$ be the set of all $i$ for which this inequality is strict.

1. Suppose that for every $i\in\{1,\dots,n\}$ there are an integer $r\geq0$ and indices $i=i_0,i_1,\dots,i_r$ such that $i_r\in T$ and
   $a_{i_{s-1}i_s}\neq0$ for $s=1,\dots,r$. Then $\det A\neq0$.
1. Suppose that $T$ is not empty and that $A$ is *irreducible*: there is no set $I\subseteq\{1,\dots,n\}$ with
   $\emptyset\neq I\neq\{1,\dots,n\}$ and $a_{ij}=0$ for all $i\in I$ and $j\notin I$. Then $\det A\neq0$.
:::

:::{prf:proof}
(1) Suppose that $\det A=0$. By {prf:ref}`cor-invertible-matrices`(2) there is $x\in K^n$ with $x\neq0$ and $Ax=0$. Let $m>0$ be the
largest of the numbers $|x_1|,\dots,|x_n|$, and let $I$ be the set of all $i$ with $|x_i|=m$. For $i\in I$ we have

$$
|a_{ii}|m=\Bigl|\sum_{j\neq i}a_{ij}x_j\Bigr|\leq\sum_{j\neq i}|a_{ij}||x_j|\leq\sum_{j\neq i}|a_{ij}|m\leq|a_{ii}|m.
$$

So equality holds everywhere. The last equality says that $i\notin T$. The equality before it says that the sum of the numbers
$|a_{ij}|(m-|x_j|)\geq0$ over all $j\neq i$ is $0$. So all of them are $0$, and $a_{ij}=0$ for all $j\notin I$. Now start with $i_0\in I$
and take indices $i_0,\dots,i_r$ as in the assumption. If $i_{s-1}\in I$, then $i_s\in I$ because $a_{i_{s-1}i_s}\neq0$. So $i_r\in I$,
and therefore $i_r\notin T$, a contradiction.

(2) Let $i\in\{1,\dots,n\}$, and let $I$ be the set of all indices $i_r$ that can be reached from $i_0=i$ by indices $i_0,\dots,i_r$ with
$r\geq0$ and $a_{i_{s-1}i_s}\neq0$ for $s=1,\dots,r$. Then $i\in I$. If $k\in I$ and $a_{kl}\neq0$, then $l\in I$. So $a_{kl}=0$ for all
$k\in I$ and $l\notin I$. As $A$ is irreducible, $I=\{1,\dots,n\}$, and $I$ contains an element of $T$. So the assumption of (1) is
satisfied.
:::

For $n\geq2$ the condition in (2) says that the matrix with the entries $|a_{ij}|$ is irreducible in the sense of
{prf:ref}`def-irreducible-matrix`, by {prf:ref}`prop-irreducible-matrix-partition`. For the sums over the columns the same
statements hold with $A^{\mathsf T}$ in place of $A$. The matrix $A^{\mathsf T}$ is irreducible if and only if $A$ is, because one can
replace $I$ by its complement. A strict inequality in one row is not enough in (2) if $A$ is not irreducible. The matrix with the rows
$(1,1,0)$, $(1,1,0)$, and $(0,0,1)$ has the determinant $0$, and the third row has the strict inequality. If the absolute value is
non-Archimedean, the sum cannot be replaced by the maximum in this theorem. For the $p$-adic absolute value on $\mathbb{Q}$ the matrix
with the rows $(1,p,p)$, $(1,1,1)$, and $(1,1,1)$ is irreducible, it satisfies $|a_{ii}|\geq\max_{j\neq i}|a_{ij}|$ for all $i$ with a
strict inequality for $i=1$, and its determinant is $0$.

(sec-gershgorin-discs)=
## Discs that contain the eigenvalues

:::{prf:theorem} Gershgorin's circle theorem for rows, columns, and scaled matrices
:label: thm-gershgorin-circle-theorem

Let $K$ be a field with an absolute value $|\cdot|$, let $A=(a_{ij})\in M_n(K)$, let $\lambda\in K$ be an eigenvalue of $A$, and let
$m\geq1$ be the dimension of the eigenspace $\{x\in K^n:Ax=\lambda x\}$.

1. At least $m$ of the indices $i=1,\dots,n$ satisfy $|\lambda-a_{ii}|\leq\sum_{j\neq i}|a_{ij}|$.
1. At least $m$ of the indices $j=1,\dots,n$ satisfy $|\lambda-a_{jj}|\leq\sum_{i\neq j}|a_{ij}|$.
1. Let $d_1,\dots,d_n\in K$ be different from $0$. At least $m$ of the indices $i=1,\dots,n$ satisfy

   $$
   |\lambda-a_{ii}|\leq\frac1{|d_i|}\sum_{j\neq i}|a_{ij}||d_j|.
   $$
1. If the absolute value is non-Archimedean, then at least $m$ of the indices $i=1,\dots,n$ satisfy
   $|\lambda-a_{ii}|\leq\max_{j\neq i}|a_{ij}|$, and at least $m$ of the indices $j=1,\dots,n$ satisfy
   $|\lambda-a_{jj}|\leq\max_{i\neq j}|a_{ij}|$.
:::

:::{prf:proof}
Let $B=A-\lambda1_n$. The eigenspace is the kernel of the map $x\mapsto Bx$, and the image of this map has the dimension
$\operatorname{rank}B$. So $m=n-\operatorname{rank}B$ by {prf:ref}`thm-rank-nullity`.

(1) Let $J$ be the set of all $i$ with $|\lambda-a_{ii}|>\sum_{j\neq i}|a_{ij}|$, let $k$ be the number of its elements, and let
$B_J\in M_k(K)$ be the matrix of the entries of $B$ in the rows and columns with indices in $J$. For $i\in J$ the sum of the numbers
$|a_{ij}|$ over all $j\in J$ with $j\neq i$ is at most $\sum_{j\neq i}|a_{ij}|$, and so it is smaller than $|a_{ii}-\lambda|$. Hence
$\det B_J\neq0$ by {prf:ref}`thm-strictly-diagonally-dominant-matrices`(1), and $\operatorname{rank}B\geq k$ by
{prf:ref}`prop-rank-and-minors`. So $m\leq n-k$, and $n-k$ is the number of the indices that satisfy the inequality in (1).

(2) The matrix $B^{\mathsf T}=A^{\mathsf T}-\lambda1_n$ has the same rank as $B$ by {prf:ref}`thm-row-rank-column-rank`. So the
eigenspace of $A^{\mathsf T}$ for $\lambda$ has the dimension $m$, too. Apply (1) to $A^{\mathsf T}$.

(3) Let $D$ be the diagonal matrix with the diagonal entries $d_1,\dots,d_n$. The entries of $D^{-1}AD$ are $d_i^{-1}a_{ij}d_j$, and the
diagonal entries are $a_{ii}$. The map $x\mapsto D^{-1}x$ is an isomorphism from the eigenspace of $A$ for $\lambda$ to that of
$D^{-1}AD$. Apply (1) to $D^{-1}AD$.

(4) The proofs of (1) and (2) apply with maxima in place of the sums and {prf:ref}`thm-strictly-diagonally-dominant-matrices`(2) in
place of {prf:ref}`thm-strictly-diagonally-dominant-matrices`(1).
:::

The disc $\{x\in K:|x-a_{ii}|\leq\sum_{j\neq i}|a_{ij}|\}$ is the *Gershgorin disc* of the $i$-th row. By (1) every eigenvalue lies
in at least one of these discs. In particular $|\lambda|\leq\max_i\sum_j|a_{ij}|$. For $K=\mathbb{R}$ and for $K=\mathbb{C}$ all positive
real numbers can be used as $|d_i|$ in (3). For $\lambda=0$ the theorem gives back that the matrices in
{prf:ref}`thm-strictly-diagonally-dominant-matrices` are invertible.

The theorem is a statement on the eigenvalues in $K$. For the eigenvalues in a larger field $L$ one can apply it to $L$ if $|\cdot|$ is
the restriction of an absolute value on $L$. For example, it applies to the complex eigenvalues of a rational matrix. If $K$ is complete
for a non-Archimedean absolute value, then it applies to the eigenvalues in an algebraic closure of $K$, by
{prf:ref}`thm-extension-of-complete-absolute-values`(2).

For the $p$-adic absolute value on $\mathbb{Q}$ item (4) is a statement on congruences. If the entries of $A$ are integers and all entries
off the diagonal are divisible by $p^k$, then every eigenvalue in $\mathbb{Z}$ is congruent to one of the diagonal entries modulo $p^k$.
For example, the matrix with the rows $(1,9)$ and $(9,1)$ has the eigenvalues $10$ and $-8$, and both are congruent to $1$ modulo $9$. For
a modulus that is not a power of a prime number this is false in general. The matrix with the rows $(0,6)$ and $(12,1)$ has the
eigenvalues $9$ and $-8$, which are congruent to $3$ and $4$ modulo $6$, and its diagonal entries are $0$ and $1$.

If $A$ is irreducible in the sense of {prf:ref}`thm-weakly-diagonally-dominant-matrices`, then so is $A-\lambda1_n$. It follows from
that theorem that an eigenvalue $\lambda$ of an irreducible matrix $A$ with $|\lambda-a_{ii}|\geq\sum_{j\neq i}|a_{ij}|$ for all $i$
satisfies $|\lambda-a_{ii}|=\sum_{j\neq i}|a_{ij}|$ for all $i$. So for $K=\mathbb{C}$ an eigenvalue of an irreducible matrix that is not
in the interior of any of the discs lies on the boundary of each of them.

:::{prf:theorem} Numbers of eigenvalues in separated discs
:label: thm-eigenvalues-in-separated-gershgorin-discs

 Let $A=(a_{ij})\in M_n(\mathbb{C})$. For $i=1,\dots,n$ let
  $r_i=\sum_{j\neq i}|a_{ij}|$ and $D_i=\{z\in\mathbb{C}:|z-a_{ii}|\leq r_i\}$.

1. Let $I\subseteq\{1,\dots,n\}$ be a set with $k$ elements such that the sets $U=\bigcup_{i\in I}D_i$ and $V=\bigcup_{i\notin I}D_i$
   are disjoint. Then $U$ contains exactly $k$ zeros of the characteristic polynomial $\chi_A$, and $V$ contains exactly $n-k$, if every
   zero is counted with its multiplicity.
1. Let the entries of $A$ be real, and let $i$ be an index such that $D_i$ is disjoint from $D_j$ for all $j\neq i$. Then $D_i$
   contains exactly one eigenvalue of $A$. It is a real number and a simple zero of $\chi_A$.
1. Statements (1) and (2) are also true if $r_i$ is replaced for all $i$ by $\sum_{j\neq i}|a_{ji}|$, or for all $i$ by
   $d_i^{-1}\sum_{j\neq i}|a_{ij}|d_j$ with fixed real numbers $d_1,\dots,d_n>0$.
:::

:::{prf:proof}
(1) Let
  $n\geq1$. For $0\leq t\leq1$ let $A_t$ be the matrix with the diagonal entries $a_{ii}$ and the entries $ta_{ij}$ for $i\neq j$. The
  characteristic polynomial of $A_t$ is monic of degree $n$ ({prf:ref}`prop-characteristic-polynomial`(1)), so it is a product of $n$
  factors $X-z$ with $z\in\mathbb{C}$ by {prf:ref}`thm-fundamental-theorem-algebra`. Its zeros are the eigenvalues of $A_t$ by
  {prf:ref}`thm-eigenvalues-as-zeros`(1). For every zero $z$ there is an $i$ with $|z-a_{ii}|\leq tr_i\leq r_i$, by
  {prf:ref}`thm-gershgorin-circle-theorem`(1). So all zeros lie in $U\cup V$. Let $\nu(t)$ be the number of the zeros in $U$, with
  multiplicities. Then $n-\nu(t)$ is the number of those in $V$. As $A_0$ is a diagonal matrix, its characteristic polynomial is
  $(X-a_{11})\cdots(X-a_{nn})$, and $\nu(0)=k$. We have to show that $\nu(1)=k$.

First we show the following. Let $(t_q)$ be a sequence in $[0,1]$ that converges to $t$. Then $\nu(t_q)=\nu(t)$ for some $q$. We may pass
to a subsequence, and since $\nu$ has only finitely many values, we may assume that $\nu(t_q)=c$ for all $q$. Let $z_{q1},\dots,z_{qn}$ be
the zeros of the characteristic polynomial of $A_{t_q}$, each as often as its multiplicity says, in such an order that
$z_{q1},\dots,z_{qc}$ are in $U$ and the others are in $V$. The sets $U$ and $V$ are finite unions of discs, so they are closed and
bounded. So the set of all $(w_1,\dots,w_n)\in\mathbb{C}^n$ with $w_j\in U$ for $j\leq c$ and $w_j\in V$ for $j>c$ is closed and bounded
in $\mathbb{C}^n=\mathbb{R}^{2n}$, and every sequence in it has a subsequence with a limit in it, by {prf:ref}`thm-heine-borel`(3) and
{prf:ref}`thm-compact-metric-spaces`. Hence we may assume that $z_{qj}$ converges to a number $w_j$ for every $j$, with $w_j\in U$ for
$j\leq c$ and $w_j\in V$ for $j>c$. The coefficients of the characteristic polynomial of $A_{t_q}$ are polynomials in $t_q$, so they
converge to the coefficients of the characteristic polynomial of $A_t$. They are also polynomials in $z_{q1},\dots,z_{qn}$, so they
converge to the coefficients of $(X-w_1)\cdots(X-w_n)$. So this product is the characteristic polynomial of $A_t$. As $U$ and $V$ are
disjoint, $\nu(t)=c$.

It follows that the set of all $t\in[0,1]$ with $\nu(t)=k$ is closed, and so is the set of all $t\in[0,1]$ with $\nu(t)\neq k$. These sets
are disjoint, their union is $[0,1]$, and the first one contains $0$. As $[0,1]$ is connected ({prf:ref}`thm-connected-subsets-line`),
the second one is empty, and $\nu(1)=k$. For $n=0$ all numbers in (1) are $0$.

(2) By (1) with $I=\{i\}$ the disc $D_i$ contains exactly one zero $\lambda$ of $\chi_A$, and it is simple. The coefficients of $\chi_A$
are real, so the complex conjugate $\bar\lambda$ is a zero, too. As $a_{ii}$ is real, $|\bar\lambda-a_{ii}|=|\lambda-a_{ii}|$, and so
$\bar\lambda\in D_i$. Hence $\bar\lambda=\lambda$.

(3) The numbers $\sum_{j\neq i}|a_{ji}|$ are the numbers $r_i$ for the matrix $A^{\mathsf T}$, which has the same diagonal and the same
characteristic polynomial as $A$ ({prf:ref}`prop-characteristic-polynomial`(2)). The numbers $d_i^{-1}\sum_{j\neq i}|a_{ij}|d_j$
are the numbers $r_i$ for $D^{-1}AD$, where $D$ is the diagonal matrix with the diagonal entries $d_1,\dots,d_n$. This matrix also has the
same diagonal and the same characteristic polynomial as $A$ ({prf:ref}`def-characteristic-polynomial-endomorphism`), and it is real
if $A$ is. Apply (1) and (2) to these matrices.
:::

If the discs $D_1,\dots,D_n$ are pairwise disjoint, then $A$ has $n$ distinct eigenvalues, so it is diagonalisable over $\mathbb{C}$ by
{prf:ref}`thm-diagonalisable-endomorphisms`. If in addition $A$ is real, then all eigenvalues are real, and $A$ is diagonalisable over
$\mathbb{R}$.

:::{prf:example} Discs without eigenvalues, scaling, and the boundary of the discs
:label: ex-gershgorin-discs

1. The matrix with the rows $(1,-1)$ and $(2,-1)$ has the characteristic polynomial $X^2+1$ and the eigenvalues $i$ and $-i$ in
   $\mathbb{C}$. The disc of the first row has the centre $1$ and the radius $1$. It contains no eigenvalue, since $|\pm i-1|=\sqrt2$. The
   disc of the second row has the centre $-1$ and the radius $2$ and contains both eigenvalues. So a disc that meets other discs need not
   contain an eigenvalue.
1. Let

   $$
   A=\begin{pmatrix}2&0&1\\4&7&8\\1&1&16\end{pmatrix}.
   $$

   The discs of the rows have the centres $2$, $7$, $16$ and the radii $1$, $12$, $2$, and the discs of the columns have the same centres
   and the radii $5$, $1$, $9$. In both cases the second disc meets the first and the third one, and $0$ lies in one of the discs. So these
   discs do not show that $A$ is invertible or that its eigenvalues are real. But for $d_1=1$, $d_2=4$, and $d_3=1$ the radii in
   {prf:ref}`thm-gershgorin-circle-theorem`(3) are

   $$
   \tfrac11(0\cdot4+1\cdot1)=1,\qquad\tfrac14(4\cdot1+8\cdot1)=3,\qquad\tfrac11(1\cdot1+1\cdot4)=5.
   $$

   The discs with the centres $2$, $7$, $16$ and the radii $1$, $3$, $5$ are pairwise disjoint, because the distances of the centres are
   $5>1+3$, $9>3+5$, and $14>1+5$. By {prf:ref}`thm-eigenvalues-in-separated-gershgorin-discs` the matrix $A$ has three real
   eigenvalues, one in each of the intervals $[1,3]$, $[4,10]$, and $[11,21]$. So $A$ is diagonalisable over $\mathbb{R}$, and it is
   invertible. The characteristic polynomial $X^3-25X^2+149X-205$ confirms this: its values at $1$, $3$, $4$, $10$, $11$, and $21$ are
   $-80$, $44$, $55$, $-215$, $-260$, and $1160$, so it changes its sign in each of the three intervals.
1. For $n\geq1$ let $L_n\in M_n(\mathbb{C})$ be the matrix with the entry $2$ at $(i,i)$, the entry $-1$ at $(i,j)$ if $|i-j|=1$, and
   the entry $0$ if $|i-j|\geq2$. The sums $r_i$ of the absolute values of the entries off the diagonal are at most $2$, and $r_1\leq1$. So
   every eigenvalue $\lambda$ satisfies $|\lambda-2|\leq2$. Here equality is impossible. For if $|\lambda-2|=2$, then the matrix
   $L_n-\lambda1_n$ satisfies $|2-\lambda|\geq r_i$ for all $i$, with a strict inequality for $i=1$. From each $i$ the indices
   $i,i-1,\dots,1$ lead to $1$, and the entries at $(i,i-1),\dots,(2,1)$ are not $0$. So $\det(L_n-\lambda1_n)\neq0$ by
   {prf:ref}`thm-weakly-diagonally-dominant-matrices`(1), and $\lambda$ is not an eigenvalue. Hence $|\lambda-2|<2$ for every eigenvalue
   $\lambda$ of $L_n$. In particular $L_n$ is invertible, although it is not strictly diagonally dominant for $n\geq3$. The Laplace
   expansion along the first row, and then along the first column of the second minor, gives $\det L_n=2\det L_{n-1}-\det L_{n-2}$ for
   $n\geq2$, where $\det L_0=1$, and it follows by induction that $\det L_n=n+1$.
:::

The matrix $L_n$ is the Cartan matrix of the root system $A_n$ ({prf:ref}`ex-classical-cartan-matrices`(1)).

(sec-nonpositive-entries-off-the-diagonal)=
## Matrices with nonpositive entries off the diagonal

If a real matrix has only entries $\leq0$ off the diagonal and all sums of its rows are positive, then it is strictly diagonally dominant
and has positive diagonal entries. So its determinant is positive. For such matrices there is another proof, which uses only the order and
so applies to ordered rings. It also gives the signs of the entries of the adjugate and a lower bound for the determinant.

:::{prf:theorem} Matrices with nonpositive entries off the diagonal
:label: thm-nonpositive-entries-off-the-diagonal

Let $S$ be a commutative ring with $1\neq0$ and with a strict total order, that is, a total order such that $a<b$ implies $a+c<b+c$ for
all $c\in S$ and $ac<bc$ for all $c\in S$ with $c>0$. Let $A=(a_{ij})\in M_n(S)$ be a matrix with $a_{ij}\leq0$ for all $i\neq j$. Let
$s_1,\dots,s_n$ be the sums of the entries in the rows of $A$, or let $s_1,\dots,s_n$ be the sums of the entries in the columns of $A$.

1. If $s_i\geq0$ for all $i$, then $\det A\geq s_1s_2\cdots s_n$. In particular $\det A\geq0$, and $\det A>0$ if $s_i>0$ for all $i$.
1. If $s_i>0$ for all $i$, then all entries of $\operatorname{adj}(A)$ are $\geq0$, and every $x\in S^n$ for which all coordinates of
   $Ax$ are $\geq0$ has only coordinates $\geq0$.
1. If $S$ is a field and $s_i>0$ for all $i$, then $A$ is invertible, and all entries of $A^{-1}$ are $\geq0$.
:::

:::{prf:proof}
Products of positive elements are positive, and sums and products of elements $\geq0$ are $\geq0$. As $1=1^2=(-1)^2$ and
  $1\neq0$, we have $1>0$.

(1) By {prf:ref}`prop-determinant-transpose` we may assume that $s_i$ is the sum of the $i$-th row. We use induction on $n$. For
$n=0$ both sides are $1$. Let $n\geq1$, and let $B=(b_{ij})$ be the matrix that we get from $A$ if we subtract $s_i$ from $a_{ii}$ for
every $i$. So every row of $B$ has the sum $0$. The $i$-th row of $A$ is the sum of the $i$-th row of $B$ and of $s_i$ times the $i$-th
row of $1_n$. The determinant is linear in every row ({prf:ref}`thm-determinant-alternating-form`(1)), so

$$
\det A=\sum_{J\subseteq\{1,\dots,n\}}\Bigl(\prod_{i\in J}s_i\Bigr)\det B^{(J)},
$$

where the $i$-th row of $B^{(J)}$ is that of $1_n$ for $i\in J$ and that of $B$ for $i\notin J$. Let $J'$ be the complement of $J$, and
let $B_{J'}$ be the matrix of the entries $b_{ij}$ with $i,j\in J'$. If we apply one permutation to the rows and to the columns, the
determinant does not change, and so $\det B^{(J)}=\det B_{J'}$ by {prf:ref}`prop-determinant-rules`(1) and (3).

For $J=\{1,\dots,n\}$ the summand is $s_1s_2\cdots s_n$. For $J=\emptyset$ the summand is $\det B$. It is $0$, because by
{prf:ref}`prop-determinant-rules`(1) it does not change if we add all other columns to the first one, and the first column is then
$0$. Let $J$ be another set. The entries of $B_{J'}$ off the diagonal are $\leq0$, and for $i\in J'$ the sum of its row with the index $i$
is

$$
\sum_{j\in J'}b_{ij}=-\sum_{j\in J}b_{ij}=-\sum_{j\in J}a_{ij}\geq0,
$$

because $i\notin J$. By the induction hypothesis $\det B_{J'}$ is at least the product of these sums, so it is $\geq0$, and the summand is
$\geq0$. This proves the inequality.

(2) First let $s_i$ be the sum of the $i$-th row for every $i$. Suppose that all coordinates of $Ax$ are $\geq0$ and that $x$ has a
negative coordinate. Let $x_i$ be a smallest coordinate of $x$. Then $x_i<0$, and the $i$-th coordinate of $Ax$ is

$$
\sum_{j=1}^na_{ij}x_j=s_ix_i+\sum_{j\neq i}a_{ij}(x_j-x_i)\leq s_ix_i<0,
$$

a contradiction. This proves the second statement. Let $y$ be the $j$-th column of $\operatorname{adj}(A)$. By
{prf:ref}`thm-adjugate-inverse` the $j$-th coordinate of $Ay$ is $\det A$ and the others are $0$. So all coordinates of $Ay$ are
$\geq0$ by (1), and it follows that all coordinates of $y$ are $\geq0$.

Now let the $s_i$ be the sums of the columns. Then the first statement is true for $A^{\mathsf T}$. By {prf:ref}`def-adjugate` and
{prf:ref}`prop-determinant-transpose` the matrix $\operatorname{adj}(A^{\mathsf T})$ is the transpose of $\operatorname{adj}(A)$.
So all entries of $\operatorname{adj}(A)$ are $\geq0$. If all coordinates of $Ax$ are $\geq0$, then so are those of
$\operatorname{adj}(A)Ax=\det(A)x$. Since $\det A>0$ by (1), no coordinate of $x$ is negative.

(3) By (1) and {prf:ref}`cor-invertible-matrices`(1) the matrix $A$ is invertible, and $A^{-1}=\det(A)^{-1}\operatorname{adj}(A)$.
The inverse of a positive element of $S$ is positive, because the product of the two elements is $1>0$. So the statement follows from (2).
:::

By {prf:ref}`lem-strict-order` a ring $S$ as in the theorem has no zero divisors. The assumption that the order is strict is needed. Let
$S=\mathbb{R}[\varepsilon]$ with $\varepsilon^2=0$ and $\varepsilon\neq0$, where $a+b\varepsilon>0$ means that $a>0$, or $a=0$ and $b>0$.
The diagonal matrix in $M_2(S)$ with the diagonal entries $\varepsilon$ and $\varepsilon$ has the row sums $\varepsilon>0$ and the
determinant $0$, so the last statement in (1) is false for it. If $S$ is not a field, then $A$ need not be invertible in $M_n(S)$, as the
matrix $(2)\in M_1(\mathbb{Z})$ shows.

The theorem can also be applied after a multiplication of the columns by positive elements. Let $a_{ij}\leq0$ for $i\neq j$, and let
$u_1,\dots,u_n\in S$ be positive elements with $\sum_ja_{ij}u_j>0$ for all $i$. The matrix with the entries $a_{ij}u_j$ has the
determinant $u_1\cdots u_n\det A$. By (1) it is positive, and so $\det A>0$. If $S$ is a field, then all entries of $A^{-1}$ are $\geq0$,
because the inverse of the matrix with the entries $a_{ij}u_j$ arises from $A^{-1}$ by the multiplication of the $i$-th row by $u_i^{-1}$
for every $i$. For example, let $a_{ij}$ be the entries of the real matrix $L_n$ of {prf:ref}`ex-gershgorin-discs`(3). For $n\geq3$ the
sum of the first row and that of the last row are $1$, and the sums of the other rows are $0$. So (2) and (3) do not apply to $L_n$
itself. But for $u_j=j(n+1-j)$ all sums $\sum_ja_{ij}u_j$ are $2$. So the inverse of $L_n$ has only entries $\geq0$.

Real matrices with entries $\leq0$ off the diagonal are called *$Z$-matrices*, and an invertible $Z$-matrix whose inverse has only
entries $\geq0$ is called a *nonsingular $M$-matrix*.

% history

In 1881 Lucien Lévy considered a system of conductors in electrostatics. To show that the charges determine the distribution of
electricity, he proved that a determinant is not zero if the entries on the diagonal are negative, the other entries are positive, and the
sum of the entries of every row is negative. He expanded the determinant in the sums of the rows and found that all terms have the same
sign (pp. 707–708 of {cite}`Levy1881`). Desplanques, then a pupil at the École préparatoire de Sainte-Barbe, generalised this in 1887 to all
real matrices that are strictly diagonally dominant by rows. His proof, with an unknown of largest absolute value, is the one on this
page. A remark with the initials L. L. adds the statement on the sign of the determinant (pp. 12–13 of {cite}`Desplanques1887`). Hadamard used
the same argument for a boundary value problem in lectures that appeared in 1903 (pp. 13–14 of {cite}`Hadamard1903`). The article of Schneider
on the work of Olga Taussky-Todd states the theorem for complex matrices and tells its history (pp. 200–203 of {cite}`Schneider1977Taussky`).

Minkowski proved in 1900, in a paper that is reprinted in his collected works, that the determinant of a real matrix is positive if all
entries off the diagonal are negative and all sums of rows are positive. His proof is the expansion in the sums of the rows, in which all
terms are $\geq0$ and one term is the product of these sums (vol. I, Hilfssatz, pp. 316–317 of {cite}`Minkowski1911`). The proof of
{prf:ref}`thm-nonpositive-entries-off-the-diagonal`(1) follows it. He applied the result to the logarithms of the absolute values of
units in a number field, for a simple construction of a system of independent units (vol. I, p. 317 of {cite}`Minkowski1911`); compare
Dirichlet's unit theorem ([](#sec-dirichlet-unit-theorem)). Ostrowski studied in 1937 determinants with entries $\leq0$ off the
diagonal, entries $\geq0$ on the diagonal, and principal minors $\geq0$, which he called $M$-determinants. He showed that the minors in
their adjugates, taken with their signs, are $\geq0$ and that linear equations with such a matrix, a right-hand side $\geq0$, and a
determinant that is not $0$ have a solution $\geq0$ (p. 69 and Satz II, p. 71 of {cite}`Ostrowski1937`). According to Ostrowski, Besicovitch
had given another proof of the theorem of Minkowski in 1918 and had proved the statement on linear equations in the case in which all sums
of rows are $\geq0$ (p. 73, footnote 4 of {cite}`Ostrowski1937`). Ostrowski also has a sharper lower bound for the determinant of a real matrix
with positive entries on the diagonal, entries $\leq0$ off the diagonal, and sums of rows $\geq0$. Let $q_1\geq\dots\geq q_n$ be the
quotients of $\sum_{j\neq i}|a_{ij}|$ by $a_{ii}$ in decreasing order. Then the quotient of $\det A$ by $a_{11}\cdots a_{nn}$ is at least
the product of the numbers $1-q_{2k-1}q_{2k}$ for all $k\geq1$ with $2k\leq n$ (pp. 75–76 and Satz VI, (18), p. 76 of {cite}`Ostrowski1937`).
For these matrices the bound in {prf:ref}`thm-nonpositive-entries-off-the-diagonal`(1) follows from this, because $1-ab\geq(1-a)(1-b)$
for $0\leq a,b\leq1$. The name $Z$-matrix is used, for example, by Azimzadeh and Forsyth
(Definitions 3.3 and 3.4, p. 6 of {cite}`AzimzadehForsyth2016`).

The article of Gershgorin, whose name is written Gerschgorin there, appeared in 1931. It contains the theorem on the discs of the rows,
the number of the eigenvalues in a connected set of discs that is separated from the others, the consequence for real matrices, the discs
of the columns, and the use of a diagonal matrix with two different entries (pp. 751–753 of {cite}`Gerschgorin1931`). It begins with a theorem
for matrices in which the inequality $|a_{ii}|\geq\sum_{j\neq i}|a_{ij}|$ holds for all $i$ and is strict for one $i$
(Satz I, p. 750 of {cite}`Gerschgorin1931`). This is true for irreducible matrices, but not in general, as the example after
{prf:ref}`thm-weakly-diagonally-dominant-matrices` shows; Schneider points out that the assumption is missing
(p. 203 of {cite}`Schneider1977Taussky`). The circle theorem needs only the case in which all inequalities are strict. According to Schneider,
the circle theorem was apparently known to Schur, and it was stated and proved in 1931 by Rohrbach in the course of a proof of Minkowski's
theorem that is attributed to Schur (p. 203 of {cite}`Schneider1977Taussky`). Stein proved in 1952 that an eigenvalue with $m$ linearly
independent eigenvectors lies in at least $m$ of the discs (Theorem C, p. 59 of {cite}`Stein1952`). Taussky had treated the cases $m=2$ and
$m=n-1$ in 1951 (Theorems 3 and 4, p. 125 of {cite}`Taussky1951`).

For real matrices with entries $\leq0$ off the diagonal, {prf:ref}`thm-weakly-diagonally-dominant-matrices`(2) appears in a work of
Markov of 1908 on sums of random variables that form a chain, which was translated into German in 1912. He considers a determinant with
such entries and with sums of columns $\geq0$. He shows that it is not negative, and that it is $0$ only if all these sums are $0$, or if
some entries off the diagonal are $0$ and the determinant becomes a product of determinants of the same kind, one of which has only sums
of columns $0$ (Anhang II, p. 294 of {cite}`Markoff1912`). Ostrowski states the theorem of Markov for rows and for irreducible determinants of
this kind: such a determinant is $0$ if and only if all sums of its rows are $0$ (p. 73 of {cite}`Ostrowski1937`). For his chains Markov
assumes, among other conditions, that the determinant of the transition probabilities, with arbitrary entries on the diagonal, is not a
product of several determinants of the same kind, and he concludes that $1$ is a simple eigenvalue
(Anhang II, pp. 293–295 of {cite}`Markoff1912`). Schneider argues that this assumption may have had the same meaning as irreducibility
(Section 3 of {cite}`Schneider1977`), and he says that the irreducibility has to be inferred from the proof and from other circumstances
(p. 202 of {cite}`Schneider1977Taussky`).

For complex matrices the theorem is contained in a proof of Ostrowski of 1937. He takes a solution of the linear equations that is not $0$
and considers the set of its coordinates of largest absolute value, as on this page (Satz V, p. 75, and pp. 88–89 of {cite}`Ostrowski1937`).
According to Schneider, the theorem was stated and proved by Bankwitz in 1930 and by Geiringer in 1949, it is also in a note of Taussky of
1949, and a book of Parodi of 1959 names it after her (pp. 200–202 of {cite}`Schneider1977Taussky`). The statement of this page on eigenvalues
that are in the interior of none of the discs is about the case of equality in the circle theorem. In a remark that Schneider prints,
Taussky says that she worked out the equality case for her note of 1949 at the urging of G. B. Price (p. 204 of {cite}`Schneider1977Taussky`).
According to Azimzadeh and Forsyth, who give a short proof, {prf:ref}`thm-weakly-diagonally-dominant-matrices`(1) was proved by
Shivakumar and Chew in 1974 (Lemma 3.2, pp. 5–6 of {cite}`AzimzadehForsyth2016`). They also report that a paper of Bramble and Hubbard of 1964
has the case of real matrices with positive entries on the diagonal and entries $\leq0$ off the diagonal, with the statement that the
inverse has only entries $\geq0$ (p. 7 of {cite}`AzimzadehForsyth2016`).

The proofs for non-Archimedean absolute values and for ordered rings on this page are adaptations of these arguments. For complex
matrices, the criterion for strictly diagonally dominant matrices and the circle theorem are also in the book of Gallier and Quaintance,
for rows and for columns (Theorems 15.9 and 15.10, pp. 583–586 of {cite}`GallierQuaintance2026`). This book is a manuscript that has not been
refereed.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra/Matrix`. The circle theorem and
the criterion for strictly diagonally dominant matrices are in `Gershgorin.lean` (by Xavier Roblot), for matrices over any
normed field, and the circle theorem has the form that every eigenvalue lies in one of the discs of the rows. The determinant of a matrix
with negative entries off the diagonal and positive sums of rows or columns is in `ToLinearEquiv.lean` (by Johannes Hölzl,
Patrick Massot, Casper Putz, and Anne Baanen); there the conclusion is that it is not zero. Tau Ceti (by the Tau Ceti contributors) has
some statements that were not found in Mathlib, and some related results. The theorem on irreducible matrices is in
`TauCeti/LinearAlgebra/Matrix/IrreduciblyDiagDominant.lean`. A computation with a valuation that implies the criterion for
non-Archimedean absolute values is in `TauCeti/LinearAlgebra/Matrix/Valuation/Dominant.lean`, a sharper set that contains the
eigenvalues is in `TauCeti/LinearAlgebra/Matrix/BrauerOvals.lean`, and the continuity of the zeros of a polynomial with their
multiplicities, the main step in the count of the eigenvalues, is in `TauCeti/Analysis/Polynomial/ContinuityOfRoots/Basic.lean`.
A result on the signs of the entries of the inverse, for lower triangular matrices, is in
`TauCeti/LinearAlgebra/Matrix/MMatrix.lean`, and the determinant of the Cartan matrix in the example is in
`TauCeti/LinearAlgebra/Matrix/Cartan/Classical.lean`. No declaration was found for the following statements: the value of the
determinant in {prf:ref}`thm-strictly-diagonally-dominant-matrices`(2); the criterion with chains of indices in
{prf:ref}`thm-weakly-diagonally-dominant-matrices`(1); the number of discs in {prf:ref}`thm-gershgorin-circle-theorem`(1) and all of
(2), (3), and (4) there; the number of the eigenvalues in {prf:ref}`thm-eigenvalues-in-separated-gershgorin-discs`; and in
{prf:ref}`thm-nonpositive-entries-off-the-diagonal` the lower bound in (1) and all of (2) and (3).
