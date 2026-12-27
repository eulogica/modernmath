(sec-matrices-of-linear-maps)=
# Matrices of linear maps and the rank

When bases are chosen, a linear map between modules with finite bases is described by a matrix, and the composition of linear maps becomes
the multiplication of matrices. The matrix depends on the bases. Over a field the only quantity that does not depend on them is the rank,
the dimension of the image: with suitable bases every linear map of rank $r$ has the matrix with $r$ entries $1$ on the diagonal and all
other entries $0$. For example, the derivative of polynomials of degree at most $2$ has rank $2$. In the basis $1,t,t^2$ its matrix has
the entries $1$ and $2$ above the diagonal.

This page contains the matrix of a linear map ({prf:ref}`def-matrix-of-a-linear-map` and
{prf:ref}`thm-matrices-and-linear-maps`), the change of bases ({prf:ref}`prop-change-of-basis`), and the matrix of the transpose
({prf:ref}`prop-matrix-of-the-transpose`); the rank of a matrix ({prf:ref}`def-rank-of-a-matrix`), which is the same for the
rows and for the columns ({prf:ref}`thm-row-rank-column-rank`); estimates for the rank of a product and of a sum
({prf:ref}`prop-rank-inequalities`), with Sylvester's inequality ({prf:ref}`thm-sylvester-rank-inequality`); the normal form of
a matrix up to equivalence ({prf:ref}`thm-rank-normal-form`); criteria for injective and surjective maps
({prf:ref}`prop-rank-and-surjectivity`); the description of the rank by subdeterminants ({prf:ref}`prop-rank-and-minors`);
and the rank of $A^{\mathsf T}A$ ({prf:ref}`prop-rank-of-gram-matrices`).

**Conventions.** On this page $R$ is a commutative ring with unit element and $K$ is a field. The matrices with $m$ rows and $n$
columns and entries in $R$ form the module $M_{m,n}(R)$, with $M_n(R)=M_{n,n}(R)$ and the unit matrix $1_n$, as on the page Determinants
([](#sec-determinants)). The transpose of $A$ is $A^{\mathsf T}$, and elements of $R^n$ are columns. Dual modules, transposes of
linear maps, and dual bases are those of the page Algebraic dual spaces ([](#sec-algebraic-dual-spaces)).

(sec-matrix-of-a-map)=
## The matrix of a linear map

:::{prf:definition} Matrix of a linear map
:label: def-matrix-of-a-linear-map

Let $M$ and $N$ be modules over $R$ with the bases $b=(b_1,\dots,b_n)$ and $c=(c_1,\dots,c_m)$. For $x=x_1b_1+\dots+x_nb_n\in M$ let
$[x]_b\in R^n$ be the column of the coordinates $x_1,\dots,x_n$. The *matrix* of a linear map $f\colon M\to N$ with respect to $b$
and $c$ is the matrix $[f]_b^c\in M_{m,n}(R)$ whose $j$-th column is $[f(b_j)]_c$. In other words,

$$
f(b_j)=\sum_{i=1}^ma_{ij}c_i\quad(j=1,\dots,n),\qquad\text{where }[f]_b^c=(a_{ij}).
$$
:::

If $M=R^n$ and $N=R^m$ with the standard bases, then $f$ is the map $x\mapsto Ax$ for $A=[f]_b^c$.

:::{prf:theorem} Linear maps and matrices
:label: thm-matrices-and-linear-maps

Let $M$, $N$, and $P$ be modules over $R$ with the finite bases $b=(b_1,\dots,b_n)$, $c=(c_1,\dots,c_m)$, and $d=(d_1,\dots,d_l)$.

1. The map $f\mapsto[f]_b^c$ is an isomorphism of modules from $\operatorname{Hom}_R(M,N)$ to $M_{m,n}(R)$.
1. If $f\colon M\to N$ is linear, then $[f(x)]_c=[f]_b^c[x]_b$ for every $x\in M$.
1. If $f\colon M\to N$ and $g\colon N\to P$ are linear, then $[g\circ f]_b^d=[g]_c^d[f]_b^c$.
1. The map $f\mapsto[f]_b^b$ is an isomorphism of algebras from $\operatorname{End}_R(M)$ to $M_n(R)$. If $m=n$, then a linear map
   $f\colon M\to N$ is an isomorphism if and only if the matrix $[f]_b^c$ is invertible, and in this case $[f^{-1}]_c^b=([f]_b^c)^{-1}$.
:::

:::{prf:proof}
(2) If $x=\sum_jx_jb_j$, then $f(x)=\sum_jx_jf(b_j)=\sum_i\bigl(\sum_ja_{ij}x_j\bigr)c_i$.

(1) The map is linear. For every matrix $(a_{ij})$ there is exactly one linear map with $f(b_j)=\sum_ia_{ij}c_i$ for every $j$, because
$b$ is a basis.

(3) By (2) we have $[g]_c^d[f]_b^c[x]_b=[g]_c^d[f(x)]_c=[g(f(x))]_d$ for every $x\in M$. For $x=b_j$ the column $[x]_b$ is the $j$-th
column of $1_n$, so the $j$-th columns of the two matrices are equal.

(4) By (1) and (3) the map is linear, bijective, and multiplicative, and $[\mathrm{id}_M]_b^b=1_n$. If $f$ is an isomorphism, then (3)
gives $[f^{-1}]_c^b[f]_b^c=1_n$ and $[f]_b^c[f^{-1}]_c^b=1_m$. If $m=n$ and $B$ is an inverse of $[f]_b^c$, let $g\colon N\to M$ be the
linear map with $[g]_c^b=B$. By (3) and (1) $g$ is an inverse of $f$.
:::

:::{prf:proposition} Change of bases
:label: prop-change-of-basis

Let $b$ and $b'$ be bases with $n$ elements of a module $M$ over $R$, and let $c$ and $c'$ be bases with $m$ elements of a module $N$.

1. The matrix $P=[\mathrm{id}_M]_{b'}^b$, whose columns are the coordinates of the elements of $b'$ with respect to $b$, is invertible,
   with the inverse $[\mathrm{id}_M]_b^{b'}$. For $x\in M$ we have $[x]_b=P[x]_{b'}$.
1. If $f\colon M\to N$ is linear and $Q=[\mathrm{id}_N]_{c'}^c$, then $[f]_{b'}^{c'}=Q^{-1}[f]_b^cP$. In particular
   $[f]_{b'}^{b'}=P^{-1}[f]_b^bP$ for an endomorphism $f$ of $M$.
1. If $P\in M_n(R)$ is invertible, then the elements $b'_j=\sum_{i=1}^np_{ij}b_i$ form a basis $b'$ of $M$ with
   $P=[\mathrm{id}_M]_{b'}^b$.
:::

:::{prf:proof}
(1) and (2) follow from {prf:ref}`thm-matrices-and-linear-maps`, applied to $\mathrm{id}_M=\mathrm{id}_M\circ\mathrm{id}_M$, to
$x=\mathrm{id}_M(x)$, and to $f=\mathrm{id}_N\circ f\circ\mathrm{id}_M$.

(3) The endomorphism $g$ of $M$ with $[g]_b^b=P$ takes $b_j$ to $b'_j$. By {prf:ref}`thm-matrices-and-linear-maps`(4) it is bijective,
so $b'$ is a basis.
:::

Matrices $A,A'\in M_{m,n}(R)$ are called *equivalent* if $A'=QAP$ with invertible matrices $Q$ and $P$, and matrices $A,A'\in M_n(R)$
are *similar* if $A'=P^{-1}AP$ with an invertible matrix $P$. So two matrices are equivalent if and only if they are matrices of the
same linear map with respect to different bases, and similar if and only if they are matrices of the same endomorphism.

:::{prf:proposition} Matrix of the transpose
:label: prop-matrix-of-the-transpose

Let $M$ and $N$ be modules with the finite bases $b$ and $c$, and let $b^*$ and $c^*$ be the dual bases of $M^*$ and $N^*$. For every
linear map $f\colon M\to N$ the matrix of $f^*\colon N^*\to M^*$ is

$$
[f^*]_{c^*}^{b^*}=\bigl([f]_b^c\bigr)^{\mathsf T}.
$$
:::

:::{prf:proof}
Let $[f]_b^c=(a_{ij})$. By {prf:ref}`prop-dual-basis`(3) the coefficient of $b_j^*$ in $f^*(c_i^*)$ is
$f^*(c_i^*)(b_j)=c_i^*(f(b_j))=a_{ij}$. So $a_{ij}$ is the entry of $[f^*]_{c^*}^{b^*}$ in the $j$-th row and the $i$-th column.
:::

(sec-rank-of-matrices)=
## The rank

:::{prf:definition} Rank
:label: def-rank-of-a-matrix

Let $A\in M_{m,n}(K)$. The *rank* of $A$, written $\operatorname{rank}A$, is the dimension of the subspace of $K^m$ that is spanned
by the columns of $A$, the *column space* of $A$. The *row space* of $A$ is the subspace of the space of all rows with $n$
entries that is spanned by the rows of $A$. The *rank* of a linear map $f$ between vector spaces is the dimension of its image.
:::

The column space of $A$ is the image of the map $x\mapsto Ax$. More generally, let $f\colon V\to W$ be a linear map with the matrix $A$
with respect to the bases $b$ of $V$ and $c$ of $W$. The map $y\mapsto[y]_c$ takes the image of $f$ to the column space of $A$ by
{prf:ref}`thm-matrices-and-linear-maps`(2), so $\operatorname{rank}f=\operatorname{rank}A$. The equation $Ax=0$ has a space of
solutions of dimension $n-\operatorname{rank}A$ by the rank–nullity theorem ({prf:ref}`thm-rank-nullity`).

:::{prf:theorem} Row rank and column rank
:label: thm-row-rank-column-rank

For every matrix $A\in M_{m,n}(K)$ we have $\operatorname{rank}A^{\mathsf T}=\operatorname{rank}A$. So the row space and the column space
of $A$ have the same dimension.
:::

:::{prf:proof}
Let $f\colon K^n\to K^m$ be the linear map $x\mapsto Ax$. By {prf:ref}`prop-matrix-of-the-transpose` the matrix of $f^*$ with
respect to the dual bases of the standard bases is $A^{\mathsf T}$. So
$\operatorname{rank}A^{\mathsf T}=\operatorname{rank}f^*=\operatorname{rank}f=\operatorname{rank}A$ by
{prf:ref}`thm-kernel-image-transpose`(3). Transposition identifies the row space of $A$ with the column space of $A^{\mathsf T}$.
:::

:::{prf:proposition} Estimates for the rank
:label: prop-rank-inequalities

Let $A\in M_{m,n}(K)$.

1. We have $\operatorname{rank}A\leq\min(m,n)$, and the rank of a matrix that arises from $A$ by deleting rows and columns is at most
   $\operatorname{rank}A$.
1. If $B\in M_{n,p}(K)$, then $\operatorname{rank}(AB)\leq\min(\operatorname{rank}A,\operatorname{rank}B)$.
1. If $Q\in M_m(K)$ and $P\in M_n(K)$ are invertible, then $\operatorname{rank}(QAP)=\operatorname{rank}A$.
1. If $B\in M_{m,n}(K)$, then $\operatorname{rank}(A+B)\leq\operatorname{rank}A+\operatorname{rank}B$.
:::

:::{prf:proof}
(2) Every column of $AB$ is of the form $Ax$, so it is in the column space of $A$, and $\operatorname{rank}(AB)\leq\operatorname{rank}A$.
This and {prf:ref}`thm-row-rank-column-rank` give
$\operatorname{rank}(AB)=\operatorname{rank}(B^{\mathsf T}A^{\mathsf T})\leq\operatorname{rank}B^{\mathsf T}=\operatorname{rank}B$.

(1) The column space is a subspace of $K^m$ that is spanned by $n$ elements. If columns are deleted, the column space becomes smaller or
stays the same. By {prf:ref}`thm-row-rank-column-rank` the same argument applies to rows.

(3) By (2) $\operatorname{rank}(QAP)\leq\operatorname{rank}A$. In the same way $\operatorname{rank}A\leq\operatorname{rank}(QAP)$, because
$A=Q^{-1}(QAP)P^{-1}$.

(4) The column space of $A+B$ is contained in the sum of the column spaces of $A$ and of $B$, and the dimension of a sum of two subspaces
is at most the sum of the dimensions by {prf:ref}`cor-dimension-formulas`.
:::

:::{prf:theorem} Sylvester's rank inequality
:label: thm-sylvester-rank-inequality

For $A\in M_{m,n}(K)$ and $B\in M_{n,p}(K)$ we have

$$
\operatorname{rank}A+\operatorname{rank}B\leq\operatorname{rank}(AB)+n.
$$

In particular $\operatorname{rank}A+\operatorname{rank}B\leq n$ if $AB=0$.
:::

:::{prf:proof}
Let $U\subseteq K^n$ be the column space of $B$. The linear map $U\to K^m$, $x\mapsto Ax$, has the column space of $AB$ as its image, and
its kernel is contained in the kernel of $x\mapsto Ax$ on $K^n$, which has the dimension $n-\operatorname{rank}A$. So
$\operatorname{rank}B=\dim U\leq\operatorname{rank}(AB)+n-\operatorname{rank}A$ by {prf:ref}`thm-rank-nullity`.
:::

The two bounds for the rank of a product are attained. If $A$ and $B$ are diagonal matrices in $M_n(K)$ with $r$ and $s$ entries $1$ on
the diagonal and all other entries $0$, then the rank of $AB$ is the number of the common places of these entries, which can be any number
from $\max(0,r+s-n)$ to $\min(r,s)$.

:::{prf:theorem} Normal form for the equivalence of matrices
:label: thm-rank-normal-form

Let $A\in M_{m,n}(K)$ have the rank $r$. There are invertible matrices $Q\in M_m(K)$ and $P\in M_n(K)$ such that

$$
QAP=\begin{pmatrix}1_r&0\\0&0\end{pmatrix}.
$$

So two matrices in $M_{m,n}(K)$ are equivalent if and only if they have the same rank.
:::

:::{prf:proof}
Let $f\colon K^n\to K^m$ be the map $x\mapsto Ax$. By {prf:ref}`thm-rank-nullity` its kernel has the dimension $n-r$. Let
$v_1,\dots,v_n$ be a basis of $K^n$ whose last $n-r$ elements form a basis of the kernel. Then $f(v_1),\dots,f(v_r)$ span the image of
$f$, which has the dimension $r$, so they are linearly independent. Extend them to a basis $w_1,\dots,w_m$ of $K^m$ with $w_i=f(v_i)$ for
$i\leq r$. The matrix of $f$ with respect to these two bases is the one in the theorem, and by {prf:ref}`prop-change-of-basis`(2)
it has the form $QAP$. If two matrices have the same rank, they are equivalent to the same matrix, and hence to each other. The converse
is {prf:ref}`prop-rank-inequalities`(3).
:::

:::{prf:proposition} Injective and surjective matrices
:label: prop-rank-and-surjectivity

Let $A\in M_{m,n}(K)$.

1. The following are equivalent: $\operatorname{rank}A=n$; the columns of $A$ are linearly independent; the map $K^n\to K^m$,
   $x\mapsto Ax$, is injective; there is $B\in M_{n,m}(K)$ with $BA=1_n$.
1. The following are equivalent: $\operatorname{rank}A=m$; the rows of $A$ are linearly independent; the map $K^n\to K^m$,
   $x\mapsto Ax$, is surjective; there is $B\in M_{n,m}(K)$ with $AB=1_m$.
1. If $A$ has a left inverse $B$ and a right inverse $C$, that is, $BA=1_n$ and $AC=1_m$, then $m=n$ and $B=C=A^{-1}$. A matrix
   $A\in M_n(K)$ is invertible if and only if $\operatorname{rank}A=n$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-dimension-of-subspaces` the $n$ columns span a space of dimension $n$ if and only if they are linearly
independent. This says that $x_1a_1+\dots+x_na_n=0$, with the columns $a_1,\dots,a_n$, holds only for $x=0$, that is, that the map is
injective. If it is injective, it has a left inverse that is a linear map by {prf:ref}`cor-linear-complements`(2), and the matrix $B$
of the left inverse has the property $BA=1_n$ by {prf:ref}`thm-matrices-and-linear-maps`. If $BA=1_n$ and $Ax=0$, then $x=BAx=0$.

(2) The map is surjective if and only if the column space is $K^m$, that is, $\operatorname{rank}A=m$. By
{prf:ref}`thm-row-rank-column-rank` and (1) for $A^{\mathsf T}$ this is equivalent to the linear independence of the rows and to the
existence of $B'$ with $B'A^{\mathsf T}=1_m$, that is, $AB=1_m$ for $B=B'^{\mathsf T}$.

(3) By (1) and (2) $n=\operatorname{rank}A=m$, and $B=B(AC)=(BA)C=C$. The last statement follows from this and from (1) and (2).
:::

For square matrices, {prf:ref}`cor-invertible-matrices` contains further criteria, with the determinant, and it holds over
commutative rings.

:::{prf:proposition} Rank and subdeterminants
:label: prop-rank-and-minors

The rank of $A\in M_{m,n}(K)$ is the largest integer $r\geq0$ for which there are $r$ rows and $r$ columns of $A$ such that the
$r\times r$ matrix of the entries in these rows and columns has a determinant that is not $0$. Here the determinant of the matrix with no
rows and no columns is $1$.
:::

:::{prf:proof}
Let $r=\operatorname{rank}A$. By {prf:ref}`thm-row-rank-column-rank` $A$ has $r$ linearly independent rows. They form a matrix $A_1$ of
rank $r$, which has $r$ linearly independent columns. These columns form a matrix in $M_r(K)$ of rank $r$. It is invertible by
{prf:ref}`prop-rank-and-surjectivity`(3), so its determinant is not $0$ by {prf:ref}`cor-invertible-matrices`. Conversely, if
$s$ rows and $s$ columns of $A$ give a matrix whose determinant is not $0$, then this matrix has the rank $s$ for the same reasons, and
$s\leq\operatorname{rank}A$ by {prf:ref}`prop-rank-inequalities`(1).
:::

:::{prf:proposition} Rank of $A^{\mathsf T}A$
:label: prop-rank-of-gram-matrices

1. If $A\in M_{m,n}(\mathbb{R})$, then the matrices $A^{\mathsf T}A$ and $A$ have the same kernel, and
   $\operatorname{rank}(A^{\mathsf T}A)=\operatorname{rank}(AA^{\mathsf T})=\operatorname{rank}A$.
1. If $A\in M_{m,n}(\mathbb{C})$ and $A^*$ is the conjugate transpose of $A$, then $A^*A$ and $A$ have the same kernel, and
   $\operatorname{rank}(A^*A)=\operatorname{rank}(AA^*)=\operatorname{rank}A^*=\operatorname{rank}A$.
:::

:::{prf:proof}
(2) If $A^*Ax=0$, then $0=x^*A^*Ax=(Ax)^*(Ax)=\sum_i|y_i|^2$ for $y=Ax$, so $Ax=0$. So the kernels are equal, and the ranks are equal by
{prf:ref}`thm-rank-nullity`. Complex conjugation of the coordinates is a bijection of $\mathbb{C}^n$ that takes linearly independent
sets to linearly independent sets, so $\operatorname{rank}A^*=\operatorname{rank}A^{\mathsf T}=\operatorname{rank}A$ by
{prf:ref}`thm-row-rank-column-rank`. The rank of $AA^*$ is the rank of $A^*$ by the first statement for the matrix $A^*$.

(1) This is proved in the same way with $x^{\mathsf T}A^{\mathsf T}Ax=\sum_iy_i^2$ for $y=Ax$.
:::

Over other fields this can fail. The matrix $A\in M_{2,1}(\mathbb{C})$ with the entries $1$ and $i$ has rank $1$, but $A^{\mathsf T}A=0$.

% history

In a paper of 1879 Frobenius called $m$ the rank of a determinant if all its subdeterminants of degree $m+1$ are zero but not all those of
degree $m$ are (p. 1 of {cite}`Frobenius1879`). By {prf:ref}`prop-rank-and-minors` this is the rank of the matrix. Knapp obtains the
equality of the row rank and the column rank from the reduction of a matrix to its row-echelon form ([](#sec-gaussian-elimination))
(Corollary 2.10 of {cite}`Knapp2016a`). Axler gives a proof with a factorisation of the matrix, and a second one with dual spaces
(Results 3.57 and 3.133 of {cite}`Axler2024`); this page follows the second one. Artin derives the equality from the theory of pairings, and
deduces the theorems on the solutions of systems of linear equations from it (Chapter I, Section 5 of {cite}`Artin1957`).

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`. The matrix of a linear map is in
`Matrix/ToLin.lean`, the change of bases in `Matrix/Basis.lean`, and the matrix of the transpose in
`Matrix/Dual.lean` (all three by Johannes Hölzl, Patrick Massot, Casper Putz, and Anne Baanen); the rank is in
`Matrix/Rank.lean` (by Johan Commelin and Eric Wieser). Mathlib indexes the rows and columns by arbitrary finite sets and
defines the rank of a matrix over any semiring, as the rank of the module spanned by the columns. Sylvester's inequality is proved there
over integral domains, and the normal form for square matrices.
