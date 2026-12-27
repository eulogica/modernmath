(sec-determinants)=
# Determinants

The determinant of a square matrix is a polynomial in its entries that decides whether the matrix is invertible. As a function of the
columns it is linear in each of them, vanishes when two of them are equal, and has the value $1$ at the unit matrix; these properties
determine it. For a matrix with two rows and two columns it is $a_{11}a_{22}-a_{12}a_{21}$. For example, the matrix with rows $(1,2)$ and
$(3,4)$ has determinant $-2$; it is invertible over the rational numbers, where $-2$ has an inverse, but not over the integers.

This page contains the definition of multilinear and alternating maps ({prf:ref}`def-alternating-multilinear-map`), with the effect of
operations on their arguments ({prf:ref}`prop-alternating-maps`); the definition of the determinant by the Leibniz formula
({prf:ref}`def-determinant`) and the determinant of the transpose ({prf:ref}`prop-determinant-transpose`); the description of
all alternating maps in $n$ variables on a module with a basis of $n$ elements ({prf:ref}`thm-determinant-alternating-form`); the
determinant of a product ({prf:ref}`thm-determinant-product`) and rules for the computation of determinants
({prf:ref}`prop-determinant-rules`); minors, cofactors, and the adjugate ({prf:ref}`def-adjugate`), with the Laplace expansion
({prf:ref}`thm-laplace-expansion`) and the inverse of a matrix ({prf:ref}`thm-adjugate-inverse` and {prf:ref}`cor-invertible-matrices`);
Cramer's rule ({prf:ref}`thm-cramers-rule`); the determinant of a Vandermonde matrix ({prf:ref}`prop-vandermonde-determinant`); the
characterisation of the bases of a free module ({prf:ref}`prop-bases-of-free-modules`); and the determinant of an endomorphism
({prf:ref}`def-determinant-endomorphism` and {prf:ref}`prop-determinant-endomorphism`).

**Conventions.** On this page $R$ is a commutative ring with unit element $1$, possibly the zero ring, and modules are modules over
$R$. The letters $m$ and $n$ stand for integers $\geq0$. The set of matrices with $m$ rows, $n$ columns, and entries in $R$ is $M_{m,n}(R)$,
and $M_n(R)=M_{n,n}(R)$, with the unit matrix $1_n$. A matrix $A\in M_n(R)$ is *invertible* if there is a matrix $B\in M_n(R)$ with
$AB=BA=1_n$. An element of $R^n$ that stands on the right of a matrix is a column, and $e_1,\dots,e_n$ are the columns of $1_n$.

Elements $v_1,\dots,v_n$ of a module are *linearly independent* if $c_1v_1+\dots+c_nv_n=0$ with $c_i\in R$ implies $c_1=\dots=c_n=0$, and
linearly dependent otherwise. They form a *basis* of the module $M$ if every element of $M$ is a linear combination of them with uniquely
determined coefficients, its *coordinates*. More generally, a family $(c_i)_{i\in I}$ with any index set $I$ is a basis of $M$ if every
element of $M$ is in exactly one way a sum $\sum_{i\in I}r_ic_i$ with $r_i\in R$ and $r_i=0$ for all but finitely many $i$. For vectors in a
vector space this means that they are distinct and that their set is a basis in the sense of {prf:ref}`def-vector-space-basis`.

The set of permutations of $\{1,\dots,n\}$ is $S_n$. The *sign* of $\sigma\in S_n$ is $\operatorname{sgn}(\sigma)=(-1)^k$, where $k$ is the
number of pairs $i<j$ with $\sigma(i)>\sigma(j)$. For $n\geq1$ this is the sign of {prf:ref}`def-alternating-group`, because $k$ is the
number of the negative factors in the product there. As is shown after that definition,
$\operatorname{sgn}(\sigma\tau)=\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)$, and a transposition, which interchanges two elements
and fixes the others, has sign $-1$. Every permutation is a product of transpositions ({prf:ref}`prop-alternating-generators`(1)).

:::{prf:definition} Multilinear and alternating maps
:label: def-alternating-multilinear-map

Let $M$ and $N$ be modules. A map $f\colon M^n\to N$ is *multilinear* if it is linear in each of its $n$ variables when the other
variables are fixed. A multilinear map $f$ is *alternating* if $f(v_1,\dots,v_n)=0$ whenever $v_i=v_j$ for two indices $i\neq j$. If
$N=R$, then $f$ is called a multilinear *form*, or an alternating form, on $M$.
:::

If $n=0$, then $M^n$ has one element, and every map $M^0\to N$ is alternating. The alternating maps
between normed spaces are treated on [](#sec-bounded-alternating-maps).

:::{prf:proposition} Operations on the arguments of an alternating map
:label: prop-alternating-maps

Let $f\colon M^n\to N$ be an alternating map and let $v_1,\dots,v_n\in M$.

1. If $i\neq j$ and $c\in R$, then $f(v_1,\dots,v_n)$ does not change when $v_i$ is replaced by $v_i+cv_j$.
1. For every $\sigma\in S_n$ we have $f(v_{\sigma(1)},\dots,v_{\sigma(n)})=\operatorname{sgn}(\sigma)f(v_1,\dots,v_n)$. In particular the
   value changes its sign when two arguments are interchanged.
1. If one of the $v_i$ is a linear combination of the others, then $f(v_1,\dots,v_n)=0$. This is the case if $R$ is a field and
   $v_1,\dots,v_n$ are linearly dependent.
:::

:::{prf:proof}
(1) By linearity in the $i$-th variable the difference of the two values is $c$ times a value of $f$ at a family in which $v_j$ occurs
twice.

(2) Fix all variables but the $i$-th and the $j$-th, and let $g(x,y)$ be the value of $f$ as a function of these two. Then
$$
0=g(x+y,x+y)=g(x,x)+g(x,y)+g(y,x)+g(y,y)=g(x,y)+g(y,x).
$$
So the formula holds for transpositions. If it holds for $\sigma$ and for $\tau$, for all arguments, put $w_i=v_{\tau(i)}$. Then
$w_{\sigma(i)}=v_{\tau\sigma(i)}$, and the value at these elements is
$\operatorname{sgn}(\sigma)f(w_1,\dots,w_n)=\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)f(v_1,\dots,v_n)$, so the formula holds for
$\tau\sigma$. Every permutation is a product of transpositions.

(3) If $v_i=\sum_{j\neq i}c_jv_j$, then linearity in the $i$-th variable gives a sum of multiples of values of $f$ at families in which
some $v_j$ occurs twice. If $R$ is a field and $\sum_jc_jv_j=0$ with $c_i\neq0$, then $v_i$ is a linear combination of the others.
:::

Conversely, if $f$ is multilinear and changes its sign when two arguments are interchanged, then $2f(v_1,\dots,v_n)=0$ whenever two of the
$v_i$ are equal. So $f$ is alternating if $2y=0$ implies $y=0$ in $N$. This fails in general: over a field of characteristic $2$ the form
$(x,y)\mapsto xy$ is not alternating, though $xy=-yx$.

:::{prf:definition} Determinant
:label: def-determinant

The *determinant* of a matrix $A=(a_{ij})\in M_n(R)$ is the element
$$
\det A=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\,a_{\sigma(1)1}a_{\sigma(2)2}\cdots a_{\sigma(n)n}
$$
of $R$. This expression is called the *Leibniz formula*. If $v_1,\dots,v_n\in R^n$ are the columns of $A$, we also write
$\det(v_1,\dots,v_n)$ for $\det A$.
:::

For $n=0$ there is one permutation, and the empty product is $1$; so the determinant of the empty matrix is $1$. For $n=1$, $n=2$, and $n=3$ the
determinants are $a_{11}$, $a_{11}a_{22}-a_{12}a_{21}$, and
$$
a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{11}a_{23}a_{32}-a_{12}a_{21}a_{33}-a_{13}a_{22}a_{31}.
$$

:::{prf:proposition} Determinant of the transpose
:label: prop-determinant-transpose

For $A\in M_n(R)$ let $A^{\mathsf T}$ be the transposed matrix, whose entry in row $i$ and column $j$ is $a_{ji}$. Then
$\det A^{\mathsf T}=\det A$.
:::

:::{prf:proof}
The product $a_{\sigma(1)1}\cdots a_{\sigma(n)n}$ is equal to $a_{1\tau(1)}\cdots a_{n\tau(n)}$ with $\tau=\sigma^{-1}$, and
$\operatorname{sgn}(\tau)=\operatorname{sgn}(\sigma)$, since $\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)=1$. As $\sigma$ runs through
$S_n$, so does $\tau$, and the Leibniz formula for $A$ becomes the one for $A^{\mathsf T}$.
:::

:::{prf:theorem} Alternating maps and the determinant
:label: thm-determinant-alternating-form

1. The determinant is an alternating form of the $n$ columns of a matrix in $M_n(R)$, and also of its $n$ rows, and $\det 1_n=1$.
1. Let $f\colon M^n\to N$ be an alternating map, let $u_1,\dots,u_n\in M$, let $A=(a_{ij})\in M_n(R)$, and let
   $v_j=\sum_{i=1}^na_{ij}u_i$ for $j=1,\dots,n$. Then
   $$
   f(v_1,\dots,v_n)=\det(A)\,f(u_1,\dots,u_n).
   $$
1. Let $M$ be a module with a basis $b=(b_1,\dots,b_n)$. For $v_1,\dots,v_n\in M$ let $\det_b(v_1,\dots,v_n)$ be the determinant of the
   matrix whose $j$-th column consists of the coordinates of $v_j$ with respect to $b$. Then for every $y\in N$ there is exactly one
   alternating map $f\colon M^n\to N$ with $f(b_1,\dots,b_n)=y$, and $f(v_1,\dots,v_n)=\det_b(v_1,\dots,v_n)\,y$. In particular $\det$ is the only
   alternating form on $R^n$ in $n$ variables that has the value $1$ at $(e_1,\dots,e_n)$.
:::

:::{prf:proof}
(1) Every product in the Leibniz formula has exactly one factor from each column, so $\det$ is multilinear in the columns. Let the columns
$j\neq k$ of $A$ be equal, and let $\tau$ be the transposition that interchanges $j$ and $k$. The products for $\sigma$ and for $\sigma\tau$
are equal, since they differ only in the factors from the columns $j$ and $k$, which are $a_{\sigma(j)j}a_{\sigma(k)k}$ and
$a_{\sigma(k)j}a_{\sigma(j)k}$. Their signs are opposite. As $S_n$ is the disjoint union of the pairs $\{\sigma,\sigma\tau\}$, we get
$\det A=0$. In the formula for $\det 1_n$ only the product for the identity is not zero. The statement about rows follows from
{prf:ref}`prop-determinant-transpose`.

(2) By multilinearity
$$
f(v_1,\dots,v_n)=\sum_{\kappa}a_{\kappa(1)1}\cdots a_{\kappa(n)n}\,f(u_{\kappa(1)},\dots,u_{\kappa(n)}),
$$
where $\kappa$ runs through all maps from $\{1,\dots,n\}$ to itself. The terms in which $\kappa$ is not injective are zero, and for
$\kappa\in S_n$ the value of $f$ is $\operatorname{sgn}(\kappa)f(u_1,\dots,u_n)$ by {prf:ref}`prop-alternating-maps`(2).

(3) By (2), with $u_i=b_i$, an alternating map with $f(b_1,\dots,b_n)=y$ is given by the formula. Conversely, the coordinates of $v\in M$ are
linear functions of $v$, so $(v_1,\dots,v_n)\mapsto\det_b(v_1,\dots,v_n)\,y$ is an alternating map by (1), and its value at $b$ is $y$.
:::

:::{prf:theorem} Determinant of a product
:label: thm-determinant-product

For $A,B\in M_n(R)$ we have $\det(AB)=\det(A)\det(B)$. In particular $\det(AB)=\det(BA)$, and if $P\in M_n(R)$ is invertible, then
$\det(PAP^{-1})=\det A$.
:::

:::{prf:proof}
Let $u_1,\dots,u_n$ be the columns of $A$, and let $B=(b_{ij})$. The $j$-th column of $AB$ is $\sum_ib_{ij}u_i$. By
{prf:ref}`thm-determinant-alternating-form`(2), applied to the form $\det$ on $R^n$, we get $\det(AB)=\det(B)\det(u_1,\dots,u_n)$. The ring
$R$ is commutative, so $\det(AB)=\det(BA)$, and $\det(PAP^{-1})=\det(P^{-1}PA)=\det A$.
:::

:::{prf:proposition} Rules for the computation of determinants
:label: prop-determinant-rules

Let $A\in M_n(R)$.

1. The determinant does not change when a multiple of a column is added to another column. It is multiplied by $c\in R$ when one column is
   multiplied by $c$, and by $\operatorname{sgn}(\sigma)$ when the columns are permuted by $\sigma\in S_n$. The same holds for rows. In particular
   $\det(cA)=c^n\det A$.
1. If $\varphi\colon R\to S$ is a homomorphism of commutative rings and $\varphi(A)$ is the matrix with entries $\varphi(a_{ij})$, then
   $\det\varphi(A)=\varphi(\det A)$.
1. If $B\in M_m(R)$, $C\in M_{m,n}(R)$, and $D\in M_{n,m}(R)$, then
   $$
   \det\begin{pmatrix}B&C\\0&A\end{pmatrix}=\det(B)\det(A)=\det\begin{pmatrix}B&0\\D&A\end{pmatrix}.
   $$
1. If $a_{ij}=0$ for all $i>j$, or if $a_{ij}=0$ for all $i<j$, then $\det A=a_{11}a_{22}\cdots a_{nn}$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-determinant-alternating-form`(1), together with {prf:ref}`prop-alternating-maps`. (2) The Leibniz formula is a
polynomial in the entries with integer coefficients.

(3) Let $X=(x_{ij})$ be the first matrix. If $\sigma\in S_{m+n}$ gives a product that has no factor from the block $0$, then $\sigma(j)\leq m$ for
every $j\leq m$. So $\sigma$ permutes $\{1,\dots,m\}$ and $\{m+1,\dots,m+n\}$, and it is given by a permutation $\sigma'\in S_m$ and a permutation
$\sigma''\in S_n$. The number of pairs $i<j$ with $\sigma(i)>\sigma(j)$ is the sum of these numbers for $\sigma'$ and $\sigma''$, so
$\operatorname{sgn}(\sigma)=\operatorname{sgn}(\sigma')\operatorname{sgn}(\sigma'')$. The sum over all pairs $(\sigma',\sigma'')$ is
$\det(B)\det(A)$. The second equation follows by transposition ({prf:ref}`prop-determinant-transpose`).

(4) This follows from (3) by induction on $n$, with $m=1$.
:::

:::{prf:definition} Minors, cofactors, and the adjugate
:label: def-adjugate

Let $A\in M_n(R)$. For sets $I$ and $J$ of $k$ elements of $\{1,\dots,n\}$ the determinant of the matrix of the entries $a_{ij}$ with $i\in I$
and $j\in J$, in their order, is a *$k$-minor* of $A$, and a *principal* $k$-minor if $I=J$. For $n\geq1$ let
$A_{ij}\in M_{n-1}(R)$ be the matrix that is left when row $i$ and column $j$ of $A$ are deleted. The element $(-1)^{i+j}\det A_{ij}$ is the
*cofactor* of $A$ at $(i,j)$, and the *adjugate* $\operatorname{adj}(A)\in M_n(R)$ is the transpose of the matrix of the cofactors: its
entry in row $i$ and column $j$ is $(-1)^{i+j}\det A_{ji}$. For $n=0$ the adjugate is the empty matrix.
:::

For example
$$
\operatorname{adj}\begin{pmatrix}a&b\\c&d\end{pmatrix}=\begin{pmatrix}d&-b\\-c&a\end{pmatrix},
$$
and $\operatorname{adj}(A)=(1)$ for every matrix $A\in M_1(R)$.

:::{prf:theorem} Laplace expansion
:label: thm-laplace-expansion

Let $n\geq1$ and $A\in M_n(R)$. For every row $i$ and every column $j$
$$
\det A=\sum_{k=1}^n(-1)^{i+k}a_{ik}\det A_{ik}=\sum_{k=1}^n(-1)^{k+j}a_{kj}\det A_{kj}.
$$
:::

:::{prf:proof}
By transposition ({prf:ref}`prop-determinant-transpose`) it suffices to consider the column $j$. It is equal to $\sum_ka_{kj}e_k$, so
$\det A=\sum_ka_{kj}\det A^{(k)}$, where $A^{(k)}$ is the matrix $A$ with $e_k$ as the $j$-th column. We interchange the row $k$ of $A^{(k)}$ with the
rows above it, one after the other, and then the column $j$ with the columns on its left. After these $(k-1)+(j-1)$ interchanges the matrix has the
form

$$
\begin{pmatrix}1&*\\0&A_{kj}\end{pmatrix},
$$

whose determinant is $\det A_{kj}$. By {prf:ref}`prop-determinant-rules` $\det A^{(k)}=(-1)^{k+j}\det A_{kj}$.
:::

:::{prf:theorem} Product of a matrix and its adjugate
:label: thm-adjugate-inverse

For every $A\in M_n(R)$
$$
A\operatorname{adj}(A)=\operatorname{adj}(A)A=\det(A)\,1_n.
$$
:::

:::{prf:proof}
For $n=0$ there is nothing to prove. Let $n\geq1$. The entry of $A\operatorname{adj}(A)$ in row $i$ and column $l$ is
$\sum_k(-1)^{k+l}a_{ik}\det A_{lk}$. By {prf:ref}`thm-laplace-expansion` this is the determinant of the matrix that arises from $A$ when the row
$l$ is replaced by the row $i$. It is $\det A$ for $i=l$, and for $i\neq l$ it is $0$, since two rows are equal. In the same way the expansion along
columns gives the entries of $\operatorname{adj}(A)A$.
:::

:::{prf:corollary} Invertible and singular matrices
:label: cor-invertible-matrices

Let $A\in M_n(R)$.

1. The following are equivalent: $A$ is invertible; there is $B\in M_n(R)$ with $AB=1_n$; there is $B\in M_n(R)$ with $BA=1_n$; the map
   $R^n\to R^n$, $x\mapsto Ax$, is surjective; $\det A$ is a unit of $R$. In this case $A^{-1}=\det(A)^{-1}\operatorname{adj}(A)$.
1. If $R$ is an integral domain, then there is $x\in R^n$ with $x\neq0$ and $Ax=0$ if and only if $\det A=0$. In other words, the columns of $A$
   are linearly independent if and only if $\det A\neq0$.
:::

:::{prf:proof}
(1) If $AB=1_n$ or $BA=1_n$, then $\det(A)\det(B)=1$. If $\det A$ is a unit, then $\det(A)^{-1}\operatorname{adj}(A)$ is an inverse of $A$ by
{prf:ref}`thm-adjugate-inverse`. If $A$ is invertible, the map is surjective. If the map is surjective, choose $b_j\in R^n$ with $Ab_j=e_j$; then
$AB=1_n$ for the matrix $B$ with the columns $b_1,\dots,b_n$.

(2) If $Ax=0$, then $\det(A)x=\operatorname{adj}(A)Ax=0$; so $\det A=0$ if some coordinate of $x$ is not zero. Conversely, let $\det A=0$, and let $K$
be the field of fractions of $R$. By (1) the columns of $A$ do not span $K^n$, so they are linearly dependent over $K$ by
{prf:ref}`prop-dimension-of-subspaces`(2). If we multiply the coefficients of a relation by a common denominator, we get $x\in R^n$ with
$x\neq0$ and $Ax=0$.
:::

:::{prf:theorem} Cramer's rule
:label: thm-cramers-rule

Let $A\in M_n(R)$ and $b\in R^n$. For $i=1,\dots,n$ let $A_i(b)$ be the matrix that arises from $A$ when the $i$-th column is replaced by $b$.

1. If $x\in R^n$ satisfies $Ax=b$, then $\det(A)x_i=\det A_i(b)$ for every $i$.
1. The vector $y=(\det A_1(b),\dots,\det A_n(b))$ is equal to $\operatorname{adj}(A)b$, and $Ay=\det(A)b$.
1. If $\det A$ is a unit of $R$, then $Ax=b$ has exactly one solution $x\in R^n$, and $x_i=\det(A)^{-1}\det A_i(b)$ for every $i$.
:::

:::{prf:proof}
Let $v_1,\dots,v_n$ be the columns of $A$. (1) As $b=\sum_kx_kv_k$, the determinant of $A_i(b)$ is the sum of $x_i\det A$ and of multiples of
determinants with two equal columns. (2) The expansion of $\det A_i(b)$ along the column $i$ is $\sum_k(-1)^{k+i}b_k\det A_{ki}$, which is the $i$-th
coordinate of $\operatorname{adj}(A)b$. So $Ay=A\operatorname{adj}(A)b=\det(A)b$ by {prf:ref}`thm-adjugate-inverse`. (3) By (2)
$\det(A)^{-1}y$ is a solution, and by (1) it is the only one.
:::

:::{prf:proposition} Vandermonde determinant
:label: prop-vandermonde-determinant

Let $x_1,\dots,x_n\in R$, and let $V\in M_n(R)$ be the matrix with entries $x_i^{j-1}$, where $x_i^0=1$. Then
$$
\det V=\prod_{1\leq i<j\leq n}(x_j-x_i).
$$
If $R$ is an integral domain, then $\det V\neq0$ if and only if $x_1,\dots,x_n$ are distinct.
:::

:::{prf:proof}
By induction on $n$; for $n\leq1$ both sides are $1$. Let $n\geq2$. For $j=n,n-1,\dots,2$, in this order, we subtract $x_1$ times the column
$j-1$ from the column $j$. The first row becomes $(1,0,\dots,0)$, and the entry in row $i$ and column $j\geq2$ becomes
$x_i^{j-1}-x_1x_i^{j-2}=(x_i-x_1)x_i^{j-2}$. By {prf:ref}`thm-laplace-expansion`, for the first row, and
{prf:ref}`prop-determinant-rules`(1) we get $\det V=\prod_{i=2}^n(x_i-x_1)\cdot\det V'$, where $V'$ is the matrix for
$x_2,\dots,x_n$. In an integral domain a product is zero if and only if one of the factors is zero.
:::

:::{prf:proposition} Bases of a free module of finite rank
:label: prop-bases-of-free-modules

Let $M$ be a module with a basis $b=(b_1,\dots,b_n)$.

1. If $R$ is not the zero ring, then every basis of $M$ has $n$ elements.
1. Elements $v_1,\dots,v_n$ of $M$ form a basis if and only if they generate the module $M$, and if and only if $\det_b(v_1,\dots,v_n)$, as in
   {prf:ref}`thm-determinant-alternating-form`(3), is a unit of $R$.
:::

:::{prf:proof}
(1) Let $(c_i)_{i\in I}$ be a basis of $M$. Finitely many of the $c_i$ suffice to express $b_1,\dots,b_n$, so they generate $M$. As $1\neq0$
in $R$, no $c_i$ is a linear combination of the others, and $I$ is finite, with $m$ elements, say. The coordinates of the $b_j$ with respect
to the $c_i$ and of the $c_i$ with respect to the $b_j$ are the columns of matrices $P\in M_{m,n}(R)$ and $Q\in M_{n,m}(R)$ with $PQ=1_m$
and $QP=1_n$. Suppose that $n<m$. We add $m-n$ zero columns to $P$ and $m-n$ zero rows to $Q$. The product of the new matrices in $M_m(R)$
is still $PQ=1_m$, but the determinant of the first is $0$; so $0=\det1_m=1$, a contradiction. By symmetry $m<n$ is impossible as well.

(2) Let $A$ be the matrix whose $j$-th column consists of the coordinates of $v_j$ with respect to $b$. The elements $v_j$ generate $M$ if and only
if $x\mapsto Ax$ is a surjective map from $R^n$ to itself, and they form a basis if and only if it is bijective. By
{prf:ref}`cor-invertible-matrices`(1) both hold if and only if $\det A$ is a unit.
:::

:::{prf:definition} Determinant of an endomorphism
:label: def-determinant-endomorphism

Let $M$ be a module with a finite basis $b=(b_1,\dots,b_n)$, and let $f$ be an endomorphism of $M$, that is, a linear map from $M$ to $M$.
The matrix of $f$ with respect to $b$ is the matrix $A=(a_{ij})\in M_n(R)$ with $f(b_j)=\sum_ia_{ij}b_i$. The *determinant* of $f$ is
$\det f=\det A$. It does not depend on the basis: if $R\neq0$, another basis has $n$ elements too by
{prf:ref}`prop-bases-of-free-modules`(1), and the matrix of $f$ with respect to it is $P^{-1}AP$ with an invertible matrix $P$, so
that {prf:ref}`thm-determinant-product` applies; and for $R=0$ all determinants are equal.
:::

:::{prf:proposition} Properties of the determinant of an endomorphism
:label: prop-determinant-endomorphism

Let $M$ be a module with a basis of $n$ elements, and let $f$ and $g$ be endomorphisms of $M$.

1. We have $\det(\mathrm{id}_M)=1$, $\det(fg)=\det(f)\det(g)$, and $\det(cf)=c^n\det(f)$ for $c\in R$. If $h\colon M\to M'$ is an isomorphism, then
   $\det(hfh^{-1})=\det f$.
1. If $\alpha\colon M^n\to N$ is an alternating map, then $\alpha(f(v_1),\dots,f(v_n))=\det(f)\,\alpha(v_1,\dots,v_n)$ for all
   $v_1,\dots,v_n\in M$.
1. The map $f$ is bijective if and only if it is surjective, and if and only if $\det f$ is a unit of $R$. If $R$ is an integral domain, $f$ is
   injective if and only if $\det f\neq0$.
1. Let $R$ be a field, and let $U$ be a subspace of $M$ with $f(U)\subseteq U$. Then $\det f=\det(f|_U)\det(\bar f)$, where $\bar f$ is the
   endomorphism of $M/U$ given by $f$.
:::

:::{prf:proof}
Let $b=(b_1,\dots,b_n)$ be a basis of $M$ and let $A$ be the matrix of $f$. (1) The matrix of $fg$ is the product of the matrices, and the matrix of
$hfh^{-1}$ with respect to the basis $h(b_1),\dots,h(b_n)$ of $M'$ is $A$. (2) The map
$(v_1,\dots,v_n)\mapsto\alpha(f(v_1),\dots,f(v_n))$ is alternating. By parts (3) and (2) of {prf:ref}`thm-determinant-alternating-form`
its value is
$$
\begin{aligned}
{\det}_b(v_1,\dots,v_n)\,\alpha(f(b_1),\dots,f(b_n))&={\det}_b(v_1,\dots,v_n)\det(A)\,\alpha(b_1,\dots,b_n)\\
&=\det(A)\,\alpha(v_1,\dots,v_n).
\end{aligned}
$$

(3) In coordinates $f$ is the map $x\mapsto Ax$ from $R^n$ to itself, so this is {prf:ref}`cor-invertible-matrices`.

(4) Let $b_1,\dots,b_k$ be a basis of $U$ and extend it to a basis $b_1,\dots,b_n$ of $M$ ({prf:ref}`thm-existence-of-bases`). The classes of
$b_{k+1},\dots,b_n$ form a basis of $M/U$, and
$$
A=\begin{pmatrix}B&C\\0&D\end{pmatrix},
$$
where $B$ is the matrix of $f|_U$ and $D$ that of $\bar f$. The formula is {prf:ref}`prop-determinant-rules`(3).
:::

By {prf:ref}`prop-determinant-endomorphism`(1) and (3) the determinant is a homomorphism from the group of automorphisms of $M$ to the group
of units of $R$. For $M=R^n$ the group of automorphisms is the general linear group, and the kernel of the homomorphism is the special
linear group; compare {prf:ref}`def-matrix-groups`, where $R$ is a topological ring.

% history

Leibniz described, in a letter to de l'Hospital of 1693, how to eliminate the unknowns from a
system of linear equations, with a rule for the signs of the products. The letter was not printed
until 1850 and had no influence (pp. 6–10 of {cite}`Muir1906`). The rule that bears the name of
Cramer is in an appendix to his book of 1750 on algebraic curves, where he takes it from the
formulas for one, two, and three unknowns (pp. 11–14 of {cite}`Muir1906`). Vandermonde, in a paper
of 1771, defined the expressions by a recurrence, stated that they change sign when two indices are
interchanged, and deduced that they vanish when two are equal; Muir sees in him the founder of the
theory (pp. 17–24 of {cite}`Muir1906`). In 1772 Laplace gave the expansion as a sum of products of
expressions of smaller order (pp. 24–33 of {cite}`Muir1906`).

The word *determinant* occurs in Gauss's *Disquisitiones arithmeticae* of 1801, for an invariant of
quadratic forms (pp. 63–64 of {cite}`Muir1906`). Cauchy took it over in his memoir of 1812 and gave
it its present meaning (pp. 98–99 of {cite}`Muir1906`). The theorem on the determinant of a product
was found by Binet and by Cauchy independently and at about the same time, in 1812. Binet's version
is the more general one; Cauchy's proof is, in Muir's judgement, the satisfactory one (pp. 80–131 of
{cite}`Muir1906`). Weierstrass defined the determinant by its properties as a function of the rows,
in his lectures of the winter of 1886 to 1887 and already earlier in his seminar. This was published
in 1903, after his death (pp. 271–287 of {cite}`Weierstrass1903`).

The text follows Section 4 of Chapter XIII of the book of Lang {cite:p}`Lang2002`. There the
determinant is defined as an alternating form of the columns with value $1$ at the unit matrix,
its existence is proved by induction with the expansion along a row, and the Leibniz formula is
derived; here the formula is the definition. The determinant of a block triangular matrix and the
sign of a permutation are treated in the same book (Chapter XIV, Exercise 2, and Chapter I,
Proposition 5.3 of {cite}`Lang2002`).
Determinants over commutative rings are also treated in the book of Knapp (Chapter V, Section 2 of
{cite}`Knapp2016a`), which is freely available.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`, except for two declarations on
surjective and on bijective endomorphisms, which are in `Mathlib/RingTheory/OrzechProperty.lean` (by Jz Pan) and in
`Mathlib/Algebra/Module/Equiv` (by Nathaniel Thomas, Jeremy Avigad, and others). Multilinear and alternating maps are in
`Multilinear` (by Sébastien Gouëzel) and `Alternating` (by Eric Wieser and Zhangir Azerbayev). Determinants of matrices, the
adjugate, and the inverse matrix are in `Matrix/Determinant`, `Matrix/Adjugate`, `Matrix/Block`,
`Matrix/NonsingularInverse`, and `Matrix/ToLinearEquiv` (by Kenny Lau, Chris Hughes, Anne Baanen, Lu-Ming Zhang,
Johannes Hölzl, Patrick Massot, Casper Putz, and Wen Yang), determinants of endomorphisms in `Determinant` (by Johannes Hölzl,
Patrick Massot, Casper Putz, and Anne Baanen), and the Vandermonde matrix in `Vandermonde` (by Anne Baanen and Peter Nelson). The
statements on bases of free modules are in `Dimension/StrongRankCondition` (by Kim Morrison) and
`Dimension/OrzechProperty` (by Anne Baanen and Junyan Xu). Mathlib indexes the rows and columns by arbitrary finite sets, defines
the adjugate by Cramer's rule, and gives an endomorphism of a module without a finite basis the determinant $1$. Two statements were not
found in Mathlib in this generality, but they are in Tau Ceti, in the directory `TauCeti/LinearAlgebra` (by the Tau Ceti
contributors): the value of an alternating map at linear combinations of the vectors in `ExteriorPower/Basis.lean`, and the
composition of any alternating map with an endomorphism in `Determinant/Basic.lean`.
