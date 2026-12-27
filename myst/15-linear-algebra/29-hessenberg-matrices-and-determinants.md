(sec-hessenberg-matrices-and-division-free-determinants)=
# Hessenberg matrices and determinants without divisions

The characteristic polynomial of a matrix can be computed over a field by an elimination that stops at a Hessenberg matrix, and over every
commutative ring by an algorithm that needs no divisions and gives the determinant as well. In a Hessenberg matrix the entries below the
diagonal are $0$, except those directly below it. Over a field every matrix is similar to such a matrix, and a short recursion gives the
characteristic polynomial of a Hessenberg matrix.

Determinants over a field are computed by elimination ([](#sec-gaussian-elimination)). Over a commutative ring an elimination may find
nothing to divide by in a column: in the matrix with the rows $(2,1)$ and $(3,2)$ over $\mathbb{Z}/6$ no entry of the first column is a
unit, although the determinant is $1$. Bird's algorithm needs only additions, subtractions, and multiplications. The entries of the matrices
that it produces are sums of minors up to sign, and their traces are the coefficients of the characteristic polynomial up to sign. Matrices
with a condition on every single minor are the subject of another page ([](#sec-totally-unimodular-matrices)).

This page contains Hessenberg matrices ({prf:ref}`def-hessenberg-matrix`), the reduction of a matrix to this form with the recursion
for the characteristic polynomial ({prf:ref}`thm-hessenberg-form-and-characteristic-polynomial`), Bird's algorithm with its proof and the
number of its operations ({prf:ref}`thm-bird-algorithm`), and an example with three rows in which both methods are used
({prf:ref}`ex-characteristic-polynomial-of-order-three`).

**Conventions.** On this page $R$ is a commutative ring with unit element, which may be the zero ring. Each statement says what
else it assumes. The notation for matrices is that of the page Determinants ([](#sec-determinants)). In particular the determinant
of the matrix with no rows and no columns is $1$. The characteristic polynomial $\chi_A$ and the trace $\operatorname{tr}A$ of a square
matrix $A$ are defined on [](#sec-eigenvalues).

(sec-hessenberg-matrices)=
## Hessenberg matrices

:::{prf:definition} Hessenberg matrix
:label: def-hessenberg-matrix

A matrix $H=(h_{ij})\in M_n(R)$ is an *upper Hessenberg matrix* if $h_{ij}=0$ for all $i$ and $j$ with $i>j+1$. It is a *lower
Hessenberg matrix* if $H^{\mathsf T}$ is an upper Hessenberg matrix.
:::

So the entries below the diagonal of an upper Hessenberg matrix are $0$ except those directly below it. Every matrix with at most two rows
has this form. Over a field the elimination that would make a matrix triangular can be done with conjugations if it stops at this form.
The characteristic polynomial does not change under them, and it can be read off by a recursion.

:::{prf:theorem} Hessenberg form and the characteristic polynomial
:label: thm-hessenberg-form-and-characteristic-polynomial

Let $n\geq0$.

1. Let $H=(h_{ij})\in M_n(R)$ be an upper Hessenberg matrix. For $0\leq k\leq n$ let $p_k\in R[t]$ be the characteristic polynomial of
   the matrix $(h_{ij})_{1\leq i,j\leq k}$. Then $p_0=1$, $p_n=\chi_H$, and for $1\leq k\leq n$

   $$
   p_k=(t-h_{kk})\,p_{k-1}-\sum_{i=1}^{k-1}h_{ik}\Bigl(\prod_{j=i}^{k-1}h_{j+1,j}\Bigr)p_{i-1}.
   $$
1. Let $A,H,P\in M_n(R)$ be matrices with $AP=PH$, and suppose that $c=0$ for every $c\in R$ with $c\det P=0$. Then $\chi_A=\chi_H$. This
   applies in particular if $R$ is an integral domain and $\det P\neq0$.
1. Let $R$ be a field and $A=(a_{ij})\in M_n(R)$. Then there are a permutation $\sigma\in S_n$, a lower triangular matrix $L\in M_n(R)$
   with the diagonal entries $1$, and an upper Hessenberg matrix $H\in M_n(R)$ such that the matrix
   $A^\sigma=(a_{\sigma(i)\sigma(j)})$ satisfies $A^\sigma L=LH$. If $n\geq1$, one can have in addition that $\sigma(1)=1$ and that the
   first column of $L$ is $e_1$. Whenever $\sigma$, $L$, and $H$ have the properties in the first sentence, $\chi_A=\chi_H$.
:::

:::{prf:proof}
(1) Let $1\leq k\leq n$, and let $X=(x_{ij})\in M_k(R[t])$ be the matrix $t\,1_k-(h_{ij})_{1\leq i,j\leq k}$ with the determinant $p_k$. We
expand $\det X$ along the last column. For $1\leq i\leq k$ let $X_i$ be the matrix that is left when the row $i$ and the column $k$ of $X$
are deleted. For $i=k$ the summand is $(t-h_{kk})p_{k-1}$. Let $i<k$. The columns of $X_i$ have the numbers $1,\dots,k-1$, and its rows
have the numbers $1,\dots,i-1$ and $i+1,\dots,k$. In a row with a number $r\geq i+1$ and a column with a number $j\leq i-1$ we have
$r>j+1$, so the entry is $0$. Hence $X_i$ is a block triangular matrix. Its first diagonal block belongs to the rows and columns
$1,\dots,i-1$ and has the determinant $p_{i-1}$. Its second diagonal block belongs to the rows $i+1,\dots,k$ and the columns
$i,\dots,k-1$. It has the entries $x_{rj}$, which are $0$ for $r>j+1$. So it is upper triangular, and its diagonal entries are
$x_{j+1,j}=-h_{j+1,j}$ for $i\leq j\leq k-1$. By {prf:ref}`prop-determinant-rules`(3) and (4)

$$
\det X_i=(-1)^{k-i}\Bigl(\prod_{j=i}^{k-1}h_{j+1,j}\Bigr)p_{i-1}.
$$

The summand in the Laplace expansion ({prf:ref}`thm-laplace-expansion`) is $(-1)^{i+k}(-h_{ik})\det X_i$. The signs $(-1)^{i+k}$ and
$(-1)^{k-i}$ cancel, and the formula follows.

(2) In $M_n(R[t])$ we have $(t\,1_n-A)P=P(t\,1_n-H)$. By {prf:ref}`thm-determinant-product` $\chi_A\det P=\det P\,\chi_H$. So
every coefficient $c$ of $\chi_A-\chi_H$ satisfies $c\det P=0$, and $\chi_A=\chi_H$.

(3) For matrices $X,Y\in M_n(R)$ and $\sigma,\rho\in S_n$ we have $(XY)^\sigma=X^\sigma Y^\sigma$ and $(X^\sigma)^\rho=X^{\sigma\rho}$. The
second rule holds because both sides have the entries $x_{\sigma(\rho(i))\sigma(\rho(j))}$, and the first one because
$\sum_lx_{\sigma(i)l}y_{l\sigma(j)}=\sum_lx_{\sigma(i)\sigma(l)}y_{\sigma(l)\sigma(j)}$. For a column $c$ let $c^\sigma$ be the column with
the coordinates $c_{\sigma(i)}$. In the same way $(Xc)^\sigma=X^\sigma c^\sigma$. We call a lower triangular matrix with the diagonal
entries $1$ *unipotent* in this proof. The product of two unipotent matrices is unipotent.

We construct $\sigma$, $L$, and $H$ by induction on $n$, with the additional properties for $n\geq1$. For $n\leq1$ let $\sigma$ be the
identity, $L=1_n$, and $H=A$. Let $n\geq2$, and let

$$
A=\begin{pmatrix}a&r\\c&D\end{pmatrix}
$$

with $a\in R$ and $D\in M_{n-1}(R)$. First we find $\tau\in S_{n-1}$, a unipotent matrix $L_1\in M_{n-1}(R)$ that differs from $1_{n-1}$ at
most in the first column, and $\gamma\in R$ with $c^\tau=\gamma L_1e_1$. If $c=0$, let $\tau$ be the identity, $L_1=1_{n-1}$, and
$\gamma=0$. If $c\neq0$, let $\tau$ be a permutation with $c_{\tau(1)}\neq0$, let $\gamma=c_{\tau(1)}$, and let $\gamma^{-1}c^\tau$ be the
first column of $L_1$.

The matrix $L_1$ is invertible, because its determinant is $1$ ({prf:ref}`cor-invertible-matrices`(1)). We apply the induction
hypothesis to $D_1=L_1^{-1}D^\tau L_1$. It gives $\rho\in S_{n-1}$ with $\rho(1)=1$, a unipotent matrix $L_2$ with $L_2e_1=e_1$, and an
upper Hessenberg matrix $H_2$ with $D_1^\rho L_2=L_2H_2$. The entries of $L_1$ outside of the diagonal and the first column are $0$. As
$\rho(1)=1$, the same is true for $L_1^\rho$, and its diagonal entries are $1$. So $L_1^\rho$ is unipotent, and $L'=L_1^\rho L_2$ is
unipotent too. From $D^\tau L_1=L_1D_1$ we get

$$
D^{\tau\rho}L'=(D^\tau L_1)^\rho L_2=(L_1D_1)^\rho L_2=L_1^\rho D_1^\rho L_2=L_1^\rho L_2H_2=L'H_2.
$$

As $e_1^\rho=e_1$ and $L_2e_1=e_1$, we also have

$$
c^{\tau\rho}=(\gamma L_1e_1)^\rho=\gamma L_1^\rho e_1=\gamma L_1^\rho L_2e_1=\gamma L'e_1.
$$

Let $\sigma\in S_n$ be the permutation with $\sigma(1)=1$ and $\sigma(1+i)=1+\tau(\rho(i))$ for $1\leq i\leq n-1$, and let $r'$ be the row
with the entries $r_{\tau(\rho(i))}$. Then

$$
A^\sigma\begin{pmatrix}1&0\\0&L'\end{pmatrix}=\begin{pmatrix}a&r'L'\\c^{\tau\rho}&D^{\tau\rho}L'\end{pmatrix}
=\begin{pmatrix}a&r'L'\\\gamma L'e_1&L'H_2\end{pmatrix}
=\begin{pmatrix}1&0\\0&L'\end{pmatrix}\begin{pmatrix}a&r'L'\\\gamma e_1&H_2\end{pmatrix}.
$$

The first factor on the right is a lower triangular matrix with the diagonal entries $1$ and with the first column $e_1$. The second factor
is an upper Hessenberg matrix, because $H_2$ is one and the first column has the entries $a,\gamma,0,\dots,0$.

Finally let $\sigma$, $L$, and $H$ have the properties in the first sentence, and let $\Pi\in M_n(R)$ be the matrix with the columns
$e_{\sigma(1)},\dots,e_{\sigma(n)}$. The entry of $\Pi A^\sigma$ in row $\sigma(i)$ and column $j$ is $a_{\sigma(i)\sigma(j)}$, and so is
that of $A\Pi$. Hence $A\Pi L=\Pi A^\sigma L=\Pi LH$. The determinant of $\Pi L$ is $1$ or $-1$ by {prf:ref}`thm-determinant-product` and
{prf:ref}`prop-determinant-rules`(1) and (4), so $\chi_A=\chi_H$ by (2).
:::

If $\Delta$ is a diagonal matrix without zeros on the diagonal, then the equation in (3) gives
$A^\sigma(L\Delta)=(L\Delta)(\Delta^{-1}H\Delta)$, and $\Delta^{-1}H\Delta$ is again an upper Hessenberg matrix. So for a matrix $A$ with
entries in an integral domain one can work over the field of fractions and remove the denominators from $L$.

(sec-determinants-without-divisions)=
## Determinants without divisions

:::{prf:theorem} Bird's algorithm for determinants and characteristic polynomials
:label: thm-bird-algorithm

Let $n\geq1$ and $A=(a_{ij})\in M_n(R)$. For $X=(x_{ij})\in M_n(R)$ let $\mu(X)\in M_n(R)$ be the matrix with the entry $x_{ij}$ in row $i$
and column $j$ if $i<j$, with the entry $-\sum_{k=i+1}^nx_{kk}$ if $i=j$, and with the entry $0$ if $i>j$. Let $F_0=A$ and
$F_{p+1}=\mu(F_p)A$ for $p\geq0$.

1. For $i,j\in\{1,\dots,n\}$ and a set $\alpha=\{k_1<\dots<k_p\}\subseteq\{1,\dots,n\}$ with $p$ elements let
   $A[i\alpha,j\alpha]\in M_{p+1}(R)$ be the matrix of the entries of $A$ in the rows $i,k_1,\dots,k_p$ and the columns $j,k_1,\dots,k_p$, in
   this order. Then for every $p\geq0$ the entry of $F_p$ in row $i$ and column $j$ is

   $$
   (F_p)_{ij}=(-1)^p\sum_\alpha\det A[i\alpha,j\alpha],
   $$

   where $\alpha$ runs through the sets with $p$ elements that are contained in $\{i+1,\dots,n\}$. In particular the row $i$ of $F_p$ is $0$
   if $i>n-p$.
1. We have

   $$
   \det A=(-1)^{n-1}(F_{n-1})_{11}\qquad\text{and}\qquad\chi_A=t^n-\sum_{p=0}^{n-1}\operatorname{tr}(F_p)\,t^{n-1-p}.
   $$

   All entries of $F_{n-1}$ except the one in row $1$ and column $1$ are $0$, and $F_p=0$ for $p\geq n$.
1. Let $0\leq p\leq n-2$. Then the entries $(F_{p+1})_{ij}$ with $i\leq j$ and $i\leq n-p-1$ are given by

   $$
   (F_{p+1})_{ij}=\sum_{k=i+1}^n(F_p)_{ik}a_{kj}-\Bigl(\sum_{k=i+1}^{n-p}(F_p)_{kk}\Bigr)a_{ij}.
   $$

   If the sums in brackets are computed one after the other for $i=n-p-1,\dots,1$, then the computation of these entries for all
   $p\leq n-2$ takes $\frac1{12}(n-1)n(n+1)(3n+2)$ multiplications in $R$, and $\frac12(n^4-3n+2)$ operations if additions and subtractions
   are also counted. It gives the entry $(F_{n-1})_{11}$, and with $n-1$ more additions it gives all the traces $\operatorname{tr}(F_p)$ for
   $0\leq p\leq n-1$. No divisions are needed.
:::

:::{prf:proof}
For $q\geq0$ and $0\leq i\leq n$ let $S_q(i)$ be the set of the subsets of $\{i+1,\dots,n\}$ with $q$ elements. For
$\beta\subseteq\{1,\dots,n\}$ let $A[\beta,\beta]$ be the matrix of the entries of $A$ with row and column numbers in $\beta$, in increasing
order. By the definition of $\mu$

$$
(F_{p+1})_{ij}=\sum_{k=i+1}^n(F_p)_{ik}a_{kj}-\Bigl(\sum_{k=i+1}^n(F_p)_{kk}\Bigr)a_{ij}
$$

for all $i$, $j$, and $p$.

(1) We use induction on $p$. For $p=0$ the only set $\alpha$ is empty, and both sides are $a_{ij}$. Let the formula hold for $p$, and let
$i,j\in\{1,\dots,n\}$.

We first compute the sum of the diagonal entries. Every set $\beta\in S_{p+1}(i)$ has a least element $k$, and $\beta=\{k\}\cup\alpha$ with
$\alpha\in S_p(k)$. Then $A[k\alpha,k\alpha]=A[\beta,\beta]$. Conversely, every pair of a number $k>i$ and a set $\alpha\in S_p(k)$ belongs
to exactly one $\beta$. So the induction hypothesis gives

$$
\sum_{k=i+1}^n(F_p)_{kk}=(-1)^p\sum_{\beta\in S_{p+1}(i)}\det A[\beta,\beta].
$$

Next let $k>i$ and $\alpha\in S_p(i)$. If $k\in\alpha$, then $A[i\alpha,k\alpha]$ has two equal columns, and its determinant is $0$ by
{prf:ref}`thm-determinant-alternating-form`(1). Hence

$$
(F_{p+1})_{ij}=(-1)^p\Bigl(\sum_{\alpha\in S_p(i)}\ \sum_{\substack{i<k\leq n\\k\notin\alpha}}a_{kj}\det A[i\alpha,k\alpha]
-a_{ij}\sum_{\beta\in S_{p+1}(i)}\det A[\beta,\beta]\Bigr).
$$

Now let $\beta=\{k_1<\dots<k_{p+1}\}\in S_{p+1}(i)$. We expand $\det A[i\beta,j\beta]$ along the first column
({prf:ref}`thm-laplace-expansion`), whose entries are $a_{ij},a_{k_1j},\dots,a_{k_{p+1}j}$. The first summand is
$a_{ij}\det A[\beta,\beta]$. The summand of $a_{k_rj}$, which stands in the row $r+1$, is $(-1)^ra_{k_rj}\det Y$, where $Y$ has the rows
with the numbers $i$ and $\beta\setminus\{k_r\}$ and the columns with the numbers $k_1,\dots,k_{p+1}$. If we move the column with the number
$k_r$ to the first place, past $r-1$ others, we get the matrix $A[i\alpha,k_r\alpha]$ with $\alpha=\beta\setminus\{k_r\}$. By
{prf:ref}`prop-determinant-rules`(1) $\det Y=(-1)^{r-1}\det A[i\alpha,k_r\alpha]$. Therefore

$$
\det A[i\beta,j\beta]=a_{ij}\det A[\beta,\beta]-\sum_{k\in\beta}a_{kj}\det A[i(\beta\setminus\{k\}),k(\beta\setminus\{k\})].
$$

We take the sum over all $\beta\in S_{p+1}(i)$. The pairs $(\beta,k)$ with $\beta\in S_{p+1}(i)$ and $k\in\beta$ correspond to the pairs
$(\alpha,k)$ with $\alpha\in S_p(i)$, $i<k\leq n$, and $k\notin\alpha$ by $\alpha=\beta\setminus\{k\}$ and $\beta=\alpha\cup\{k\}$. So the
comparison with the formula for $(F_{p+1})_{ij}$ gives

$$
\sum_{\beta\in S_{p+1}(i)}\det A[i\beta,j\beta]=-(-1)^p(F_{p+1})_{ij}=(-1)^{p+1}(F_{p+1})_{ij}.
$$

This is the formula for $p+1$. If $i>n-p$, then $\{i+1,\dots,n\}$ has fewer than $p$ elements, and the sum in (1) is empty.

(2) By (1) the rows of $F_{n-1}$ except the first are $0$, and $F_p=0$ for $p\geq n$. For $p=n-1$ and $i=1$ the only set is
$\alpha=\{2,\dots,n\}$. So $(F_{n-1})_{1j}=(-1)^{n-1}\det A[1\alpha,j\alpha]$. For $j=1$ this is $(-1)^{n-1}\det A$. For $j>1$ the matrix
has two equal columns, and the entry is $0$.

Let $0\leq p\leq n-1$. The computation of the diagonal sums in the proof of (1) also holds for $i=0$, and gives
$\operatorname{tr}(F_p)=(-1)^ps_{p+1}(A)$, where $s_{p+1}(A)$ is the sum of the principal $(p+1)$-minors of $A$. By
{prf:ref}`prop-characteristic-polynomial`(1)

$$
\chi_A=t^n+\sum_{p=0}^{n-1}(-1)^{p+1}s_{p+1}(A)\,t^{n-1-p}=t^n-\sum_{p=0}^{n-1}\operatorname{tr}(F_p)\,t^{n-1-p}.
$$

(3) The formula holds because $(F_p)_{kk}=0$ for $k>n-p$ by (1). It uses only entries $(F_p)_{ik}$ with $i\leq k$ and $i\leq n-p-1$, and
entries $(F_p)_{kk}$ with $k\leq n-p$. For $p=0$ these are entries of $A$, and for $p\geq1$ they are among the entries computed in the step
before.

For given $p$ and $i$ let $q=n-i+1$. There are $q$ entries $(F_{p+1})_{ij}$ with $j\geq i$, and each of them takes $q$ multiplications,
$q-2$ additions, and one subtraction, once the sum in brackets is known. Here $q$ runs from $p+2$ to $n$. A given number $q$ with
$2\leq q\leq n$ occurs for the $q-1$ values $p=0,\dots,q-2$. So the number of multiplications is

$$
\sum_{q=2}^n(q-1)q^2=\frac{n^2(n+1)^2}4-\frac{n(n+1)(2n+1)}6=\frac{(n-1)n(n+1)(3n+2)}{12},
$$

and the number of these additions and subtractions is

$$
\sum_{q=2}^n(q-1)\,q\,(q-1)=\sum_{q=2}^n(q-1)q^2-\sum_{q=2}^n(q-1)q=\frac{(n-1)n(n+1)(3n+2)}{12}-\frac{(n-1)n(n+1)}3.
$$

For given $p$ the sums in brackets are the partial sums of a sum with $n-p-1$ summands, which take $n-p-2$ additions. Over all $p$ these are
$\frac12(n-1)(n-2)$ additions. Altogether the number of operations is

$$
\frac{(n-1)n(n+1)(3n+2)}6-\frac{(n-1)n(n+1)}3+\frac{(n-1)(n-2)}2=\frac{(n-1)\bigl(n^2(n+1)+n-2\bigr)}2=\frac{n^4-3n+2}2.
$$

For $p\leq n-2$ one more addition gives $\operatorname{tr}(F_p)$ as the sum of $(F_p)_{11}$ and the sum in brackets for $i=1$, and
$\operatorname{tr}(F_{n-1})=(F_{n-1})_{11}$.
:::

For $n=2$ the algorithm has one step: $\mu(A)$ has the rows $(-a_{22},a_{12})$ and $(0,0)$, and the first entry of $F_1=\mu(A)A$ is
$-a_{22}a_{11}+a_{12}a_{21}=-\det A$. For the matrix over $\mathbb{Z}/6$ with the rows $(2,1)$ and $(3,2)$ this is $-4+3=-1$. For large $n$
the algorithm needs about $\frac12n^4$ operations, if the products of matrices are computed in the usual way, while elimination over a field
needs a number of operations of the order $n^3$.

:::{prf:example} A characteristic polynomial computed in two ways
:label: ex-characteristic-polynomial-of-order-three

Let $A\in M_3(\mathbb{Z})$ be the matrix

$$
A=\begin{pmatrix}1&2&3\\4&5&6\\7&8&10\end{pmatrix}.
$$

1. In the notation of {prf:ref}`thm-bird-algorithm`

   $$
   F_1=\begin{pmatrix}14&4&-3\\2&-2&0\\0&0&0\end{pmatrix}\qquad\text{and}\qquad F_2=\begin{pmatrix}-3&0&0\\0&0&0\\0&0&0\end{pmatrix}.
   $$

   So $\det A=-3$, and $\chi_A=t^3-16t^2-12t+3$.
1. Over $\mathbb{Q}$ we have $AL=LH$ with the matrices

   $$
   L=\begin{pmatrix}1&0&0\\0&1&0\\0&\frac74&1\end{pmatrix}\qquad\text{and}\qquad
   H=\begin{pmatrix}1&\frac{29}4&3\\4&\frac{31}2&6\\0&-\frac{13}8&-\frac12\end{pmatrix},
   $$

   and the recursion of {prf:ref}`thm-hessenberg-form-and-characteristic-polynomial`(1) for $H$ gives the same polynomial.
:::

:::{prf:proof}
(1) The diagonal of $F_0=A$ is $1,5,10$. So $\mu(F_0)$ has the diagonal entries $-(5+10)=-15$, $-10$, and $0$, and

$$
F_1=\mu(F_0)A=\begin{pmatrix}-15&2&3\\0&-10&6\\0&0&0\end{pmatrix}\begin{pmatrix}1&2&3\\4&5&6\\7&8&10\end{pmatrix}
=\begin{pmatrix}14&4&-3\\2&-2&0\\0&0&0\end{pmatrix}.
$$

For instance, the first entry is $-15+8+21=14$. The diagonal of $F_1$ is $14,-2,0$. So $\mu(F_1)$ has the diagonal entries $2$, $0$, and
$0$, and

$$
F_2=\mu(F_1)A=\begin{pmatrix}2&4&-3\\0&0&0\\0&0&0\end{pmatrix}\begin{pmatrix}1&2&3\\4&5&6\\7&8&10\end{pmatrix}
=\begin{pmatrix}-3&0&0\\0&0&0\\0&0&0\end{pmatrix}.
$$

By {prf:ref}`thm-bird-algorithm`(2) $\det A=(-1)^2\cdot(-3)=-3$. The traces of $F_0$, $F_1$, and $F_2$ are $16$, $12$, and $-3$, which
gives $\chi_A$.

(2) Both products $AL$ and $LH$ are equal to

$$
\begin{pmatrix}1&\frac{29}4&3\\4&\frac{31}2&6\\7&\frac{51}2&10\end{pmatrix}.
$$

The recursion gives $p_1=t-1$, then $p_2=(t-\frac{31}2)(t-1)-\frac{29}4\cdot4=t^2-\frac{33}2t-\frac{27}2$, and finally

$$
\begin{aligned}
p_3&=\Bigl(t+\frac12\Bigr)p_2-6\cdot\Bigl(-\frac{13}8\Bigr)(t-1)-3\cdot4\cdot\Bigl(-\frac{13}8\Bigr)\\
&=\Bigl(t^3-16t^2-\frac{87}4t-\frac{27}4\Bigr)+\frac{39}4(t-1)+\frac{39}2=t^3-16t^2-12t+3.
\end{aligned}
$$
:::

The first computation stays in $\mathbb{Z}$, and it can be done modulo any integer. The second one needs fractions, although the result has
integral coefficients.

% history

Abdeljaoued and Lombardi describe the reduction to Hessenberg form over a field, with the recursion for the characteristic polynomial
(Definition 2.3.1, Proposition 2.3.2, and pp. 74–78 of {cite}`AbdeljaouedLombardi2004`), and show that the whole computation takes at most
$2n^3-3n^2+1$ operations (Proposition 2.3.5, p. 80 of {cite}`AbdeljaouedLombardi2004`). For real matrices Rehman and Ipsen name a method of this
kind, with orthogonal matrices for the reduction, after La Budde, to whom Givens had attributed it in 1956
(pp. 1–2 and 10–11 of {cite}`RehmanIpsen2011`).

According to Przeździecki, the algorithm of {prf:ref}`thm-bird-algorithm` is due to Bird, who published it in 2011 with a proof.
Przeździecki quotes the result and the formula for the diagonal entries, derives the characteristic polynomial from the traces, and adapts
the method and its proof to Pfaffians (Theorem 1.1, p. 1, Section 2, pp. 2–5, and Proposition 3.1, p. 5 of {cite}`Przezdziecki2025`). An older
method without divisions is attributed to Samuelson. In the form that Abdeljaoued and Lombardi derive from the work of Berkowitz it computes
the characteristic polynomial over any commutative ring with at most $\frac12n^4-\frac13n^3$ operations (Section 2.6, pp. 90–93 of {cite}`AbdeljaouedLombardi2004`).

Among the works used here, the paper of Rehman and Ipsen is a preprint.

% formalisation-note

The formalisation links on this page point to Mathlib. Hessenberg matrices are in the directory
`Mathlib/LinearAlgebra/Matrix/Hessenberg`, the recursion for their characteristic polynomial is in
`Mathlib/Tactic/Hessenberg/Charpoly.lean`, and Bird's algorithm is in the directory
`Mathlib/LinearAlgebra/Matrix/Determinant/Bird` (all by Paul Cadman). The equality of the characteristic polynomials in
{prf:ref}`thm-hessenberg-form-and-characteristic-polynomial`(2) is, for integral domains, in
`Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean` (by Kim Morrison). In Mathlib Bird's algorithm works on an array with the
entries of the matrix, with row and column numbers from $0$ on. The equality with the determinant is a public theorem, but the formula for
the entries of the matrices $F_p$ is private to its file, so it is not linked. That every matrix over a field has a Hessenberg form was not
found as a theorem; a program in the directory `Mathlib/Tactic/Hessenberg` computes one for a given rational matrix.
