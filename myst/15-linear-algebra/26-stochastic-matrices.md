(sec-stochastic-matrices)=
# Permutation matrices, stochastic matrices, and permanents

A permutation matrix has exactly one entry $1$ in every row and every column and zeros elsewhere, and a doubly stochastic matrix has
nonnegative entries whose sum is $1$ in every row and every column; the permanent is the determinant without its signs. Multiplication by
a permutation matrix permutes the rows or the columns of a matrix. Row stochastic matrices, in which only the sums of the rows need be
$1$, describe random steps between finitely many states: the entry in the row $i$ and the column $j$ is the probability of a step from $i$
to $j$. For example, for $0\leq t\leq1$ the doubly stochastic matrix

$$
\begin{pmatrix}t&1-t\\1-t&t\end{pmatrix}=t\begin{pmatrix}1&0\\0&1\end{pmatrix}+(1-t)\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$

is a mixture of the two permutation matrices with two rows, and its permanent is $t^2+(1-t)^2>0$. Both facts hold in general: by the
Birkhoff–von Neumann theorem every doubly stochastic matrix is a convex combination of permutation matrices, and therefore its permanent
is positive. The Frobenius–Kőnig theorem describes all matrices with nonnegative entries and positive permanent.

This page contains permutation matrices ({prf:ref}`def-permutation-matrix`) with their products, traces, and determinants
({prf:ref}`prop-properties-of-permutation-matrices`); the permanent ({prf:ref}`def-permanent`), the rules for its computation
({prf:ref}`prop-rules-for-permanents`), and examples that compare it with the determinant
({prf:ref}`ex-permanents-of-products`); stochastic matrices ({prf:ref}`def-stochastic-matrix`), their products and convex
combinations ({prf:ref}`prop-properties-of-stochastic-matrices`), and their stationary distributions
({prf:ref}`thm-stationary-distributions`); the Frobenius–Kőnig theorem on nonnegative matrices with positive permanent
({prf:ref}`thm-frobenius-koenig-theorem`); the decomposition of a nonnegative matrix with equal sums of the rows and the columns into
permutation matrices ({prf:ref}`thm-decomposition-into-permutation-matrices`); and the Birkhoff–von Neumann theorem
({prf:ref}`thm-birkhoff-von-neumann`).

**Conventions.** The notation for matrices, the group $S_n$ of the permutations of $\{1,\dots,n\}$, and the sign
$\operatorname{sgn}(\sigma)$ are those of the page Determinants ([](#sec-determinants)). The product $\sigma\tau$ of two
permutations is the composition $j\mapsto\sigma(\tau(j))$. The letter $n$ stands for an integer $\geq0$, and $M_0(R)$ has one element, the
empty matrix. A *commutative semiring* is a semiring ({prf:ref}`def-semiring`) with commutative multiplication, so $1\neq0$;
examples are the commutative rings with $1\neq0$. The letter $R$ stands for a commutative semiring, and matrices over $R$ are added and
multiplied as over a ring. An *ordered integral domain* is an integral domain that is an ordered ring ({prf:ref}`def-po-ring`),
such as $\mathbb{Z}$ or an ordered field. The letter $K$ stands for an ordered integral domain. Then $1=1^2>0$, and products of positive
elements of $K$ are positive. The elements $\geq0$ of $K$ form a commutative semiring.

(sec-permutation-matrices)=
## Permutation matrices

:::{prf:definition} Permutation matrix
:label: def-permutation-matrix

Let $R$ be a commutative semiring, let $n\geq0$, and let $\sigma$ be a permutation of $\{1,\dots,n\}$. The *permutation matrix* of
$\sigma$ over $R$ is the matrix $P_\sigma\in M_n(R)$ whose entry in the row $i$ and the column $j$ is $1$ if $i=\sigma(j)$ and $0$ if
$i\neq\sigma(j)$. A matrix in $M_n(R)$ is a *permutation matrix* if it is equal to $P_\sigma$ for some permutation $\sigma$ of
$\{1,\dots,n\}$.
:::

So the $j$-th column of $P_\sigma$ is the column $e_{\sigma(j)}$ of the unit matrix, and $P_\sigma e_j=e_{\sigma(j)}$. Over a commutative
ring, $P_\sigma$ is the matrix of the linear map with $e_j\mapsto e_{\sigma(j)}$ ({prf:ref}`def-matrix-of-a-linear-map`). For
example, let $\sigma\in S_3$ be the cycle with $1\mapsto2\mapsto3\mapsto1$, and let $\tau$ be the transposition of $1$ and $2$. Then

$$
P_\sigma=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},\quad
P_\tau=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix},\quad
P_\sigma P_\tau=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix},\quad
P_\tau P_\sigma=\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}.
$$

The product $\sigma\tau$ is the transposition of $1$ and $3$, and $\tau\sigma$ is the transposition of $2$ and $3$. So
$P_\sigma P_\tau=P_{\sigma\tau}$ and $P_\tau P_\sigma=P_{\tau\sigma}$. By another convention the matrix of $\sigma$ is the transpose
$P_\sigma^{\mathsf T}$, which has the entry $1$ in the row $i$ and the column $\sigma(i)$. With that convention the matrix of $\sigma\tau$
is the product of the matrices of $\tau$ and $\sigma$, in this order.

:::{prf:proposition} Products, inverses, traces, and determinants of permutation matrices
:label: prop-properties-of-permutation-matrices

Let $R$ be a commutative semiring, let $n\geq0$, and let $\sigma$ and $\tau$ be elements of the group $S_n$ of the permutations of
$\{1,\dots,n\}$.

1. $P_\sigma P_\tau=P_{\sigma\tau}$, and the permutation matrix of the identity is $1_n$. The matrix $P_\sigma$ is invertible, and
   $P_\sigma^{-1}=P_\sigma^{\mathsf T}=P_{\sigma^{-1}}$.
1. Let $m\geq0$, and let $A=(a_{ij})\in M_{n,m}(R)$ and $B=(b_{ij})\in M_{m,n}(R)$. The entry of $P_\sigma A$ in the row $i$ and the
   column $j$ is $a_{\sigma^{-1}(i)j}$, and the entry of $BP_\sigma$ in the row $i$ and the column $j$ is $b_{i\sigma(j)}$.
1. The sum $\operatorname{tr}P_\sigma$ of the entries on the diagonal of $P_\sigma$ is $k\cdot1$, where $k$ is the number of the
   $j\in\{1,\dots,n\}$ with $\sigma(j)=j$. If $R$ is a commutative ring, then $\det P_\sigma=\operatorname{sgn}(\sigma)\cdot1$.
1. A matrix in $M_n(R)$ is a permutation matrix if and only if every row and every column contains exactly one entry $1$ and all other
   entries are $0$. If $P_\sigma=P_\tau$, then $\sigma=\tau$.
:::

:::{prf:proof}
(2) The entry of $P_\sigma A$ is the sum of the products of the entries of the $i$-th row of $P_\sigma$ with the $a_{kj}$. The only entry
of this row that is not $0$ is the entry $1$ in the column $k$ with $i=\sigma(k)$, and $k=\sigma^{-1}(i)$. The only entry of the $j$-th
column of $P_\sigma$ that is not $0$ is the entry $1$ in the row $\sigma(j)$. So the entry of $BP_\sigma$ is $b_{i\sigma(j)}$.

(1) By (2) the entry of $P_\sigma P_\tau$ in the row $i$ and the column $j$ is the entry of $P_\tau$ in the row $\sigma^{-1}(i)$ and the
column $j$. It is $1$ if $\sigma^{-1}(i)=\tau(j)$, that is, if $i=\sigma\tau(j)$, and $0$ otherwise. The permutation matrix of the
identity has the entries $1$ on the diagonal and $0$ elsewhere. Hence $P_\sigma P_{\sigma^{-1}}=1_n=P_{\sigma^{-1}}P_\sigma$. The entry of
$P_\sigma^{\mathsf T}$ in the row $i$ and the column $j$ is $1$ if $j=\sigma(i)$, that is, if $i=\sigma^{-1}(j)$, and $0$ otherwise.

(3) The entry on the diagonal in the row $j$ is $1$ if $\sigma(j)=j$, and $0$ otherwise. In the Leibniz formula for $\det P_\sigma$ the
product that belongs to $\rho\in S_n$ is the product of the entries in the rows $\rho(j)$ and the columns $j$. It is $1$ if
$\rho(j)=\sigma(j)$ for all $j$, and $0$ otherwise. So only the summand $\operatorname{sgn}(\sigma)\cdot1$ remains.

(4) The column $j$ of $P_\sigma$ contains exactly one entry $1$, in the row $\sigma(j)$, and the row $i$ contains exactly one entry $1$,
in the column $\sigma^{-1}(i)$. Conversely, let $P$ be a matrix with the property in (4), and let $\sigma(j)$ be the row of the entry $1$
in the column $j$. Every row contains exactly one entry $1$, so the map $\sigma$ is bijective, and $P=P_\sigma$. Since $1\neq0$, the
matrix $P_\sigma$ determines the row $\sigma(j)$ of the entry $1$ in the column $j$ for every $j$.
:::

So $\sigma\mapsto P_\sigma$ is an injective homomorphism from $S_n$ to the group of the invertible matrices in $M_n(R)$. By (2) the $i$-th
row of $A$ is the row $\sigma(i)$ of $P_\sigma A$, and the $j$-th column of $BP_\sigma$ is the column $\sigma(j)$ of $B$. If $R$ is a
field, the matrices $P_\sigma$ are those of the permutation representation of $S_n$ on $R^n$
({prf:ref}`def-permutation-and-regular-representations`). For $R=\mathbb{C}$ the traces in (3) are the values of its character; the
case $n=3$ is an example at the beginning of the page Characters of finite groups ([](#sec-finite-group-characters)).

(sec-permanents)=
## Permanents

:::{prf:definition} Permanent
:label: def-permanent

Let $R$ be a commutative semiring, let $n\geq0$, and let $A=(a_{ij})\in M_n(R)$. The *permanent* of $A$ is the element

$$
\operatorname{per}A=\sum_{\sigma\in S_n}a_{\sigma(1)1}a_{\sigma(2)2}\cdots a_{\sigma(n)n}
$$

of $R$, where $S_n$ is the set of the permutations of $\{1,\dots,n\}$.
:::

The permanent of the empty matrix is $1$, because there is one permutation of the empty set and the empty product is $1$. For $n=1$ the
permanent of the matrix $(a)$ is $a$, and for $n=2$ we have $\operatorname{per}A=a_{11}a_{22}+a_{12}a_{21}$. In a commutative ring with
$1+1=0$ all signs are $1$, so $\operatorname{per}A=\det A$ there. As for the matrix $P_\sigma$ in the proof of
{prf:ref}`prop-properties-of-permutation-matrices`(3), only one product in the sum for $\operatorname{per}P_\sigma$ is not $0$. So
$\operatorname{per}P_\sigma=1$ for every $\sigma\in S_n$.

:::{prf:proposition} Rules for permanents
:label: prop-rules-for-permanents

Let $R$ be a commutative semiring, let $n\geq0$, let $A=(a_{ij})\in M_n(R)$, and let $S_n$ be the set of the permutations of
$\{1,\dots,n\}$.

1. The permanent is linear in every column and in every row. For the columns this means the following. Let $j\in\{1,\dots,n\}$ and
   $c,c'\in R$, and let $A',A''\in M_n(R)$ be matrices that agree with $A$ in all columns except the $j$-th one. If the $j$-th column of
   $A$ is $c$ times that of $A'$ plus $c'$ times that of $A''$, then $\operatorname{per}A=c\operatorname{per}A'+c'\operatorname{per}A''$.
1. $\operatorname{per}A^{\mathsf T}=\operatorname{per}A$, and $\operatorname{per}(P_\sigma AP_\tau)=\operatorname{per}A$ for all
   $\sigma,\tau\in S_n$. So the permanent does not change if the rows or the columns are permuted.
1. Let $n\geq1$, and let $A_{ij}\in M_{n-1}(R)$ be the matrix that we get from $A$ if we delete the row $i$ and the column $j$. Then

   $$
   \operatorname{per}A=\sum_{k=1}^na_{ik}\operatorname{per}A_{ik}=\sum_{k=1}^na_{kj}\operatorname{per}A_{kj}
   $$

   for all $i,j\in\{1,\dots,n\}$.
1. If $R$ is a commutative ring, then

   $$
   \operatorname{per}A=\sum_{S\subseteq\{1,\dots,n\}}(-1)^{n-|S|}\prod_{i=1}^n\sum_{j\in S}a_{ij}.
   $$
:::

:::{prf:proof}
(2) For $\sigma\in S_n$ we have $\prod_{j=1}^na_{\sigma(j)j}=\prod_{i=1}^na_{i\sigma^{-1}(i)}$, because the factors are the same. If
$\sigma$ runs through $S_n$, then so does $\sigma^{-1}$. This gives $\operatorname{per}A=\operatorname{per}A^{\mathsf T}$. By
{prf:ref}`prop-properties-of-permutation-matrices`(2) the entry of $P_\sigma AP_\tau$ in the row $i$ and the column $j$ is
$a_{\sigma^{-1}(i)\tau(j)}$. Hence

$$
\operatorname{per}(P_\sigma AP_\tau)=\sum_{\rho\in S_n}\prod_{j=1}^na_{\sigma^{-1}\rho(j)\,\tau(j)}
=\sum_{\rho\in S_n}\prod_{j=1}^na_{\sigma^{-1}\rho\tau^{-1}(j)\,j}=\operatorname{per}A,
$$

because $\rho\mapsto\sigma^{-1}\rho\tau^{-1}$ is a bijection from $S_n$ to $S_n$.

(1) Every product $a_{\sigma(1)1}\cdots a_{\sigma(n)n}$ contains exactly one factor from the $j$-th column. This gives the assertion for
the columns, and by (2) it holds for the rows.

(3) We collect the permutations $\sigma$ with $\sigma(j)=k$. Their contribution to $\operatorname{per}A$ is $a_{kj}$ times the sum of the
products $\prod_{l\neq j}a_{\sigma(l)l}$. The restrictions of these $\sigma$ are the bijections from $\{1,\dots,n\}\setminus\{j\}$ to
$\{1,\dots,n\}\setminus\{k\}$. If we number both sets in increasing order, these bijections become the elements of $S_{n-1}$, and the sum
becomes $\operatorname{per}A_{kj}$. The sum over $k$ is the expansion along the column $j$. The expansion of
$\operatorname{per}A^{\mathsf T}$ along its column $i$ is the expansion of $\operatorname{per}A$ along the row $i$, by (2).

(4) The product $\prod_{i=1}^n\sum_{j\in S}a_{ij}$ is the sum of the products $\prod_{i=1}^na_{if(i)}$ over all maps
$f\colon\{1,\dots,n\}\to\{1,\dots,n\}$ with image in $S$. So on the right-hand side the product that belongs to a map $f$ with an image of
$r$ elements has the coefficient

$$
\sum_{S\supseteq f(\{1,\dots,n\})}(-1)^{n-|S|}=\sum_{k=0}^{n-r}\binom{n-r}{k}(-1)^{n-r-k}=(1-1)^{n-r}.
$$

It is $0$ for $r<n$ and $1$ for $r=n$. The maps with $r=n$ are the permutations, so the right-hand side is
$\sum_{f\in S_n}\prod_{i=1}^na_{if(i)}=\operatorname{per}A^{\mathsf T}=\operatorname{per}A$.
:::

The formula in (4) is called Ryser's formula. Over a commutative ring $R$ the permanent of $A$ is also the coefficient of the monomial
$x_1x_2\cdots x_n$ in the product $\prod_{i=1}^n(a_{i1}x_1+\dots+a_{in}x_n)$ of linear forms in $R[x_1,\dots,x_n]$, because this monomial
arises if we choose from the $i$-th factor the summand $a_{i\sigma(i)}x_{\sigma(i)}$ for a permutation $\sigma$. The permanent lemma
({prf:ref}`thm-permanent-lemma`) is a result on matrices over fields with permanent $\neq0$.

:::{prf:example} Permanents of products and determinants
:label: ex-permanents-of-products

Let $R=\mathbb{Z}$.

1. The matrix $J$ with two rows and two columns and with all entries $1$ satisfies $J^2=2J$. We have $\operatorname{per}J=2$ and
   $\operatorname{per}(J^2)=8$. So $\operatorname{per}(J^2)\neq(\operatorname{per}J)^2$, and the permanent is not multiplicative.
1. The matrix $J$ has the determinant $0$ and the permanent $2$. The matrix with the rows $(1,1)$ and $(-1,1)$ has the determinant $2$
   and the permanent $0$. So neither of the two numbers is $0$ whenever the other one is.
1. If we subtract the first row of $J$ from the second one, we get the matrix with the rows $(1,1)$ and $(0,0)$, which has the
   permanent $0$. So row operations of this kind change the permanent.
1. Let $J_n\in M_n(\mathbb{Z})$ be the matrix with all entries $1$. Then $\operatorname{per}J_n=n!$, because each of the $n!$ products
   in the definition is $1$. In the sum for $\operatorname{per}(J_n-1_n)$ the product that belongs to $\sigma$ is $1$ if $\sigma(j)\neq j$
   for all $j$, and $0$ otherwise. So $\operatorname{per}(J_n-1_n)$ is the derangement number $d_n$ of {prf:ref}`def-derangement`.
:::

By {prf:ref}`prop-rules-for-permanents`(2) we have
$\operatorname{per}(PA)=\operatorname{per}(P)\operatorname{per}(A)=\operatorname{per}(AP)$ if $P$ is a permutation matrix.

(sec-stochastic-matrices-products)=
## Stochastic matrices

:::{prf:definition} Stochastic matrices
:label: def-stochastic-matrix

Let $K$ be an ordered integral domain, that is, an integral domain that is an ordered ring, let $n\geq0$, and let $A=(a_{ij})\in M_n(K)$
be a matrix with $a_{ij}\geq0$ for all $i$ and $j$. The matrix $A$ is

* *row stochastic* if $\sum_{j=1}^na_{ij}=1$ for every $i\in\{1,\dots,n\}$,
* *column stochastic* if $\sum_{i=1}^na_{ij}=1$ for every $j\in\{1,\dots,n\}$,
* *doubly stochastic* if it is row stochastic and column stochastic.
:::

Row stochastic matrices are often called stochastic matrices. The empty matrix is doubly stochastic. The only stochastic matrix with one
row is $(1)$; in particular the matrix $(0)$ is not stochastic. Over $\mathbb{R}$ the row stochastic matrices are the probability kernels
on the set $\{1,\dots,n\}$ ({prf:ref}`ex-kernels`(3)).

:::{prf:proposition} Products and convex combinations of stochastic matrices
:label: prop-properties-of-stochastic-matrices

Let $K$ be an ordered integral domain, and let $n\geq0$.

1. All permutation matrices in $M_n(K)$ are doubly stochastic. If $A,B\in M_n(K)$ are row stochastic, then so is $AB$; the same holds
   for column stochastic and for doubly stochastic matrices. So each of the three kinds of matrices forms a submonoid of the multiplicative
   monoid $M_n(K)$. A matrix $A$ is row stochastic if and only if $A^{\mathsf T}$ is column stochastic.
1. The entries of a row stochastic matrix and those of a column stochastic matrix are $\leq1$.
1. Let $A\in M_n(K)$ be row stochastic, let $x=(x_1,\dots,x_n)$ be a row with entries in $K$, and let $xA=(y_1,\dots,y_n)$. Then
   $y_1+\dots+y_n=x_1+\dots+x_n$. If $x_i\geq0$ for all $i$, then $y_j\geq0$ for all $j$.
1. The row stochastic matrices, the column stochastic matrices, and the doubly stochastic matrices form three convex subsets of the
   $K$-module $M_n(K)$.
1. If $A=(a_{ij})\in M_n(K)$ is doubly stochastic, then for all $x_1,\dots,x_n\in K$

   $$
   \sum_{i=1}^n\Bigl(\sum_{j=1}^na_{ij}x_j\Bigr)^2\leq\sum_{j=1}^nx_j^2.
   $$
1. If $A,B\in M_n(K)$ are row stochastic and $AB=1_n$, then $A$ and $B$ are permutation matrices. So the invertible elements of each of
   the three monoids in (1) are the permutation matrices.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-properties-of-permutation-matrices`(4) the permutation matrices are doubly stochastic, and $1_n$ is one of
them. The last assertion follows from the definition. Let $u$ be the column with $n$ entries $1$. A matrix $A$ with entries $\geq0$ is row
stochastic if and only if $Au=u$. If $A$ and $B$ are row stochastic, then the entries of $AB$ are $\geq0$, and $(AB)u=A(Bu)=Au=u$. For
column stochastic matrices we use the transposed matrices and $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$, and for doubly stochastic
matrices both results.

(2) An entry is at most the sum of its row and at most the sum of its column, because the other entries are $\geq0$.

(3) We have $\sum_jy_j=\sum_i\sum_jx_ia_{ij}=\sum_ix_i$. If all $x_i\geq0$, then every $y_j=\sum_ix_ia_{ij}$ is a sum of elements $\geq0$.

(4) Let $A$ and $B$ be row stochastic, and let $a,b\in K$ with $a,b\geq0$ and $a+b=1$. The entries of $aA+bB$ are $\geq0$, and the sum of
each row is $a\cdot1+b\cdot1=1$. The same argument applies to the columns.

(5) Let $y_i=\sum_ja_{ij}x_j$. Squares in $K$ are $\geq0$ ({prf:ref}`prop-rule-of-signs`), and $\sum_ja_{ij}=1$. Hence

$$
0\leq\sum_{j=1}^na_{ij}(x_j-y_i)^2=\sum_{j=1}^na_{ij}x_j^2-2y_i\cdot y_i+y_i^2=\sum_{j=1}^na_{ij}x_j^2-y_i^2.
$$

We add these inequalities for $i=1,\dots,n$ and use $\sum_ia_{ij}=1$.

(6) Let $A=(a_{ij})$ and $B=(b_{ij})$. Suppose that $a_{ij}>0$, and let $k\neq i$. The entry of $AB=1_n$ in the row $i$ and the column $k$
is $0$, and it is a sum of products $\geq0$, one of which is $a_{ij}b_{jk}$. So $a_{ij}b_{jk}=0$, and $b_{jk}=0$. Since the sum of the
$j$-th row of $B$ is $1$, we get

$$
a_{ij}>0\quad\Longrightarrow\quad b_{ji}=1\text{ and }b_{jk}=0\text{ for all }k\neq i.
$$

In particular, $j$ determines $i$: every column of $A$ contains at most one positive entry. Every row of $A$ has the sum $1$, so it
contains a positive entry. There are $n$ rows and $n$ columns. Hence every row and every column of $A$ contains exactly one positive
entry, and this entry is the sum of its row, which is $1$. By {prf:ref}`prop-properties-of-permutation-matrices`, $A=P_\sigma$ for
some $\sigma$, and $B=P_\sigma^{-1}AB=P_{\sigma^{-1}}$. The invertible elements of the three monoids are therefore permutation matrices;
for column stochastic matrices we use the transposed matrices. Conversely, $P_\sigma$ has the inverse $P_{\sigma^{-1}}$ in each of them.
:::

For $K=\mathbb{R}$ the inequality in (5) says that $x\mapsto Ax$ does not increase the Euclidean norm. By (2) the entries of a stochastic
matrix over $\mathbb{Z}$ are $0$ and $1$. So the row stochastic matrices over $\mathbb{Z}$ are the matrices with entries $0$ and $1$ and
with exactly one entry $1$ in every row, which correspond to the maps from $\{1,\dots,n\}$ to itself, and the doubly stochastic matrices
over $\mathbb{Z}$ are the permutation matrices. The matrix whose two rows are both $(1,0)$ is row stochastic but not column stochastic.

{prf:ref}`def-stochastic-matrix` and the items (1) to (4) with their proofs remain valid over every commutative ring with $1\neq0$
and with a partial order as in {prf:ref}`def-po-ring` and with $0\leq1$. Item (6) does not: in the ring
$\mathbb{Z}\times\mathbb{Z}$, in which $(a,b)\geq0$ means that $a\geq0$ and $b\geq0$, let $e=(1,0)$ and $f=(0,1)$. Then $e+f=1$,
$e^2+f^2=1$, and $ef=0$, so the doubly stochastic matrix $\begin{pmatrix}e&f\\f&e\end{pmatrix}$ is its own inverse, but it is not a
permutation matrix.

:::{prf:theorem} Stationary distributions of stochastic matrices
:label: thm-stationary-distributions

Let $K$ be an ordered field, let $n\geq1$, and let $A=(a_{ij})\in M_n(K)$ be row stochastic.

1. There is a row $p=(p_1,\dots,p_n)$ with entries in $K$ such that $pA=p$, $p_1+\dots+p_n=1$, and $p_j\geq0$ for all $j$.
1. Suppose that $A$ is irreducible: for all $i,j\in\{1,\dots,n\}$ there are $k\geq1$ and indices $i=i_0,i_1,\dots,i_k=j$ with
   $a_{i_{l-1}i_l}>0$ for $l=1,\dots,k$. Then there is exactly one row $p=(p_1,\dots,p_n)$ with entries in $K$ such that $pA=p$ and
   $p_1+\dots+p_n=1$, and $p_j>0$ for all $j$.

A row $p$ as in (1) is called a *stationary distribution* of $A$.
:::

:::{prf:proof}
First let $x=(x_1,\dots,x_n)$ be any row with entries in $K$ and $xA=x$, and let $|x|=(|x_1|,\dots,|x_n|)$. We show that $|x|A=|x|$. For
every $j$ we have $|x_j|=\bigl|\sum_ix_ia_{ij}\bigr|\leq\sum_i|x_i|a_{ij}$. The sum over $j$ of the left-hand sides is $\sum_j|x_j|$, and
that of the right-hand sides is $\sum_i|x_i|\sum_ja_{ij}=\sum_i|x_i|$. These sums are equal, so equality holds for every $j$.

(1) Let $u$ be the column with $n$ entries $1$. Then $(A-1_n)u=0$ and $u\neq0$, so $\det(A-1_n)=0$ by
{prf:ref}`cor-invertible-matrices`(2). By {prf:ref}`prop-determinant-transpose` the determinant of $(A-1_n)^{\mathsf T}$ is
also $0$. By the same corollary there is a column $x^{\mathsf T}\neq0$ with $(A-1_n)^{\mathsf T}x^{\mathsf T}=0$, that is, a row $x\neq0$
with $xA=x$. The sum $s=|x_1|+\dots+|x_n|$ is positive. Since $|x|A=|x|$, the row $p=s^{-1}|x|$ has the required properties.

(2) Let $y=(y_1,\dots,y_n)\neq0$ be a row with $yA=y$ and $y_j\geq0$ for all $j$. If $y_i>0$ and $a_{ij}>0$, then
$y_j=\sum_ky_ka_{kj}\geq y_ia_{ij}>0$. There is an $i$ with $y_i>0$, and every $j$ can be reached from $i$ as in the hypothesis. So
$y_j>0$ for all $j$. In particular all entries of the row $p$ in (1) are positive.

Let $p$ and $q$ be two rows with $pA=p$, $qA=q$, and $\sum_jp_j=\sum_jq_j=1$, and suppose that $x=p-q$ is not $0$. Then $xA=x$ and
$\sum_jx_j=0$, so there are $j$ and $k$ with $x_j>0$ and $x_k<0$. Since $|x|A=|x|$, the row $y=|x|+x$ satisfies $yA=y$. Its entries are
$\geq0$, and $y_j=2x_j>0$, but $y_k=0$. This contradicts what we have shown. Hence $p=q$.
:::

For example, the matrix with the rows $(\tfrac23,\tfrac13)$ and $(\tfrac12,\tfrac12)$ has the stationary distribution $(\tfrac35,\tfrac25)$
and no other one. For the unit matrix $1_n$ every row with entries $\geq0$ and sum $1$ is a stationary distribution. A row stochastic matrix
$A$ is doubly stochastic if and only if $(\tfrac1n,\dots,\tfrac1n)$ is a stationary distribution of $A$. For $K=\mathbb{R}$ the stationary
distributions of $A$ are the invariant probability measures of the corresponding kernel ({prf:ref}`def-invariant-measure-of-kernel`). The
spectral radius of a row stochastic matrix over $\mathbb{R}$ with at least one row is $1$ ({prf:ref}`cor-positive-eigenvectors`).

The condition in (2) is that of {prf:ref}`def-irreducible-matrix`. Irreducible matrices, their characterisation by powers, and
primitive matrices, which have a power with only positive entries, are treated on the page The digraph of a nonnegative matrix
([](#sec-digraphs-of-matrices)). That page is written for real matrices, but its statements and proofs are the same for matrices
over an ordered field. A stochastic matrix can be irreducible without being primitive: for $n\geq2$ the matrix of the directed cycle in
{prf:ref}`ex-irreducible-matrices`(1) is a permutation matrix, so it is doubly stochastic. It is irreducible, but all its powers are
permutation matrices.

(sec-birkhoff-von-neumann)=
## Positive permanents and the Birkhoff–von Neumann theorem

:::{prf:theorem} Frobenius–Kőnig theorem
:label: thm-frobenius-koenig-theorem

Let $K$ be an ordered integral domain, let $n\geq0$, and let $A=(a_{ij})\in M_n(K)$ be a matrix with $a_{ij}\geq0$ for all $i$ and $j$.
The following are equivalent.

1. $\operatorname{per}A>0$.
1. There is a permutation $\sigma\in S_n$ with $a_{\sigma(j)j}>0$ for all $j\in\{1,\dots,n\}$.
1. The bipartite graph with the $2n$ different vertices $r_1,\dots,r_n,c_1,\dots,c_n$, in which $r_i$ and $c_j$ are adjacent if and
   only if $a_{ij}>0$ and there are no other edges, has a perfect matching.
1. For every set $F\subseteq\{1,\dots,n\}$ there are at least $|F|$ indices $i$ such that $a_{ij}>0$ for some $j\in F$.
1. There are no sets $I,J\subseteq\{1,\dots,n\}$ with $|I|+|J|=n+1$ such that $a_{ij}=0$ for all $i\in I$ and $j\in J$.
:::

:::{prf:proof}
(1) and (2). The permanent of $A$ is a sum of products $a_{\sigma(1)1}\cdots a_{\sigma(n)n}\geq0$. So it is positive if and only if one of
these products is positive. Since products of positive elements of $K$ are positive, a product of elements $\geq0$ is positive if and only
if all its factors are positive.

(2) and (3). If $\sigma$ is as in (2), then the edges $\{r_{\sigma(j)},c_j\}$ for $j=1,\dots,n$ form a perfect matching. Conversely, let a
perfect matching be given, and let $\{r_{\sigma(j)},c_j\}$ be its edge that contains $c_j$. Every $r_i$ belongs to exactly one edge of the
matching, so $\sigma$ is a permutation, and $a_{\sigma(j)j}>0$ for all $j$.

(2) and (4). Let $S_j$ be the set of all $i$ with $a_{ij}>0$. If $\sigma$ is as in (2) and $F\subseteq\{1,\dots,n\}$, then the $|F|$
different indices $\sigma(j)$ with $j\in F$ belong to the union of the sets $S_j$ with $j\in F$. So (4) holds. Conversely, (4) is Hall's
condition for the family $(S_j)_{1\leq j\leq n}$. By {prf:ref}`lem-hall-finite` there is an injective map
$\sigma\colon\{1,\dots,n\}\to\{1,\dots,n\}$ with $\sigma(j)\in S_j$ for all $j$. Since the set is finite, $\sigma$ is a permutation.

(4) and (5). For $F\subseteq\{1,\dots,n\}$ let $N(F)$ be the set of all $i$ with $a_{ij}>0$ for some $j\in F$. If (4) fails for $F$, then
the complement $I'$ of $N(F)$ has at least $n+1-|F|$ elements, and $a_{ij}=0$ for all $i\in I'$ and $j\in F$. We choose a set
$I\subseteq I'$ with $n+1-|F|$ elements and see that (5) fails for $I$ and $J=F$. Conversely, let $I$ and $J$ be sets as they are excluded
in (5). Then $N(J)$ and $I$ are disjoint, so $|N(J)|\leq n-|I|=|J|-1$, and (4) fails for $F=J$.
:::

Condition (5) says that $A$ has no zero submatrix with $r$ rows and $s$ columns such that $r+s=n+1$. For $n=0$ all five conditions hold,
and for $n=1$ they say that the entry is positive. If all entries of $A$ are $0$ or $1$, then $\operatorname{per}A=m\cdot1$, where $m$ is
the number of the permutations in (2), which is also the number of the perfect matchings in (3). Perfect matchings of infinite bipartite
graphs are treated in {prf:ref}`cor-hall-matchings`.

:::{prf:theorem} Decomposition into permutation matrices
:label: thm-decomposition-into-permutation-matrices

Let $K$ be an ordered integral domain, let $n\geq0$, let $s\in K$ with $s\geq0$, and let $A\in M_n(K)$ be a matrix with entries $\geq0$
such that every row and every column of $A$ has the sum $s$. Then there are elements $w_\sigma\geq0$ of $K$, for the permutations
$\sigma\in S_n$ of $\{1,\dots,n\}$, with

$$
A=\sum_{\sigma\in S_n}w_\sigma P_\sigma\qquad\text{and}\qquad\sum_{\sigma\in S_n}w_\sigma=s.
$$
:::

:::{prf:proof}
If $n=0$, there is one permutation $\sigma$, and we take $w_\sigma=s$. Let $n\geq1$. We use induction on the number of the entries of
$A=(a_{ij})$ that are not $0$. If $s=0$, then $A=0$, and we take $w_\sigma=0$ for all $\sigma$. This includes the case $A=0$. Let $s>0$.

We show that $A$ satisfies condition (4) of {prf:ref}`thm-frobenius-koenig-theorem`. For $F\subseteq\{1,\dots,n\}$ let $N(F)$ be the
set of all $i$ with $a_{ij}>0$ for some $j\in F$. The sum of the entries in the columns with an index in $F$ is $|F|s$. Those of these
entries that are not $0$ lie in the rows with an index in $N(F)$, and the sum of all entries in these rows is $|N(F)|s$. So
$|F|s\leq|N(F)|s$. If $|F|>|N(F)|$, then $(|F|-|N(F)|)s$ would be positive. Hence $|F|\leq|N(F)|$.

By the theorem there is $\sigma\in S_n$ with $a_{\sigma(j)j}>0$ for all $j$. Let $c>0$ be the least of the elements
$a_{\sigma(1)1},\dots,a_{\sigma(n)n}$, and let $A'=A-cP_\sigma$. The entries of $A'$ are $\geq0$, and every row and every column of $A'$
has the sum $s-c$, because $P_\sigma$ has exactly one entry $1$ in every row and every column. In particular $s-c\geq0$. The places of the
entries $0$ of $A$ are not changed, and at least one of the entries $a_{\sigma(j)j}$ is replaced by $0$. By the induction hypothesis
$A'=\sum_\tau w'_\tau P_\tau$ with $w'_\tau\geq0$ and $\sum_\tau w'_\tau=s-c$. We get the assertion for $A$ if we let
$w_\sigma=w'_\sigma+c$ and $w_\tau=w'_\tau$ for $\tau\neq\sigma$.
:::

For $n\geq1$ the condition $s\geq0$ follows from the others. For $K=\mathbb{Z}$ the theorem says that a matrix of nonnegative integers in
which every row and every column has the sum $k$ is a sum of $k$ permutation matrices. If $n\geq1$ and $s>0$, then
$\operatorname{per}A>0$: some $w_\sigma$ is positive, and $a_{\sigma(j)j}\geq w_\sigma$ for all $j$. The elements $w_\sigma$ are in
general not determined by $A$. For $n=3$ the sum of the three permutation matrices $P_\sigma$ with $\operatorname{sgn}(\sigma)=1$ and the
sum of the three with $\operatorname{sgn}(\sigma)=-1$ are both the matrix with all entries $1$.

:::{prf:theorem} Birkhoff–von Neumann theorem
:label: thm-birkhoff-von-neumann

 Let $K$ be an ordered field, let $n\geq0$, let $S_n$ be the set of the permutations of $\{1,\dots,n\}$, and let $D\subseteq
  M_n(K)$ be the set of the doubly stochastic matrices.

1. The set $D$ is the convex hull $\operatorname{conv}_K\{P_\sigma:\sigma\in S_n\}$ of the set of the permutation matrices. In other
   words, a matrix $A\in M_n(K)$ is doubly stochastic if and only if $A=\sum_{\sigma\in S_n}w_\sigma P_\sigma$ for some elements
   $w_\sigma\geq0$ of $K$ with $\sum_{\sigma\in S_n}w_\sigma=1$.
1. The extreme points of $D$ are the permutation matrices. Here $A\in D$ is an *extreme point* of $D$ if $A=tB+(1-t)B'$ with
   $B,B'\in D$ and $t\in K$, $0<t<1$, is possible only for $B=B'=A$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-properties-of-stochastic-matrices` the set $D$ is convex and contains the permutation matrices, so it
contains their convex hull. By {prf:ref}`thm-convex-hull-combinations` every sum $\sum_\sigma w_\sigma P_\sigma$ as in (1) belongs to
this convex hull. Every matrix in $D$ is such a sum by {prf:ref}`thm-decomposition-into-permutation-matrices` with $s=1$.

(2) Let $P_\sigma=tB+(1-t)B'$ with $B,B'\in D$ and $0<t<1$. If the entry of $P_\sigma$ in some place is $0$, then the entries of $B$ and
$B'$ in this place are $0$, because they are $\geq0$ and $t$ and $1-t$ are positive. So in the column $j$ of $B$ and in that of $B'$ only
the entry in the row $\sigma(j)$ can be different from $0$. Since the sum of the column is $1$, this entry is $1$. Hence $B=B'=P_\sigma$.

Conversely, let $A$ be an extreme point of $D$. By (1) we have $A=\sum_\tau w_\tau P_\tau$ with $w_\tau\geq0$ and $\sum_\tau w_\tau=1$.
Choose $\sigma$ with $w_\sigma>0$. If $w_\sigma=1$, then the other $w_\tau$ are $0$, and $A=P_\sigma$. If $w_\sigma<1$, let
$B=(1-w_\sigma)^{-1}\sum_{\tau\neq\sigma}w_\tau P_\tau$. By (1) the matrix $B$ is doubly stochastic, and
$A=w_\sigma P_\sigma+(1-w_\sigma)B$. Since $A$ is an extreme point, $A=P_\sigma$.
:::

For $K=\mathbb{R}$ the extreme points are those of {prf:ref}`def-extreme-point`, and the set $D$ is called the Birkhoff polytope. A
linear function $f\colon M_n(K)\to K$ takes its largest value on $D$ at a permutation matrix, because
$f(\sum_\sigma w_\sigma P_\sigma)=\sum_\sigma w_\sigma f(P_\sigma)$ is at most the largest of the values $f(P_\sigma)$. If
$f(X)=\sum_{i,j}c_{ij}x_{ij}$ for $X=(x_{ij})$, then $f(P_\sigma)=\sum_jc_{\sigma(j)j}$. So the largest of these sums, which is sought in
the assignment problem, is the largest value of a linear function on a convex set that is described by linear inequalities.

For $n\geq1$ every doubly stochastic matrix is a convex combination of at most $(n-1)^2+1$ permutation matrices. To see this, let
$A\in D$. By {prf:ref}`thm-caratheodory` there are affinely independent permutation matrices $Q_0,\dots,Q_m$ such that $A$ is a convex
combination of them. Then the matrices $Q_1-Q_0,\dots,Q_m-Q_0$ are linearly independent. In each of them every row and every column has
the sum $0$. A matrix with this property is determined by the entries in its first $n-1$ rows and first $n-1$ columns, so the space of
these matrices has dimension at most $(n-1)^2$, and $m\leq(n-1)^2$.

% history

The name permanent has its root in Cauchy's *fonctions symétriques permanentes* (Section 1, p. 903 of {cite}`LaurentSchrijver2010`).
According to Kräuter, such sums occur in works of Binet and Cauchy of 1813 and 1815 (Section 1.1, pp. 1–2 of {cite}`Kraeuter1983`). In a paper
of 1882 Muir reports that Cauchy distinguished permanent and alternating symmetric functions, and that the determinants belong to the
second kind (Sections 1 and 2, pp. 409–410 of {cite}`Muir1882`). For the functions that arise from determinants if all signs are made positive
he mentions earlier notations of Cauchy and Cayley, and he calls them permanents. He describes them as coefficients of products of linear
forms, mentions that Laplace's expansion has an analogue for permanents, and writes the product of two permanents of order $n$ as a sum of
$n!$ permanents (Sections 2–5, pp. 410–412 of {cite}`Muir1882`). According to Stanley, the formula in
{prf:ref}`prop-rules-for-permanents`(4) is due to Ryser and is contained in Ryser's book Combinatorial mathematics of 1963
(solution of Exercise 35(b) of Chapter 2, p. 275 of {cite}`Stanley2012`). The rules in items (1) to (3) of this proposition and the derangement
numbers of {prf:ref}`ex-permanents-of-products`(4) are in Kräuter's survey of 1983 (Section 1.2, pp. 2–4 of {cite}`Kraeuter1983`). The
permanent of a matrix with entries $0$ and $1$ is the number of the systems of distinct representatives of a finite family of sets
(p. 547 of {cite}`Minc1974`) and the number of the perfect matchings of a bipartite graph (Section 7.8, pp. 248–249 of {cite}`GallierQuaintance2026`). A much deeper result on doubly stochastic matrices concerns the size of their permanents. According
to Laurent and Schrijver, van der Waerden asked whether the permanent of a real doubly stochastic matrix with $n$ rows is at least
$n!/n^n$, with equality only if all entries are $1/n$, and Falikman and Egorychev proved this more than fifty years later (Section 1, p. 903 of {cite}`LaurentSchrijver2010`).

{prf:ref}`thm-frobenius-koenig-theorem` and {prf:ref}`thm-decomposition-into-permutation-matrices` have their origin in work of
Kőnig and Frobenius on graphs and determinants. In 1916 Kőnig proved that every finite regular bipartite graph of positive degree has a
perfect matching, and that its edges can be divided into perfect matchings (Theorems A and B, p. 455 of {cite}`Koenig1916`). He concluded that
the expansion of a determinant of nonnegative elements has a term $\neq0$ if all rows and all columns have the same positive sum; he gave
the proof for integers and remarked that the passage to rational and real numbers is easy (Theorem D, p. 458 of {cite}`Koenig1916`). He also
stated {prf:ref}`thm-decomposition-into-permutation-matrices` for integers, as a theorem on $kn$ figures on a board with $n^2$ fields
(Theorem F, p. 459 of {cite}`Koenig1916`). In 1917 Frobenius proved that all terms of the expansion of a determinant of order $n$ vanish if and
only if, for some $p$, all elements that $p$ rows have in common with $n-p+1$ columns are $0$ (Hilfssatz II, p. 274 of {cite}`Frobenius1917`),
and he derived Kőnig's result on nonnegative elements from it (Section 3, pp. 276–277 of {cite}`Frobenius1917`). Under the name of Frobenius
and Kőnig the theorem is stated for matrices with entries $0$ and $1$ in a note of Minc of 1974 (Theorem 3, p. 547 of {cite}`Minc1974`). On
this page the decisive step of its proof is Hall's theorem ({prf:ref}`lem-hall-finite`).

According to Stanley, {prf:ref}`thm-birkhoff-von-neumann` is due to Garrett Birkhoff {cite:p}`Birkhoff1946` and was rediscovered by von
Neumann {cite:p}`vonNeumann1953`, and there are earlier papers, perhaps first those of Kőnig, that are equivalent to it or easily imply it
(Notes to Chapter 4, p. 598 of {cite}`Stanley2012`). In Stanley's book the theorem is a statement on the monoid $E$ of the matrices of
nonnegative integers with equal sums of the rows and the columns: the permutation matrices are the nonzero matrices $P\in E$ for which
every equation $mP=B+C$ with an integer $m\geq1$ and $B,C\in E$ implies that $B$ and $C$ are integral multiples of $P$ (Lemma 4.6.1, p. 561 of {cite}`Stanley2012`). By a remark there it is equivalent to the description of the extreme points (Example 4.6.16(a), p. 571 of {cite}`Stanley2012`). An exercise in the same book uses the decomposition of such a matrix into a sum of permutation matrices as a known
theorem (Exercise 15(b) of Chapter 2, p. 258, with the solution on p. 270 of {cite}`Stanley2012`). By another part of the exercise, every
relation $\sum_\sigma m_\sigma P_\sigma=0$ with integers $m_\sigma$ between the six permutation matrices with $n=3$ is a multiple of the
relation after {prf:ref}`thm-decomposition-into-permutation-matrices` (Exercise 15(a) of Chapter 2, p. 258 of {cite}`Stanley2012`).
Schrijver describes the role of the theorem in the history of the assignment problem: Dantzig showed in 1951 that this problem can be
formulated as a linear programming problem with an integer solution, and von Neumann reduced it in the same year to a game of two persons
(pp. 7–8 of {cite}`Schrijver2005`). In Schrijver's lecture notes on combinatorial optimization the theorem is an exercise in the chapter on
matchings and covers in bipartite graphs (Exercise 3.11, p. 44 of {cite}`Schrijver2017`).

Stochastic matrices are the transition matrices of Markov chains with finitely many states. According to Levin and Peres, Markov first
studied these processes in a work of 1906 (Notes to Chapter 1, p. 18 of {cite}`LevinPeres2017`). For real matrices,
{prf:ref}`thm-stationary-distributions` is contained in their book (Corollary 1.17 and Proposition 1.19, p. 13, and Proposition 1.32, p. 20 of {cite}`LevinPeres2017`), where the existence of a stationary distribution is proved for irreducible matrices with
expected numbers of visits (Proposition 1.14, p. 11 of {cite}`LevinPeres2017`) and for all matrices, in Proposition 1.32, with averages of
powers. The proof on this page uses neither expected values nor limits, so it applies to every ordered field.

The name Birkhoff–von Neumann theorem is used by Stanley and by Schrijver. The definition of $P_\sigma$ follows the book of Gallier and
Quaintance (Definition 8.10, p. 335 of {cite}`GallierQuaintance2026`), which also contains a remark on a confusing point of this notation; in
Stanley's book the permutation matrix of $\sigma$ is the transposed matrix (Section 1.5, p. 48 of {cite}`Stanley2012`). Of the works used here,
the lecture notes of Schrijver {cite:p}`Schrijver2017` and the book manuscript of Gallier and Quaintance {cite:p}`GallierQuaintance2026` have
not been refereed.

% formalisation-note

Permutation matrices are in Mathlib in the file `Mathlib/LinearAlgebra/Matrix/Permutation.lean` (by Anne Baanen), and their
action on rows and columns is in `Mathlib/Data/Matrix/PEquiv.lean` (by Chris Hughes). The matrix
`Equiv.Perm.permMatrix` of $\sigma$ is the transpose of $P_\sigma$, so its rule for products reverses the order, while the
homomorphism `Matrix.permMatrixHom` maps $\sigma$ to $P_\sigma$. The permanent is in
`Mathlib/LinearAlgebra/Matrix/Permanent.lean` (by Moritz Firsching). Row stochastic and column stochastic matrices are
submonoids in `Mathlib/LinearAlgebra/Matrix/Stochastic.lean` (by Steven Herbert), over semirings with a partial order that is
compatible with the operations; doubly stochastic matrices and {prf:ref}`thm-birkhoff-von-neumann` are in the files
`DoublyStochasticMatrix.lean` and `Birkhoff.lean` of the directory `Mathlib/Analysis/Convex` (by Bhavik
Mehta), the theorem over every linearly ordered field. Mathlib writes the permutation matrices as the matrices $P_\sigma^{\mathsf T}$ for
$\sigma\in S_n$, which is the same set. Several statements that Mathlib does not contain are in Tau Ceti: the expansion of a permanent
along a column in `TauCeti/LinearAlgebra/Matrix/Permanent/Basic.lean` (by Codex) and, in files by the Tau Ceti contributors,
Ryser's formula in `TauCeti/LinearAlgebra/Matrix/Permanent/Ryser.lean`, the inequality of
{prf:ref}`prop-properties-of-stochastic-matrices`(5) over ordered fields in
`TauCeti/Analysis/Convex/DoublyStochasticMatrix.lean`, the equivalence of (3) and (4) in
{prf:ref}`thm-frobenius-koenig-theorem` in the language of graphs in `TauCeti/Combinatorics/SimpleGraph/Matching/Konig.lean`,
and {prf:ref}`thm-stationary-distributions`(2) in `TauCeti/Combinatorics/WeightedDigraph/MarkovChainTree.lean`. The last file
expresses the stationary distribution by weighted sums over spanning trees.
