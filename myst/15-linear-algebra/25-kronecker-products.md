(sec-kronecker-products)=
# Kronecker products and Hadamard products of matrices

The Kronecker product of two matrices $A=(a_{ij})$ and $B$ is the block matrix with the blocks $a_{ij}B$, so its entries are the products
of an entry of $A$ and an entry of $B$. It is the matrix of the tensor product of two linear maps, and it turns linear equations for an
unknown matrix into systems of linear equations for the entries of this matrix. The Hadamard product of two matrices of the same size is
simpler: only entries in the same place are multiplied. For example,

$$
\begin{pmatrix}1&2\\2&1\end{pmatrix}\otimes\begin{pmatrix}1&1\\0&2\end{pmatrix}
=\begin{pmatrix}1&1&2&2\\0&2&0&4\\2&2&1&1\\0&4&0&2\end{pmatrix}
\qquad\text{and}\qquad
\begin{pmatrix}1&2\\2&1\end{pmatrix}\circ\begin{pmatrix}1&1\\0&2\end{pmatrix}=\begin{pmatrix}1&2\\0&2\end{pmatrix}.
$$

The first and the last row and column of the large matrix give the small one. This is a general fact: the Hadamard product is a submatrix
of the Kronecker product.

This page contains the Kronecker product for arbitrary finite sets of indices ({prf:ref}`def-kronecker-product`) and its rules
({prf:ref}`prop-properties-of-kronecker-products`); its determinant and its rank
({prf:ref}`thm-determinant-and-rank-of-kronecker-products`); its characteristic polynomial and that of a Kronecker sum
({prf:ref}`thm-eigenvalues-of-kronecker-products`); the translation of linear matrix equations into systems of linear equations
({prf:ref}`prop-vectorisation-of-matrix-equations`) and the equation $AX-XB=C$
({prf:ref}`thm-solvability-of-sylvester-equation`); the Hadamard product ({prf:ref}`def-hadamard-product`) and its properties
({prf:ref}`prop-properties-of-hadamard-products`); and an example in which everything is computed
({prf:ref}`ex-kronecker-products-of-small-matrices`).

**Conventions.** On this page $S$ is a ring with unit element, commutative or not, $R$ is a commutative ring with unit element,
and $F$ is a field. The rings $S$ and $R$ may be zero. The letters $I$, $J$, $K$, $L$, $P$, and $Q$ stand for finite sets, which may be
empty. An $I\times J$ matrix over $S$ is a family $A=(a_{ij})_{i\in I,\,j\in J}$ of elements of $S$. The set of these matrices is
$M_{I,J}(S)$, and $M_I(S)=M_{I,I}(S)$. The product of $A\in M_{I,J}(S)$ and $B\in M_{J,L}(S)$ has the entries $\sum_{j\in J}a_{ij}b_{jl}$,
in this order of the factors. The unit matrix is $1_I\in M_I(S)$, the transpose of $A$ is $A^{\mathsf T}\in M_{J,I}(S)$, and $cA$ and $Ac$
have the entries $ca_{ij}$ and $a_{ij}c$. A matrix $A\in M_I(S)$ is invertible if $AB=BA=1_I$ for some $B\in M_I(S)$. The elements of
$S^J$ are columns with the set of indices $J$, so that $Ax\in S^I$ for $x\in S^J$.

If the elements of $I$ and $J$ are numbered, $M_{I,J}(S)$ becomes the set $M_{m,n}(S)$ of the page Determinants
([](#sec-determinants)), with $m=|I|$ and $n=|J|$. Another numbering permutes the rows and the columns. This does not change the
rank of a matrix over $F$. The determinant and the characteristic polynomial of a matrix in $M_I(R)$ do not change either if the rows and
the columns are numbered in the same way, since the sign of the permutation occurs twice ({prf:ref}`prop-determinant-rules`(1)). So
the results on numbered matrices apply. In particular, the determinant of the matrix with no rows and no columns is $1$, and $a^0=1$ for
all $a\in R$. If $I$ and $K$ are numbered, the pairs in $I\times K$ have the *lexicographic order*: $(i,k)$ comes before $(i',k')$ if
$i<i'$, or if $i=i'$ and $k<k'$.

(sec-rules-for-kronecker-products)=
## Definition and rules

:::{prf:definition} Kronecker product
:label: def-kronecker-product

Let $S$ be a ring, let $I$, $J$, $K$, and $L$ be finite sets, and let $A=(a_{ij})\in M_{I,J}(S)$ and $B=(b_{kl})\in M_{K,L}(S)$. The
*Kronecker product* of $A$ and $B$ is the matrix $A\otimes B\in M_{I\times K,\,J\times L}(S)$ with the entries

$$
(A\otimes B)_{(i,k),(j,l)}=a_{ij}b_{kl}.
$$
:::

For $I=\{1,\dots,m\}$ and $J=\{1,\dots,n\}$ and the lexicographic order of the pairs, $A\otimes B$ is the block matrix with the block
$a_{ij}B$ in the row $i$ and the column $j$ of blocks. If the ring is commutative, this is the matrix in
{prf:ref}`prop-kronecker-product`(1): when $A$ and $B$ are the matrices of the linear maps $f$ and $g$, then $A\otimes B$ is the
matrix of $f\otimes g$. The case of operators on finite-dimensional Hilbert spaces is {prf:ref}`cor-kronecker-product`. The
definition with sets of indices needs no order and no bijection between $I\times K$ and $\{1,\dots,|I||K|\}$.

:::{prf:proposition} Rules for Kronecker products
:label: prop-properties-of-kronecker-products

Let $S$ be a ring, let $A,A'\in M_{I,J}(S)$ and $B,B'\in M_{K,L}(S)$, and let $c\in S$.

1. We have $(A+A')\otimes B=A\otimes B+A'\otimes B$ and $A\otimes(B+B')=A\otimes B+A\otimes B'$. Moreover
   $(cA)\otimes B=c(A\otimes B)$, $(Ac)\otimes B=A\otimes(cB)$, and $A\otimes(Bc)=(A\otimes B)c$.
1. If $C\in M_{P,Q}(S)$, then $(A\otimes B)\otimes C=A\otimes(B\otimes C)$, where $((i,k),p)$ is identified with $(i,(k,p))$ and
   $((j,l),q)$ with $(j,(l,q))$.
1. We have $(A\otimes B)^{\mathsf T}=A^{\mathsf T}\otimes B^{\mathsf T}$. If $S$ is commutative and $s\mapsto\bar s$ is an automorphism
   of $S$ with $\bar{\bar s}=s$ for all $s$, then $(A\otimes B)^*=A^*\otimes B^*$, where $D^*$ is the matrix with the entries
   $\overline{d_{yx}}$ in the row $x$ and the column $y$, for a matrix $D=(d_{yx})$ over $S$.
1. If $S$ is commutative, then $(B\otimes A)_{(k,i),(l,j)}=(A\otimes B)_{(i,k),(j,l)}$. So $B\otimes A$ arises from $A\otimes B$ by the
   bijections $(i,k)\mapsto(k,i)$ of the rows and $(j,l)\mapsto(l,j)$ of the columns.
1. We have $1_I\otimes1_K=1_{I\times K}$. If $C\in M_{J,P}(S)$ and $D\in M_{L,Q}(S)$ and every entry of $B$ commutes with every entry
   of $C$, then

   $$
   (A\otimes B)(C\otimes D)=(AC)\otimes(BD).
   $$

   This holds for all matrices of these sizes if $S$ is commutative. For every ring $S$ it gives $A\otimes B=(A\otimes1_K)(1_J\otimes B)$.
1. Let $I=J$ and $K=L$, and let $A$ and $B$ be invertible with the inverses $(a'_{ij})$ and $(b'_{kl})$. Then $A\otimes B$ is
   invertible, and the entry of its inverse in the row $(i,k)$ and the column $(j,l)$ is $b'_{kl}a'_{ij}$. If $S$ is commutative, this
   means that $(A\otimes B)^{-1}=A^{-1}\otimes B^{-1}$.
:::

:::{prf:proof}
We compare entries. (1) and (2) are the distributive law, the associative law $(a_{ij}c)b_{kl}=a_{ij}(cb_{kl})$ and its variants, and
$(a_{ij}b_{kl})c_{pq}=a_{ij}(b_{kl}c_{pq})$. (3) The entry of $(A\otimes B)^{\mathsf T}$ in the row $(j,l)$ and the column $(i,k)$ is
$a_{ij}b_{kl}$, which is the product of the entry $a_{ij}$ of $A^{\mathsf T}$ in the row $j$ and the column $i$ and the entry $b_{kl}$ of
$B^{\mathsf T}$ in the row $l$ and the column $k$. The second statement follows, since
$\overline{a_{ij}b_{kl}}=\overline{a_{ij}}\,\overline{b_{kl}}$. (4) This is $b_{kl}a_{ij}=a_{ij}b_{kl}$.

(5) The entry of $1_I\otimes1_K$ in the row $(i,k)$ and the column $(j,l)$ is $1$ if $i=j$ and $k=l$, and it is $0$ otherwise. The entry
of $(A\otimes B)(C\otimes D)$ in the row $(i,k)$ and the column $(p,q)$ is

$$
\sum_{j\in J}\sum_{l\in L}a_{ij}b_{kl}c_{jp}d_{lq}=\sum_{j\in J}\sum_{l\in L}a_{ij}c_{jp}b_{kl}d_{lq}
=\Bigl(\sum_{j\in J}a_{ij}c_{jp}\Bigr)\Bigl(\sum_{l\in L}b_{kl}d_{lq}\Bigr),
$$

which is the entry of $(AC)\otimes(BD)$. The last formula is the case $(A\otimes1_K)(1_J\otimes B)$, where the entries $0$ and $1$ of the
two unit matrices commute.

(6) Let $A'=(a'_{ij})$ and $B'=(b'_{kl})$. By (5) we have $(A\otimes1_K)(A'\otimes1_K)=(AA')\otimes1_K=1_{I\times K}$, and the product in
the other order is $1_{I\times K}$ too. In the same way $1_I\otimes B'$ is the inverse of $1_I\otimes B$. So
$A\otimes B=(A\otimes1_K)(1_I\otimes B)$ is invertible with the inverse $(1_I\otimes B')(A'\otimes1_K)$. The entry of this matrix in the
row $(i,k)$ and the column $(j,l)$ is the sum of the products of the entries of $1_I\otimes B'$ in the row $(i,k)$ and the entries of
$A'\otimes1_K$ in the column $(j,l)$. Only the pair $(i,l)$ contributes to it, with $b'_{kl}a'_{ij}$.
:::

The condition in item (5) cannot be omitted. For $b,c\in S$ the $1\times1$ matrices with these entries satisfy
$\bigl((1)\otimes(b)\bigr)\bigl((c)\otimes(1)\bigr)=(bc)$ and $\bigl((1)(c)\bigr)\otimes\bigl((b)(1)\bigr)=(cb)$. The rule for transposes
in item (3), on the other hand, holds over every ring, while $(AC)^{\mathsf T}=C^{\mathsf T}A^{\mathsf T}$ is false in general over a
noncommutative ring. The formula for the trace of $A\otimes B$ in {prf:ref}`prop-kronecker-product`(2) also holds over every ring
if the trace of a matrix is the sum of its diagonal entries, because
$\sum_{i,k}a_{ii}b_{kk}=\bigl(\sum_ia_{ii}\bigr)\bigl(\sum_kb_{kk}\bigr)$. For $S=R$ the items (1) and (5) say that $A\otimes B$ depends
bilinearly on $A$ and $B$ and is compatible with products; the resulting isomorphism of the algebras $M_m(R)\otimes M_n(R)$ and
$M_{mn}(R)$ is {prf:ref}`prop-tensor-products-of-standard-algebras`(2).

(sec-determinant-and-rank-of-kronecker-products)=
## Determinant and rank

:::{prf:theorem} Determinant and rank of a Kronecker product
:label: thm-determinant-and-rank-of-kronecker-products

Let $R$ be a commutative ring and let $F$ be a field.

1. If $A\in M_I(R)$ and $B\in M_K(R)$, then

   $$
   \det(A\otimes B)=\det(A)^{|K|}\det(B)^{|I|}.
   $$

   If $I$ and $K$ are not empty, then $A\otimes B$ is invertible if and only if $A$ and $B$ are invertible.
1. Let $A\in M_{I,J}(R)$ and $B\in M_{K,L}(R)$. If $J$ and $L$ are not empty, then the map $x\mapsto(A\otimes B)x$ from $R^{J\times L}$
   to $R^{I\times K}$ is injective if and only if the maps $x\mapsto Ax$ from $R^J$ to $R^I$ and $x\mapsto Bx$ from $R^L$ to $R^K$ are
   injective. If $I$ and $K$ are not empty, the same holds with surjective instead of injective.
1. If $A\in M_{I,J}(F)$ and $B\in M_{K,L}(F)$, then $\operatorname{rank}(A\otimes B)=\operatorname{rank}(A)\operatorname{rank}(B)$.
:::

:::{prf:proof}
(1) If $I$ is empty, then $A$ and $A\otimes B$ have no rows, and both sides are $1$. The same holds if $K$ is empty. Now let $I$ and $K$
be nonempty and numbered. We have $A\otimes B=(A\otimes1_K)(1_I\otimes B)$ by {prf:ref}`prop-properties-of-kronecker-products`(5).
In the lexicographic order $1_I\otimes B$ has $|I|$ blocks $B$ on the diagonal and zeros elsewhere, so $\det(1_I\otimes B)=\det(B)^{|I|}$
by {prf:ref}`prop-block-triangular-matrices`(2). By {prf:ref}`prop-properties-of-kronecker-products`(4) the matrix
$A\otimes1_K$ arises from $1_K\otimes A$ when the rows and the columns are renamed by the same bijection, so
$\det(A\otimes1_K)=\det(1_K\otimes A)=\det(A)^{|K|}$. The formula follows from {prf:ref}`thm-determinant-product`. A matrix in $M_I(R)$
is invertible if and only if its determinant is a unit ({prf:ref}`cor-invertible-matrices`(1)), and a product of elements of $R$ is a
unit if and only if all factors are units. As $|I|$ and $|K|$ are at least $1$, the second statement follows.

(2) For $z=(z_{jl})\in R^{J\times L}$ the element of $(A\otimes1_L)z$ with the index $(i,l)$ is $\sum_{j\in J}a_{ij}z_{jl}$. So
$A\otimes1_L$ applies $A$ to each of the $|L|$ columns $(z_{jl})_{j\in J}$. If $A$ is injective, that is, if $x\mapsto Ax$ is injective,
then $A\otimes1_L$ is injective, and the converse holds if $L$ is not empty. The same is true for surjective maps. For $1_I\otimes B$,
which applies $B$ to each of the families $(z_{il})_{l\in L}$ of an element of $R^{I\times L}$, we have the same statements with the
condition that $I$ is not empty. The ring $R$ is commutative, so {prf:ref}`prop-properties-of-kronecker-products`(5) gives the two
factorisations

$$
A\otimes B=(A\otimes1_K)(1_J\otimes B)=(1_I\otimes B)(A\otimes1_L).
$$

If $A$ and $B$ are injective, the first one shows that $A\otimes B$ is injective. Conversely, let $A\otimes B$ be injective. Then the
factors on the right, $1_J\otimes B$ and $A\otimes1_L$, are injective. As $J$ and $L$ are not empty, $B$ and $A$ are injective. In the
same way, $A\otimes B$ is surjective if $A$ and $B$ are, and if $A\otimes B$ is surjective, then the factors on the left, $A\otimes1_K$
and $1_I\otimes B$, are surjective, and so are $A$ and $B$ if $K$ and $I$ are not empty.

(3) Let $r=\operatorname{rank}(A)$ and $s=\operatorname{rank}(B)$. We number the sets of indices. By {prf:ref}`thm-rank-normal-form`
there are invertible matrices $U$, $V$, $U'$, and $V'$ over $F$ such that the entry of $UAV$ in the row $i$ and the column $j$ is $1$ if
$i=j\leq r$ and $0$ otherwise, and such that $U'BV'$ has this form with $s$ instead of $r$. By
{prf:ref}`prop-properties-of-kronecker-products`(5) and (6) the matrices $U\otimes U'$ and $V\otimes V'$ are invertible and

$$
(U\otimes U')(A\otimes B)(V\otimes V')=(UAV)\otimes(U'BV').
$$

So $A\otimes B$ has the rank of the matrix on the right ({prf:ref}`prop-rank-inequalities`(3)). The columns of this matrix with the
indices $(j,l)$, $j\leq r$, $l\leq s$, have exactly one nonzero entry, a $1$ in the row $(j,l)$, and all other columns are zero. So its
rank is $rs$.
:::

The exponent of $\det A$ is the size of $B$, and conversely. A check is the case $B=(b)$ of size $1$ and $A\in M_m(R)$, where
$A\otimes B=bA$ has the determinant $b^m\det A$. In item (2) the conditions on the sets of indices are needed: if $L$ is empty, then
$R^{J\times L}=0$ and $A\otimes B$ is injective for every $A$. Item (3) applies to matrices over an integral domain, with the rank over
the field of fractions. Over other commutative rings there is no such formula, because a product of nonzero entries can be zero. For
example, $(2)\otimes(2)=(0)$ over $\mathbb{Z}/4\mathbb{Z}$, although $(2)\neq(0)$.

(sec-eigenvalues-of-kronecker-products)=
## Eigenvalues

:::{prf:theorem} Eigenvalues of Kronecker products and Kronecker sums
:label: thm-eigenvalues-of-kronecker-products

Let $F$ be a field, let $A\in M_I(F)$ and $B\in M_K(F)$, let $m=|I|$ and $n=|K|$, and suppose that there are elements
$\lambda_1,\dots,\lambda_m$ and $\mu_1,\dots,\mu_n$ of $F$ with

$$
\chi_A=\prod_{p=1}^m(t-\lambda_p)\qquad\text{and}\qquad\chi_B=\prod_{q=1}^n(t-\mu_q).
$$

For a polynomial $\varphi=\sum_{r,s}c_{rs}x^ry^s\in F[x,y]$ let $\varphi(A,B)=\sum_{r,s}c_{rs}\,A^r\otimes B^s\in M_{I\times K}(F)$. Then

$$
\chi_{\varphi(A,B)}=\prod_{p=1}^m\prod_{q=1}^n\bigl(t-\varphi(\lambda_p,\mu_q)\bigr).
$$

In particular $A\otimes B$ has the characteristic polynomial $\prod_{p,q}(t-\lambda_p\mu_q)$, and the *Kronecker sum*
$A\otimes1_K+1_I\otimes B$ of $A$ and $B$ has the characteristic polynomial $\prod_{p,q}(t-\lambda_p-\mu_q)$.
:::

:::{prf:proof}
We number $I$ and $K$ and order the pairs lexicographically. By {prf:ref}`thm-triangularisable-endomorphisms` there are invertible
matrices $U\in M_m(F)$ and $V\in M_n(F)$ such that $T=U^{-1}AU$ and $T'=V^{-1}BV$ are upper triangular. Similar matrices have the same
characteristic polynomial ({prf:ref}`def-characteristic-polynomial-endomorphism`), and the characteristic polynomial of an upper
triangular matrix is the product of the $t-d$ for its diagonal entries $d$ ({prf:ref}`prop-characteristic-polynomial`(3)). The
factorisation of a polynomial in $F[t]$ is unique, so the diagonal entries of $T$ are $\lambda_1,\dots,\lambda_m$ in some order, and those
of $T'$ are $\mu_1,\dots,\mu_n$. We may assume that they occur in this order. By
{prf:ref}`prop-properties-of-kronecker-products`(5) and (6) we have

$$
(U\otimes V)^{-1}(A^r\otimes B^s)(U\otimes V)=(U^{-1}A^rU)\otimes(V^{-1}B^sV)=T^r\otimes T'^s
$$

for all $r,s\geq0$. So $\varphi(A,B)$ is similar to $\varphi(T,T')$, and it is enough to compute the characteristic polynomial of this
matrix.

The matrix $T^r$ is upper triangular with the diagonal entries $\lambda_p^r$, and $T'^s$ is upper triangular with the diagonal entries
$\mu_q^s$. If the entry of $T^r\otimes T'^s$ in the row $(p,q)$ and the column $(p',q')$ is not zero, then $p\leq p'$ and $q\leq q'$, so
$(p,q)$ is equal to $(p',q')$ or comes before it. Hence $T^r\otimes T'^s$ is upper triangular, with the entry $\lambda_p^r\mu_q^s$ in the
place $(p,q)$ of the diagonal. So $\varphi(T,T')$ is upper triangular with the diagonal entries $\varphi(\lambda_p,\mu_q)$, and
{prf:ref}`prop-characteristic-polynomial`(3) gives the formula. The two special cases are $\varphi=xy$ and $\varphi=x+y$.
:::

If $\chi_A$ or $\chi_B$ is not a product of factors of degree $1$ over $F$, the theorem can be applied over an extension field in which
they factor, because the characteristic polynomials stay the same ({prf:ref}`prop-characteristic-polynomial`(2)). For eigenvectors
one inclusion is simple: if $Av=\lambda v$ and $Bw=\mu w$ with $v\neq0$ and $w\neq0$, then the column $v\otimes w=(v_iw_k)_{(i,k)}$ is not
zero, and $\varphi(A,B)(v\otimes w)=\varphi(\lambda,\mu)(v\otimes w)$. But these columns do not always span the eigenspaces of
$\varphi(A,B)$. If $A=B$ is the $2\times2$ matrix with the entry $1$ in the upper right corner and zeros elsewhere, then $A\otimes B$ has
rank $1$ and a kernel of dimension $3$, while all products $v\otimes w$ of eigenvectors are multiples of one column.

(sec-linear-matrix-equations)=
## Linear matrix equations

:::{prf:proposition} Matrix equations as systems of linear equations
:label: prop-vectorisation-of-matrix-equations

Let $S$ be a ring. For a matrix $X=(x_{jk})\in M_{J,K}(S)$ let $\operatorname{vec}X\in S^{K\times J}$ be the column with the entries
$(\operatorname{vec}X)_{(k,j)}=x_{jk}$. For numbered sets $J$ and $K$ and the lexicographic order of $K\times J$, this is the column that
consists of the columns of $X$, one below the other.

1. The map $\operatorname{vec}\colon M_{J,K}(S)\to S^{K\times J}$ is bijective, with
   $\operatorname{vec}(X+Y)=\operatorname{vec}X+\operatorname{vec}Y$, $\operatorname{vec}(cX)=c\operatorname{vec}X$, and
   $\operatorname{vec}(Xc)=(\operatorname{vec}X)c$ for $X,Y\in M_{J,K}(S)$ and $c\in S$.
1. If $A\in M_{I,J}(S)$ and $X\in M_{J,K}(S)$, then $\operatorname{vec}(AX)=(1_K\otimes A)\operatorname{vec}X$.
1. Let $S$ be commutative. If $A\in M_{I,J}(S)$, $X\in M_{J,K}(S)$, and $B\in M_{K,L}(S)$, then

   $$
   \operatorname{vec}(AXB)=(B^{\mathsf T}\otimes A)\operatorname{vec}X.
   $$

   So for $A_1,\dots,A_r\in M_{I,J}(S)$, $B_1,\dots,B_r\in M_{K,L}(S)$, and $C\in M_{I,L}(S)$ a matrix $X\in M_{J,K}(S)$ satisfies
   $A_1XB_1+\dots+A_rXB_r=C$ if and only if

   $$
   \bigl(B_1^{\mathsf T}\otimes A_1+\dots+B_r^{\mathsf T}\otimes A_r\bigr)\operatorname{vec}X=\operatorname{vec}C.
   $$
:::

:::{prf:proof}
(1) The entries of $\operatorname{vec}X$ are the entries of $X$ with other names. (2) The entry of $(1_K\otimes A)\operatorname{vec}X$
with the index $(k,i)$ is $\sum_{j\in J}a_{ij}x_{jk}$, because the entry of $1_K\otimes A$ in the row $(k,i)$ and the column $(k',j)$ is
$a_{ij}$ if $k=k'$ and $0$ otherwise. This is the entry of $AX$ in the row $i$ and the column $k$. (3) The entry of
$\operatorname{vec}(AXB)$ with the index $(l,i)$ is

$$
\sum_{j\in J}\sum_{k\in K}a_{ij}x_{jk}b_{kl}=\sum_{(k,j)\in K\times J}(b_{kl}a_{ij})x_{jk},
$$

and $b_{kl}a_{ij}$ is the entry of $B^{\mathsf T}\otimes A$ in the row $(l,i)$ and the column $(k,j)$. The last statement follows from
this and from (1).
:::

The order of the factors depends on the convention. If the rows of $X$ are put one after the other, that is, if $x_{jk}$ gets the index
$(j,k)$, then the matrix in item (3) is $A\otimes B^{\mathsf T}$, by {prf:ref}`prop-properties-of-kronecker-products`(4). Item (3)
fails over noncommutative rings, already for matrices with one row and one column, where the two sides are $axb$ and $bax$. It holds over
every ring if the entries of $B$ commute with all elements of the ring, by the same proof.

:::{prf:theorem} The equation $AX-XB=C$
:label: thm-solvability-of-sylvester-equation

Let $R$ be a commutative ring, let $m=|I|$ and $n=|K|$, let $A\in M_I(R)$ and $B\in M_K(R)$, and let $T$ be the endomorphism
$X\mapsto AX-XB$ of the module $M_{I,K}(R)$.

1. We have $\operatorname{vec}(T(X))=(1_K\otimes A-B^{\mathsf T}\otimes1_I)\operatorname{vec}X$ for all $X\in M_{I,K}(R)$. If $R$ is a
   field and $\chi_A=\prod_{p=1}^m(t-\lambda_p)$ and $\chi_B=\prod_{q=1}^n(t-\mu_q)$ with $\lambda_p,\mu_q\in R$, then

   $$
   \chi_T=\prod_{p=1}^m\prod_{q=1}^n\bigl(t-(\lambda_p-\mu_q)\bigr)\qquad\text{and}\qquad\det T=\prod_{p=1}^m\prod_{q=1}^n(\lambda_p-\mu_q).
   $$
1. If there are $u,v\in R[t]$ with $u\chi_A+v\chi_B=1$, then for every $C\in M_{I,K}(R)$ the equation $AX-XB=C$ has exactly one
   solution $X\in M_{I,K}(R)$.
1. Let $R$ be a field. The equation $AX-XB=C$ has exactly one solution for every $C\in M_{I,K}(R)$ if and only if $\chi_A$ and $\chi_B$
   have no common zero in any extension field of $R$. If they have a common zero in an extension field, then the equation $AX=XB$ has a
   solution $X\neq0$ in $M_{I,K}(R)$, and for some $C$ the equation $AX-XB=C$ has no solution.
:::

:::{prf:proof}
Let $N=1_K\otimes A-B^{\mathsf T}\otimes1_I$.

(1) The first formula is {prf:ref}`prop-vectorisation-of-matrix-equations`(3) for the two products $AX1_K$ and $1_IXB$. The
matrices with one entry $1$ and all other entries $0$ form a basis of $M_{I,K}(R)$, and $\operatorname{vec}$ takes them to the columns of
$1_{K\times I}$. So $N$ is the matrix of $T$ with respect to this basis, and $\chi_T=\chi_N$ and $\det T=\det N$. If $R$ is a field, then
$N=\varphi(B^{\mathsf T},A)$ for $\varphi=y-x$ in the notation of {prf:ref}`thm-eigenvalues-of-kronecker-products`. As
$\chi_{B^{\mathsf T}}=\chi_B$ ({prf:ref}`prop-characteristic-polynomial`(2)), that theorem gives $\chi_T$. The constant term of
$\chi_T$ is $(-1)^{mn}\det T$ ({prf:ref}`prop-characteristic-polynomial`(1)), which gives $\det T$.

(2) Let $G$ and $H$ be the endomorphisms $X\mapsto AX$ and $X\mapsto XB$ of $M_{I,K}(R)$. They commute, and $T=G-H$. For $f\in R[t]$ we
have $f(G)(X)=f(A)X$ and $f(H)(X)=Xf(B)$. So $\chi_A(G)=0$ and $\chi_B(H)=0$ by {prf:ref}`thm-cayley-hamilton`. If we insert $H$ into
$u\chi_A+v\chi_B=1$, we get $u(H)\chi_A(H)=1$. Let $\chi_A=\sum_rc_rt^r$. Since

$$
G^r-H^r=(G-H)(G^{r-1}+G^{r-2}H+\dots+H^{r-1})\qquad(r\geq1),
$$

there is an endomorphism $W$, a polynomial in $G$ and $H$ with coefficients in $R$, with $\chi_A(G)-\chi_A(H)=TW$. So $TW=-\chi_A(H)$ and
$TWu(H)=-1$. The endomorphisms $T$, $W$, and $u(H)$ commute, so $T$ is bijective with the inverse $-Wu(H)$.

(3) Suppose first that $\chi_A$ and $\chi_B$ have no common zero in any extension field. Then they have no common divisor of positive
degree in $R[t]$, because such a divisor would have a zero in its splitting field ({prf:ref}`thm-splitting-field`(1)), and this would
be a zero of $\chi_A$ and of $\chi_B$. So the ideal of $R[t]$ generated by $\chi_A$ and $\chi_B$, which has one generator, contains $1$,
and (2) applies. Now let $\chi_A$ and $\chi_B$ have a common zero in an extension field of $R$, and let $R'$ be a splitting field of
$\chi_A\chi_B$ over this extension field ({prf:ref}`thm-splitting-field`(1)). Over $R'$ both polynomials are products of factors of
degree $1$, and they have a common zero. By (1), applied to $A$ and $B$ as matrices over $R'$, we have $\det N=0$ in $R'$. The determinant
of $N$ is the same in $R$ and in $R'$ ({prf:ref}`prop-determinant-rules`(2)), so $\det N=0$ in $R$. By
{prf:ref}`cor-invertible-matrices` there is $z\neq0$ with $Nz=0$, and the map $z\mapsto Nz$ is not surjective. By (1) the same holds
for $T$.
:::

The equation $AX-XB=C$ is called the *Sylvester equation*. For $AX+XB=C$ we replace $B$ by $-B$. So if $\chi_A=\prod_p(t-\lambda_p)$
and $\chi_B=\prod_q(t-\mu_q)$ over a field, then $AX+XB=C$ has exactly one solution for every $C$ if and only if $\lambda_p+\mu_q\neq0$
for all $p$ and $q$. If $I$ or $K$ is empty, then $M_{I,K}(R)=0$, one of the polynomials is $1$, and the statements are true.

(sec-hadamard-products-of-matrices)=
## Hadamard products

:::{prf:definition} Hadamard product
:label: def-hadamard-product

Let $S$ be a ring, let $I$ and $J$ be finite sets, and let $A=(a_{ij})$ and $B=(b_{ij})$ be matrices in $M_{I,J}(S)$. The *Hadamard
product* of $A$ and $B$, also called the *Schur product* or the *entrywise product*, is the matrix $A\circ B\in M_{I,J}(S)$ with
the entries $a_{ij}b_{ij}$.
:::

:::{prf:proposition} Properties of Hadamard products
:label: prop-properties-of-hadamard-products

Let $S$ be a ring, and let $A=(a_{ij})$ and $B=(b_{ij})$ be matrices in $M_{I,J}(S)$.

1. With the addition of matrices and the product $\circ$ the set $M_{I,J}(S)$ is a ring. Its unit element is the matrix in which all
   entries are $1$. The ring is commutative if $S$ is commutative. Moreover $(A\circ B)^{\mathsf T}=A^{\mathsf T}\circ B^{\mathsf T}$.
1. We have $(A\circ B)_{ij}=(A\otimes B)_{(i,i),(j,j)}$ for $i\in I$ and $j\in J$. So $A\circ B$ is the submatrix of $A\otimes B$ that
   consists of the rows with the indices $(i,i)$ and the columns with the indices $(j,j)$. If $E_I\in M_{I\times I,\,I}(S)$ is the matrix
   whose entry in the row $(i,i')$ and the column $p$ is $1$ if $i=i'=p$ and $0$ otherwise, then

   $$
   A\circ B=E_I^{\mathsf T}(A\otimes B)E_J.
   $$
1. If $S$ is a field, then $\operatorname{rank}(A\circ B)\leq\operatorname{rank}(A)\operatorname{rank}(B)$.
1. If $C,D\in M_{K,L}(S)$ and every entry of $B$ commutes with every entry of $C$, then
   $(A\otimes C)\circ(B\otimes D)=(A\circ B)\otimes(C\circ D)$.
1. Let $x\in S^I$ and $y\in S^J$, and let $D_x\in M_I(S)$ and $D_y\in M_J(S)$ be the diagonal matrices with the diagonal entries $x_i$
   and $y_j$. Then $x^{\mathsf T}(A\circ B)y$ is the sum of the diagonal entries of $D_xA(BD_y)^{\mathsf T}$. In particular, the sum of all
   entries of $A\circ B$ is the sum of the diagonal entries of $AB^{\mathsf T}$.
:::

:::{prf:proof}
(1) The operations are those of the ring $S$ in each entry, so the laws hold in $M_{I,J}(S)$ because they hold in $S$. The rule for
transposes is clear from the entries: both sides have the entry $a_{ij}b_{ij}$ in the row $j$ and the column $i$. (2) By definition
$(A\otimes B)_{(i,i),(j,j)}=a_{ij}b_{ij}$. The entry of $E_I^{\mathsf T}(A\otimes B)E_J$ in the row $p$ and the column $q$ is the sum of
the elements $(E_I)_{(i,i'),p}\,a_{ij}b_{i'j'}\,(E_J)_{(j,j'),q}$ over all $i,i'\in I$ and $j,j'\in J$, and only $i=i'=p$ and $j=j'=q$
contribute to it, with $a_{pq}b_{pq}$. (3) By (2) and {prf:ref}`prop-rank-inequalities`(1) the rank of $A\circ B$ is at most that
of $A\otimes B$, which is $\operatorname{rank}(A)\operatorname{rank}(B)$ by
{prf:ref}`thm-determinant-and-rank-of-kronecker-products`(3). (4) The entries in the row $(i,k)$ and the column $(j,l)$ are
$a_{ij}c_{kl}b_{ij}d_{kl}$ and $a_{ij}b_{ij}c_{kl}d_{kl}$, and $c_{kl}b_{ij}=b_{ij}c_{kl}$. (5) The entry of $D_xA$ in the row $i$ and the
column $j$ is $x_ia_{ij}$, and the entry of $(BD_y)^{\mathsf T}$ in the row $j$ and the column $i$ is $b_{ij}y_j$. So the sum of the
diagonal entries of the product is $\sum_{i\in I}\sum_{j\in J}x_ia_{ij}b_{ij}y_j=x^{\mathsf T}(A\circ B)y$. For the last statement let all
$x_i$ and $y_j$ be $1$.
:::

If $I=J$, then the indices $(i,i)$ of the rows and of the columns in item (2) are the same, and $A\circ B$ is a principal submatrix of
$A\otimes B$. So $A\circ B$ inherits from $A\otimes B$ every property that passes to principal submatrices. The Hadamard product has no
simple relation to the product of matrices. In particular, $\det(A\circ B)$ is not determined by $\det A$ and $\det B$: the matrix $1_2$
and the matrix with the rows $(1,1)$ and $(1,2)$ have the determinant $1$, but $1_2\circ1_2=1_2$ has the determinant $1$ and the Hadamard
square of the other one has the determinant $3$.

(sec-example-of-kronecker-products)=
## An example

:::{prf:example} Two matrices with two rows
:label: ex-kronecker-products-of-small-matrices

Let

$$
A=\begin{pmatrix}1&2\\2&1\end{pmatrix}\qquad\text{and}\qquad B=\begin{pmatrix}1&1\\0&2\end{pmatrix}
$$

in $M_2(\mathbb{Q})$. The matrices $A\otimes B$ and $A\circ B$ are displayed at the beginning of this page.

1. We have $\chi_A=(t-3)(t+1)$ and $\chi_B=(t-1)(t-2)$. So $\det(A\otimes B)=(-3)^2\cdot2^2=36$, the eigenvalues of $A\otimes B$ are
   $3$, $6$, $-1$, and $-2$, and those of the Kronecker sum $A\otimes1+1\otimes B$ are $4$, $5$, $0$, and $1$.
1. For a matrix $X$ with the rows $(x,y)$ and $(z,w)$ we have

   $$
   AXB=\begin{pmatrix}x+2z&x+2z+2y+4w\\2x+z&2x+z+4y+2w\end{pmatrix}
   \quad\text{and}\quad
   (B^{\mathsf T}\otimes A)\operatorname{vec}X
   =\begin{pmatrix}1&2&0&0\\2&1&0&0\\1&2&2&4\\2&1&4&2\end{pmatrix}\begin{pmatrix}x\\z\\y\\w\end{pmatrix}
   =\begin{pmatrix}x+2z\\2x+z\\x+2z+2y+4w\\2x+z+4y+2w\end{pmatrix}.
   $$
1. The equation $AX-XB=C$ has exactly one solution for every $C\in M_2(\mathbb{Q})$. The equation $AX+XB=0$ has the solution $X\neq0$
   with the rows $(1,-1)$ and $(-1,1)$.
1. We have $\det(A\circ B)=2$ and $\det(A)\det(B)=-6$.
:::

:::{prf:proof}
(1) The characteristic polynomials are $t^2-2t-3$ and $(t-1)(t-2)$, so $\det A=-3$ and $\det B=2$. The rest is
{prf:ref}`thm-determinant-and-rank-of-kronecker-products`(1) and {prf:ref}`thm-eigenvalues-of-kronecker-products`: the products are
$3\cdot1$, $3\cdot2$, $-1\cdot1$, and $-1\cdot2$, and the sums are $3+1$, $3+2$, $-1+1$, and $-1+2$. The product of the four eigenvalues
of $A\otimes B$ is $36$, as it must be. (2) The matrix $AX$ has the rows $(x+2z,\,y+2w)$ and $(2x+z,\,2y+w)$. The first column of $AXB$ is
that of $AX$, and the second column of $AXB$ is the first column of $AX$ plus twice the second one. (3) The characteristic polynomials of
$A$ and $B$ have no common zero, so the first statement is {prf:ref}`thm-solvability-of-sylvester-equation`(3). For the given $X$ we
have $AX=-X$ and $XB=X$. (4) The determinants of the matrices with two rows are computed directly.
:::

% history

In 1858 Zehfuss considered two systems of linear equations and multiplied each equation of the first system with each equation of the
second one. The products of an unknown of the first system and an unknown of the second one are the unknowns of the new system. For
determinants $p$ of order $m$ and $P$ of order $M$, Zehfuss found that the new system has the determinant $p^MP^m$, by a computation that
is carried out for the orders $4$ and $2$ and is said to extend to all orders (pp. 298–300 of {cite}`Zehfuss1858`). A paper of Hensel, dated
May 1889, gives another proof of this formula, for matrices whose entries are independent variables (pp. 318–319 of {cite}`Hensel1890`).
Hensel reports that Kronecker had stated the theorem in lectures on algebra some time before and had proved it with the multiplication
theorem for determinants, which is also used on this page, and that Rados had treated the question with the methods of Grassmann
(p. 319 of {cite}`Hensel1890`). According to Conrad, the name Kronecker product is based on this report, and it is not historically accurate
(Remark 2.10, p. 5 of {cite}`ConradTensorProductsII`). In papers of the 1930s the matrix is also called the direct product matrix
(p. 461 of {cite}`Roth1934`), and Rutherford named it after Zehfuss (p. 801 of {cite}`Rutherford1933`).

In 1900 a long paper of Stephanos treated the theory of the product. Stephanos calls the product of two bilinear forms in this sense their
conjunction, and derives from the rule for mixed products the formulas for inverses, powers, and determinants, of which the last one is
attributed to Kronecker (Nos. 7–11, pp. 82–87 of {cite}`Stephanos1900`). The paper also contains the rule for transposes and the product of
three matrices (Nos. 12 and 18, pp. 88 and 95 of {cite}`Stephanos1900`). The theorem on the eigenvalues of $\varphi(A,B)$ for a polynomial
$\varphi$ is stated there in full, with the cases of $A\otimes B$, $A\otimes1+1\otimes B$, and $A\otimes1-1\otimes B$; it is proved for
matrices that can be diagonalised and extended to all others by continuity (No. 13, pp. 88–90 of {cite}`Stephanos1900`). According to
Stephanos, the formula for the characteristic polynomial of $A\otimes B$ had appeared in an earlier note of 1899
(p. 90 of {cite}`Stephanos1900`). In 1934 Roth determined, over the complex numbers, the elementary divisors of $A\otimes B$ and of
$\rho A\otimes1+\sigma1\otimes B$ with nonzero numbers $\rho$ and $\sigma$, which contain more information than the characteristic
polynomials (Theorems 1 and 2, pp. 463–465 of {cite}`Roth1934`). The manuscript of Gallier and Quaintance has the theorem for $A\otimes B$ and
the Kronecker sum, for complex matrices of the same size, as a problem (Problem 41.3, pp. 1539–1541 of {cite}`GallierQuaintance2026`).

Sylvester showed in 1884 that for square matrices $p$ and $q$ of the same order the equation $px=xq$ has a solution $x\neq0$ if and only
if $p$ and $q$ have a common eigenvalue, and that the determinant of the corresponding system of linear equations is, up to a numerical
factor, the resultant of the two characteristic polynomials (pp. 176–177 of {cite}`Sylvester1912`). Stephanos stated that the determinant of
$A\otimes1-1\otimes B$ is the resultant of the characteristic polynomials of $A$ and $B$, for matrices of any two orders (No. 13, p. 90 of {cite}`Stephanos1900`). In another note of 1884 Sylvester recalls that an operator $x\mapsto\sum_ip_ixp_i'$ on the matrices of order
$\omega$ gives a matrix of order $\omega^2$, and names its determinant (pp. 199–200 of {cite}`Sylvester1912`). According to Roth, MacDuffee
was perhaps the first to see that this matrix is a sum of Kronecker products. Roth himself gave the form of this matrix for rectangular
matrices, with the rows or with the columns of $x$ put one after the other, and a criterion for the solvability in terms of ranks
(Section 3, pp. 466–468 of {cite}`Roth1934`).

In 1911 Schur multiplied two bilinear forms in infinitely many variables coefficient by coefficient and proved that the result is bounded
if the two forms are bounded (Theorem III, p. 8 of {cite}`Schur1911`). The same paper contains the theorem that the entrywise product of two
nonnegative Hermitian forms in $n$ variables is nonnegative (Theorem VII, p. 14 of {cite}`Schur1911`). Marcus and Khan observed in 1959 that
the Hadamard product, a name for which they refer to a book of Halmos, is a principal submatrix of the Kronecker product, and derived from
this the theorem of Schur and estimates for eigenvalues (pp. 81–83 of {cite}`MarcusKhan1959`). A note of Ballantine of 1968 mentions the names
Hadamard product and Schur product (p. 365 of {cite}`Ballantine1968`) and contains the inequality for the rank, over every field, with a short
proof that writes a matrix of rank $r$ as a sum of $r$ matrices of rank $1$ (Remark, p. 366 of {cite}`Ballantine1968`).

The book of Lombardi and Quitté on commutative algebra mentions Kronecker products of projection matrices as an argument for matrices
whose rows and columns have arbitrary finite sets of indices (Chapter V, Proposition 5.2, p. 261 of {cite}`LombardiQuitte2024`). The rules for
the product are listed in the manuscript of Gallier and Quaintance (Definition 5.4, pp. 161–162 of {cite}`GallierQuaintance2026`), and the
notes of Conrad treat the determinant, eigenvalues, and injective and surjective maps in the language of modules (Theorem 2.3, Example 2.7, and Theorems 2.12 and 3.12, pp. 2–13 of {cite}`ConradTensorProductsII`). The text of Conrad consists of lecture notes and that of
Gallier and Quaintance is a book manuscript; neither has been refereed.

% formalisation-note

The Kronecker product is in Mathlib in the file `Mathlib/LinearAlgebra/Matrix/Kronecker.lean` (by Filippo A. E. Nuccio and Eric
Wieser), with its rules and its determinant, for matrices with any sets of indices, as on this page. The other files are in the same
directory: the vectorisation in `Vec.lean` (by Eric Wieser), with the convention of this page that the columns are put one below
the other, so that the matrix of $X\mapsto AXB$ is $B^{\mathsf T}\otimes A$, also over a noncommutative ring if the entries of $B$ are
central; the Hadamard product in `Hadamard.lean` (by Lu-Ming Zhang); and the inverse of $A\otimes B$ in
`NonsingularInverse.lean` (by Anne Baanen and Lu-Ming Zhang) and in `GeneralLinearGroup/Defs.lean` (by Chris
Birkbeck). Mathlib states the rule for mixed products and the inverse for commutative semirings and rings, and this page states them under
the condition that certain entries commute, or with the order of the factors changed. That tensor products of surjective linear maps are
surjective is in `Mathlib/LinearAlgebra/TensorProduct/RightExactness.lean` (by Antoine Chambert-Loir), and that tensor products
of injective linear maps between flat modules are injective is in `Mathlib/RingTheory/Flat/Basic.lean` (by Johan Commelin,
Jujian Zhang, and Yongle Hu). Other statements were not found in Mathlib, but they are in Tau Ceti, in the directory
`TauCeti/LinearAlgebra/Matrix` (by the Tau Ceti contributors): the characteristic polynomial of $A\otimes B$ in
`Kronecker/Charpoly.lean`, the equation $AX-XB=C$ in `Charpoly/Sylvester.lean` for matrices of the same size with
coprime characteristic polynomials over a commutative ring and in `SylvesterMap.lean` for rectangular matrices $X$ over an
algebraically closed field, and the inequality for the rank of a Hadamard product in `Rank/Hadamard.lean`. The rank of
$A\otimes B$ is there in the language of modules, in `TauCeti/LinearAlgebra/Dimension/TensorProduct.lean`: the tensors
$x\otimes y$ with $x$ and $y$ in two free submodules $P$ and $Q$, over an integral domain, span a submodule whose rank is the product of
the ranks of $P$ and $Q$. For the images $P$ and $Q$ of two matrices over a field, this submodule is the image of the tensor product of
the two maps, by a statement in `Mathlib/LinearAlgebra/TensorProduct/Map.lean` (by Kenny Lau and Mario Carneiro). That the
Hadamard product is a submatrix of the Kronecker product is in `Vec.lean` as an identity of bilinear forms, which is the formula
with $E_I$ and $E_J$ in {prf:ref}`prop-properties-of-hadamard-products`(2) multiplied by a row and a column; the form with entries
is not a declaration. No declarations were found for the rank of $A\otimes B$ in the language of matrices, for the converse directions in
{prf:ref}`thm-determinant-and-rank-of-kronecker-products`(1) and (2), and for the characteristic polynomials of the Kronecker sum and
of $\varphi(A,B)$.
