(sec-finite-dimensional-inner-product-spaces)=
# Finite-dimensional inner product spaces

A finite-dimensional inner product space is a real or complex vector space of finite dimension
with an inner product. An orthonormal basis identifies it with the space of columns of
scalars, its linear maps with matrices, and its isometries with unitary matrices, which are
called orthogonal when the scalars are real.

For instance, the rotation of the Euclidean plane $\mathbb{R}^2$ by the angle $t$ has in the
standard basis the matrix

$$
\begin{pmatrix}\cos t&-\sin t\\ \sin t&\cos t\end{pmatrix},
$$

which is orthogonal: its columns are the images of the two standard vectors, and they form an
orthonormal basis of $\mathbb{R}^2$.

This page contains the following. An orthonormal family is an orthonormal basis as soon as
it has as many members as the dimension, and every orthonormal family is part of an orthonormal
basis ({prf:ref}`prop-finite-orthonormal-bases`). The coordinates in an orthonormal basis
give the inner product and the norm, and orthonormal bases correspond to the isometric
isomorphisms onto $\mathbb{F}^n$ ({prf:ref}`prop-orthonormal-coordinates`); examples are
the standard basis and the basis $1,i$ of $\mathbb{C}$ over $\mathbb{R}$
({prf:ref}`ex-finite-orthonormal-bases`). An orthonormal basis of a subspace computes the
orthogonal projection onto it ({prf:ref}`prop-projection-orthonormal-basis`), and
orthonormal bases of orthogonal subspaces fit together
({prf:ref}`prop-orthonormal-basis-direct-sum`). Unitary and orthogonal matrices
({prf:ref}`def-unitary-matrix`) are the matrices whose columns, or rows, form an
orthonormal basis ({prf:ref}`prop-rows-columns-inner-products`), the matrices of the
changes of orthonormal bases ({prf:ref}`prop-orthonormal-change-of-basis`), and the
matrices of the isometric isomorphisms ({prf:ref}`prop-matrices-of-isometries`); their
determinants have absolute value $1$. The page ends with the matrix of a rank-one operator
({prf:ref}`prop-rank-one-matrix`) and with the extension of an isometry from a subspace to
the whole space ({prf:ref}`prop-extension-of-isometries`).

The conventions of the area hold ([](#sec-about-functional-analysis)): $\mathbb{F}$ is
$\mathbb{R}$ or $\mathbb{C}$, and inner products are linear in the first variable
({prf:ref}`def-hilbert-space`). The elements of $\mathbb{F}^n$ are regarded as columns,
with the inner product $\langle x,y\rangle=\sum_{k=1}^nx_k\overline{y_k}$ of
{prf:ref}`def-hilbert-sum`. Orthonormal bases of a finite-dimensional space are written as
finite sequences $e_1,\dots,e_n$, so their order matters when they are used as coordinates.

:::{prf:proposition} Orthonormal bases in finite dimension
:label: prop-finite-orthonormal-bases

Let $E$ be an inner product space of finite dimension $n$ over $\mathbb{F}$.

1. $E$ is a Hilbert space and has an orthonormal basis. Every orthonormal basis of $E$ is a
   basis of the vector space $E$, so it has $n$ members.
1. For an orthonormal family $e_1,\dots,e_m$ in $E$, the following are equivalent: it is an
   orthonormal basis of $E$; it spans the vector space $E$; the only vector orthogonal to
   $e_1,\dots,e_m$ is $0$; $m=n$.
1. Every orthonormal family $e_1,\dots,e_m$ in $E$ can be extended to an orthonormal basis
   $e_1,\dots,e_n$ of $E$.
:::

:::{prf:proof}
(1) The first statement is {prf:ref}`thm-orthonormal-basis-existence`(3). An orthonormal basis
is linearly independent ({prf:ref}`prop-orthogonality`(3)), so it is finite, and its
linear span is closed ({prf:ref}`thm-finite-dimensional-norms`) and dense in $E$; hence it
spans $E$ and is a basis of the vector space $E$.

(2) If the family is an orthonormal basis, it spans $E$ by (1); if it spans $E$, it is an
orthonormal basis by definition ({prf:ref}`def-orthonormal-basis`). It is an orthonormal
basis if and only if no vector but $0$ is orthogonal to all its members
({prf:ref}`thm-orthonormal-basis-characterisation`). Finally, the family is linearly
independent, so it spans $E$ if and only if $m=n$.

(3) The set $\{e_1,\dots,e_m\}$ is contained in an orthonormal basis of $E$
({prf:ref}`thm-orthonormal-basis-existence`(2)), which has $n$ members by (1).
:::

:::{prf:proposition} Coordinates in an orthonormal basis
:label: prop-orthonormal-coordinates

Let $E$ be an inner product space of finite dimension $n$ over $\mathbb{F}$, and let
$\varepsilon_1,\dots,\varepsilon_n$ be the standard basis of $\mathbb{F}^n$.

1. If $e_1,\dots,e_n$ is an orthonormal basis of $E$, then for all $x,y\in E$
   $$
   x=\sum_{i=1}^n\langle x,e_i\rangle e_i,\qquad
   \langle x,y\rangle=\sum_{i=1}^n\langle x,e_i\rangle\langle e_i,y\rangle,\qquad
   \|x\|^2=\sum_{i=1}^n|\langle x,e_i\rangle|^2.
   $$
1. If $e_1,\dots,e_n$ is an orthonormal basis of $E$, the *coordinate map*
   $U\colon E\to\mathbb{F}^n$, $Ux=(\langle x,e_1\rangle,\dots,\langle x,e_n\rangle)$, is an
   isometric isomorphism that preserves inner products, $Ue_i=\varepsilon_i$ for every $i$, and
   $U^{-1}a=\sum_{i=1}^na_ie_i$ for $a\in\mathbb{F}^n$. Conversely, if $U\colon E\to\mathbb{F}^n$
   is an isometric isomorphism, then
   $U^{-1}\varepsilon_1,\dots,U^{-1}\varepsilon_n$ is an orthonormal basis of $E$, and $U$ is its
   coordinate map. So the orthonormal bases of $E$ correspond bijectively to the isometric
   isomorphisms of $E$ onto $\mathbb{F}^n$.
1. If $e_1,\dots,e_n$ is an orthonormal basis of $E$ and $n\geq1$, then
   $$
   \max_i|\langle x,e_i\rangle|\leq\|x\|\leq\sqrt n\,\max_i|\langle x,e_i\rangle|
   \quad\text{for every }x\in E.
   $$
1. Let $F$ be an inner product space. If $e_1,\dots,e_n$ is an orthonormal basis of $E$ and
   $V\colon E\to F$ is an isometric isomorphism, then $Ve_1,\dots,Ve_n$ is an orthonormal basis of
   $F$. Conversely, if $e_1,\dots,e_n$ and $f_1,\dots,f_n$ are orthonormal bases of $E$ and $F$,
   the linear map $V\colon E\to F$ with $Ve_i=f_i$ for every $i$ is an isometric isomorphism.
:::

:::{prf:proof}
(1) and the first statement of (2) are the case of a finite index set in
{prf:ref}`thm-orthonormal-basis-characterisation`, since
$\overline{\langle y,e_i\rangle}=\langle e_i,y\rangle$; and $U(\sum_ia_ie_i)=a$.

(4) Let $V$ be an isometric isomorphism. It preserves inner products
({prf:ref}`prop-polarization`(3)), so $Ve_1,\dots,Ve_n$ is an orthonormal family; it spans
$F$, so it is an orthonormal basis ({prf:ref}`prop-finite-orthonormal-bases`(2)).
Conversely, let $Ve_i=f_i$ for every $i$. Then $V$ is the composition of the coordinate map of
$e_1,\dots,e_n$ and of the inverse of that of $f_1,\dots,f_n$, which are isometric
isomorphisms by (2).

(2) For the converse, let $U$ be an isometric isomorphism of $E$ onto $\mathbb{F}^n$. By (4),
applied to $U^{-1}$, the vectors $e_i=U^{-1}\varepsilon_i$ form an orthonormal basis of $E$, and
$\langle x,e_i\rangle=\langle Ux,\varepsilon_i\rangle$ is the $i$th coordinate of $Ux$. The two
constructions are inverse to each other.

(3) By (1), $|\langle x,e_j\rangle|^2\leq\sum_i|\langle x,e_i\rangle|^2=\|x\|^2
\leq n\max_i|\langle x,e_i\rangle|^2$ for every $j$.
:::

:::{prf:example} Standard bases, dimension one, and the complex plane
:label: ex-finite-orthonormal-bases

1. The standard basis $\varepsilon_1,\dots,\varepsilon_n$ of $\mathbb{F}^n$, where
   $\varepsilon_i$ has the coordinate $1$ at $i$ and $0$ elsewhere, is an orthonormal basis, and
   $\langle x,\varepsilon_i\rangle=x_i$. Here $\|x\|=(\sum_i|x_i|^2)^{1/2}$, the distance of $x$
   and $y$ is $(\sum_i|x_i-y_i|^2)^{1/2}$, and $\mathbb{F}^n$ has dimension $n$.
1. Let $E$ have dimension $1$ and let $v\in E$ with $\|v\|=1$. The orthonormal bases of $E$
   are the vectors $cv$ with $c\in\mathbb{F}$ and $|c|=1$; for $\mathbb{F}=\mathbb{R}$ they are
   $v$ and $-v$. In particular the orthonormal bases of $\mathbb{R}$ are $1$ and $-1$.
1. $\mathbb{C}$ is a real inner product space of dimension $2$ with
   $\langle z,w\rangle=\operatorname{Re}(z\overline w)$, whose norm is the absolute value, and
   $1,i$ is an orthonormal basis of it. If $v_1,v_2$ is an orthonormal basis of a real inner
   product space $E$, then $z\mapsto(\operatorname{Re}z)v_1+(\operatorname{Im}z)v_2$ is an
   isometric isomorphism of $\mathbb{C}$ onto $E$.
:::

:::{prf:proof}
(1) By definition of the inner product, $\langle x,\varepsilon_i\rangle=x_i$, so
$\langle\varepsilon_j,\varepsilon_i\rangle$ is $1$ for $i=j$ and $0$ otherwise, and the
$\varepsilon_i$ span $\mathbb{F}^n$. (2) A family of one vector is orthonormal if and only if the
vector has norm $1$, it is then an orthonormal basis
({prf:ref}`prop-finite-orthonormal-bases`(2)), and the vectors of $E$ are the multiples of
$v$. (3) $\operatorname{Re}(z\overline w)=\operatorname{Re}z\operatorname{Re}w
+\operatorname{Im}z\operatorname{Im}w$, so $z\mapsto(\operatorname{Re}z,\operatorname{Im}z)$ is
an isometric isomorphism of $\mathbb{C}$ onto $\mathbb{R}^2$, and it takes $1$ and $i$ to the
standard basis. The last statement is {prf:ref}`prop-orthonormal-coordinates`(4).
:::

:::{prf:proposition} Projections in an orthonormal basis
:label: prop-projection-orthonormal-basis

Let $V$ be an inner product space over $\mathbb{F}$ and $M$ a finite-dimensional subspace of $V$
with an orthonormal basis $e_1,\dots,e_m$.

1. $M$ admits an orthogonal projection $P_M$, and for every $x\in V$
   $$
   P_Mx=\sum_{i=1}^m\langle x,e_i\rangle e_i,\qquad
   \|x-P_Mx\|^2=\|x\|^2-\sum_{i=1}^m|\langle x,e_i\rangle|^2.
   $$
1. If $V=H$ is a Hilbert space, then $P_M=\sum_{i=1}^m\theta_{e_i,e_i}$, where
   $\theta_{e_i,e_i}x=\langle x,e_i\rangle e_i$ ({prf:ref}`def-rank-one-operator`).
1. If $e_1,\dots,e_n$ is an orthonormal basis of a finite-dimensional inner product space $E$,
   then $\sum_{i=1}^n\theta_{e_i,e_i}=I$.
:::

:::{prf:proof}
(1) Let $x\in V$ and $y=\sum_i\langle x,e_i\rangle e_i\in M$. Then
$\langle x-y,e_j\rangle=\langle x,e_j\rangle-\langle x,e_j\rangle=0$ for every $j$, so $x-y$ is
orthogonal to the span $M$ of the $e_j$. Hence $x=y+(x-y)$ with $y\in M$ and $x-y\in M^\perp$,
which means that $M$ admits an orthogonal projection and that $P_Mx=y$
({prf:ref}`def-orthogonal-projection`). By
{prf:ref}`prop-orthogonal-projection`(1), $\|x-y\|^2=\|x\|^2-\|y\|^2$, and
$\|y\|^2=\sum_i|\langle x,e_i\rangle|^2$ by {prf:ref}`prop-orthonormal-coordinates`(1).
(2) is the formula of (1), and (3) is (2) for $M=E$.
:::

:::{prf:proposition} Orthonormal bases of orthogonal sums
:label: prop-orthonormal-basis-direct-sum

1. Let $E_1,\dots,E_k$ be finite-dimensional inner product spaces over $\mathbb{F}$, and let
   $(e^j_i)_{1\leq i\leq n_j}$ be an orthonormal basis of $E_j$ for each $j$. The elements of the
   Hilbert sum $E_1\oplus\cdots\oplus E_k$ whose $j$th coordinate is $e^j_i$ and whose other
   coordinates are $0$, for $1\leq j\leq k$ and $1\leq i\leq n_j$, form an orthonormal basis of it.
1. Let $M_1,\dots,M_k$ be pairwise orthogonal subspaces of a finite-dimensional inner product
   space $E$ with $M_1+\cdots+M_k=E$. Then $(x_1,\dots,x_k)\mapsto x_1+\cdots+x_k$ is an
   isometric isomorphism of the Hilbert sum $M_1\oplus\cdots\oplus M_k$ onto $E$, and orthonormal
   bases of $M_1,\dots,M_k$, taken together, form an orthonormal basis of $E$. So $E$ has an
   orthonormal basis each of whose members lies in one of the $M_j$.
1. For a subspace $M$ of a finite-dimensional inner product space $E$, orthonormal bases of
   $M$ and of $M^\perp$ together form an orthonormal basis of $E$, and
   $\dim M+\dim M^\perp=\dim E$.
:::

:::{prf:proof}
(1) Write $u^j_i$ for the element with $j$th coordinate $e^j_i$ and other coordinates $0$. Its
inner product with $u^l_h$ is $\langle e^j_i,e^j_h\rangle$ if $j=l$ and $0$ otherwise
({prf:ref}`prop-hilbert-sum`(1)), so the $u^j_i$ form an orthonormal family; they span the
sum, so they form an orthonormal basis ({prf:ref}`prop-finite-orthonormal-bases`(2)).

(2) The subspaces $M_j$ are closed ({prf:ref}`thm-finite-dimensional-norms`) and span $E$, so
the map is an isometric isomorphism by {prf:ref}`prop-orthogonal-family`(3). It takes the
orthonormal basis of (1) to the given bases taken together, which therefore form an orthonormal
basis of $E$ ({prf:ref}`prop-orthonormal-coordinates`(4)). Each $M_j$ has an orthonormal
basis ({prf:ref}`prop-finite-orthonormal-bases`(1)), which gives the last statement.

(3) $E=M+M^\perp$ ({prf:ref}`prop-orthogonal-complement`(1)), so (2) applies to $M$ and
$M^\perp$, and one counts the members of the bases.
:::

:::{prf:definition} Unitary and orthogonal matrices
:label: def-unitary-matrix

Let $A=(a_{ij})$ be a matrix with entries in $\mathbb{F}$, with $m$ rows and $n$ columns. Its
*conjugate transpose* is the matrix $A^*$ with $n$ rows and $m$ columns whose entry at
$(i,j)$ is $\overline{a_{ji}}$; for $\mathbb{F}=\mathbb{R}$ it is the transpose of $A$. For
matrices $A$ and $B$ whose product is defined, $(AB)^*=B^*A^*$. A square matrix $U$ with entries
in $\mathbb{F}$ is *unitary* if $U^*U=I$; since a left inverse of a square matrix is its
inverse, this is equivalent to $UU^*=I$ and to $U$ being invertible with $U^{-1}=U^*$. A unitary
matrix with real entries is called *orthogonal*: it is a real square matrix whose transpose
is its inverse. The unitary matrices with $n$ rows form a group under multiplication, and so do
the orthogonal ones.
:::

:::{prf:proposition} Rows, columns, and inner products
:label: prop-rows-columns-inner-products

Let $A$ and $B$ be matrices with entries in $\mathbb{F}$.

1. If $A$ and $B$ have the same number of rows, the entry of $A^*B$ at $(i,j)$ is
   $\langle b,a\rangle$, where $b$ is the $j$th column of $B$ and $a$ is the $i$th column of $A$.
   If $A$ and $B$ have the same number of columns, the entry of $AB^*$ at $(i,j)$ is
   $\langle a,b\rangle$, where $a$ is the $i$th row of $A$ and $b$ is the $j$th row of $B$.
1. $A^*A=I$ if and only if the columns of $A$ form an orthonormal family, and $AA^*=I$ if and
   only if the rows of $A$ do.
1. A square matrix with $n$ rows is unitary if and only if its columns form an orthonormal
   basis of $\mathbb{F}^n$, and if and only if its rows do.
:::

:::{prf:proof}
(1) The entry of $A^*B$ at $(i,j)$ is $\sum_k\overline{a_{ki}}\,b_{kj}$, and that of $AB^*$ is
$\sum_ka_{ik}\overline{b_{jk}}$. (2) is (1) for $B=A$. (3) By (2) and
{prf:ref}`def-unitary-matrix`, the matrix is unitary if and only if its $n$ columns are
orthonormal, and if and only if its $n$ rows are; $n$ orthonormal vectors of $\mathbb{F}^n$ form an
orthonormal basis ({prf:ref}`prop-finite-orthonormal-bases`(2)).
:::

:::{prf:proposition} Change of orthonormal basis
:label: prop-orthonormal-change-of-basis

Let $e_1,\dots,e_n$ be an orthonormal basis of an inner product space $E$ of dimension $n$ over
$\mathbb{F}$, let $f_1,\dots,f_n\in E$, and let $U$ be the matrix with the entries
$u_{ij}=\langle f_j,e_i\rangle$, so that $f_j=\sum_{i=1}^nu_{ij}e_i$ for every $j$.

1. $f_1,\dots,f_n$ is an orthonormal basis of $E$ if and only if $U$ is unitary. Then
   $e_j=\sum_{i=1}^n\overline{u_{ji}}f_i$ for every $j$.
1. If $U$ is unitary, $T\colon E\to E$ is a linear map, and $A$ is the matrix with the entries
   $\langle Te_j,e_i\rangle$, then the matrix with the entries $\langle Tf_j,f_i\rangle$ is
   $U^*AU$.
1. If $U$ is unitary, then $|\det U|=1$; for $\mathbb{F}=\mathbb{R}$, $\det U$ is $1$ or $-1$.
:::

:::{prf:proof}
(1) The $j$th column of $U$ is the image of $f_j$ under the coordinate map of $e_1,\dots,e_n$,
which preserves inner products ({prf:ref}`prop-orthonormal-coordinates`(2)). So
$f_1,\dots,f_n$ is an orthonormal family if and only if the columns of $U$ are, that is, if and
only if $U$ is unitary ({prf:ref}`prop-rows-columns-inner-products`(2)); and $n$
orthonormal vectors form an orthonormal basis
({prf:ref}`prop-finite-orthonormal-bases`(2)). Then
$e_j=\sum_i\langle e_j,f_i\rangle f_i=\sum_i\overline{u_{ji}}f_i$. (2) By
{prf:ref}`prop-orthonormal-coordinates`(1),
$\langle Tf_j,f_i\rangle=\sum_{k,l}u_{lj}\langle Te_l,e_k\rangle\langle e_k,f_i\rangle
=\sum_{k,l}\overline{u_{ki}}\langle Te_l,e_k\rangle u_{lj}$, the entry of $U^*AU$ at $(i,j)$.
(3) The determinant of $U^*$ is $\overline{\det U}$, so
$|\det U|^2=\det(U^*)\det U=\det(U^*U)=1$.
:::

:::{prf:proposition} Matrices of isometries
:label: prop-matrices-of-isometries

Let $E$ and $F$ be finite-dimensional inner product spaces over $\mathbb{F}$ with orthonormal
bases $e_1,\dots,e_n$ and $f_1,\dots,f_m$, let $T\colon E\to F$ be a linear map, and let $A$ be
its matrix, with $m$ rows, $n$ columns, and the entries $a_{ij}=\langle Te_j,f_i\rangle$.

1. The following are equivalent: $T$ is an isometry; $\langle Tx,Ty\rangle=\langle x,y\rangle$
   for all $x,y\in E$; $Te_1,\dots,Te_n$ is an orthonormal family; $A^*A=I$.
1. $T$ is an isometric isomorphism if and only if $m=n$ and $A$ is unitary. If $\dim E=\dim F$,
   every linear isometry of $E$ into $F$ is an isometric isomorphism.
1. If $T\colon E\to E$ is a linear isometry, then $|\det T|=1$, and $\det T$ is $1$ or $-1$ if
   $\mathbb{F}=\mathbb{R}$.
:::

:::{prf:proof}
(1) The first two conditions are equivalent by {prf:ref}`prop-polarization`(3), and the
second implies the third. Let $Te_1,\dots,Te_n$ be an orthonormal family. Then for
$x=\sum_ix_ie_i$ one has $\|Tx\|^2=\|\sum_ix_iTe_i\|^2=\sum_i|x_i|^2=\|x\|^2$
({prf:ref}`prop-orthogonality`(3)), so $T$ is an isometry. The columns of $A$ are the images of $Te_1,\dots,Te_n$ under the
coordinate map of $f_1,\dots,f_m$ ({prf:ref}`prop-orthonormal-coordinates`(2)), so they are
orthonormal if and only if $Te_1,\dots,Te_n$ are, and the third condition is equivalent to the
fourth ({prf:ref}`prop-rows-columns-inner-products`(2)).

(2) An isometry is injective, so it is bijective if and only if $m=n$; both statements follow
from this and (1), because for $m=n$ the condition $A^*A=I$ means that $A$ is unitary.

(3) The determinant of $T$ is that of its matrix in the basis $e_1,\dots,e_n$, which is unitary
by (2), so {prf:ref}`prop-orthonormal-change-of-basis`(3) applies.
:::

:::{prf:proposition} Matrices of rank-one operators
:label: prop-rank-one-matrix

Let $E$ and $F$ be finite-dimensional inner product spaces over $\mathbb{F}$ with orthonormal
bases $e_1,\dots,e_n$ and $f_1,\dots,f_m$, and let $x\in F$ and $y\in E$. The entry at $(i,j)$ of
the matrix of the rank-one operator $\theta_{x,y}\colon E\to F$,
$\theta_{x,y}z=\langle z,y\rangle x$, in these bases is
$\langle\theta_{x,y}e_j,f_i\rangle=\langle x,f_i\rangle\overline{\langle y,e_j\rangle}$. So for
$E=\mathbb{F}^n$ and $F=\mathbb{F}^m$ with the standard bases, the matrix of $\theta_{x,y}$ is the
product $xy^*$ of the column $x$ and the row $y^*$.
:::

:::{prf:proof}
By definition $\langle\theta_{x,y}e_j,f_i\rangle=\langle e_j,y\rangle\langle x,f_i\rangle$, and
$\langle e_j,y\rangle=\overline{\langle y,e_j\rangle}$. For the standard bases this is
$x_i\overline{y_j}$, the entry of $xy^*$ at $(i,j)$.
:::

:::{prf:proposition} Extension of isometries
:label: prop-extension-of-isometries

Let $E$ be a finite-dimensional inner product space.

1. If $M$ is a subspace of $E$ and $V\colon M\to E$ is a linear isometry, there is an isometric
   isomorphism $W$ of $E$ onto itself with $Wx=Vx$ for every $x\in M$.
1. If $e_1,\dots,e_m$ and $f_1,\dots,f_m$ are orthonormal families in $E$, there is an
   isometric isomorphism $W$ of $E$ onto itself with $We_i=f_i$ for every $i$.
:::

:::{prf:proof}
(2) Extend the two families to orthonormal bases $e_1,\dots,e_n$ and $f_1,\dots,f_n$ of $E$
({prf:ref}`prop-finite-orthonormal-bases`(3)). The linear map $W$ with $We_i=f_i$ for
$i\leq n$ is an isometric isomorphism ({prf:ref}`prop-orthonormal-coordinates`(4)).
(1) Let $e_1,\dots,e_m$ be an orthonormal basis of $M$. Then $Ve_1,\dots,Ve_m$ is an orthonormal
family ({prf:ref}`prop-matrices-of-isometries`(1)), and the isometric isomorphism $W$ of
(2) for $f_i=Ve_i$ agrees with $V$ on $e_1,\dots,e_m$, hence on $M$.
:::

% history

The orthogonalisation process, by which every finite-dimensional inner product space is seen to
have an orthonormal basis, is in a paper of Schmidt of 1907 {cite:p}`Schmidt1907`, who regarded it as
essentially the same as a procedure published by Gram in 1883 {cite:p}`Gram1883`; a related algorithm
of Laplace is of 1820 {cite:p}`LeonBjorckGander2013`. The abstract definition of a Hilbert space is due
to von Neumann, in 1927, for separable infinite-dimensional spaces {cite:p}`vonNeumann1927Quantum`.
Löwig studied complete inner product spaces of arbitrary dimension in 1934 and classified them by
the cardinality of an orthonormal basis {cite:p}`Loewig1934`.

The text follows the book of Axler {cite:p}`Axler2015`, where an isometry is by definition a map of a
finite-dimensional inner product space into itself. Its characterisation of isometries
(7.42 of {cite}`Axler2015`) is {prf:ref}`prop-matrices-of-isometries` for $E=F$, and the
extension of an isometry from a subspace is a step in its proof of the polar decomposition
(proof of 7.45 of {cite}`Axler2015`). Orthogonal families of subspaces are treated, for Hilbert spaces of
any dimension, by Bourbaki (Chapter V, §2 of {cite}`Bourbaki1987TVS`).

% formalisation-note

Most of this page is formalised in Mathlib, in the files
`PiL2.lean` (by Joseph Myers, Sébastien Gouëzel, and Heather Macbeth),
`Orthonormal.lean` (by Zhouhang Zhou, Sébastien Gouëzel, and Frédéric Dupuis), and
`ProdL2.lean` (by Moritz Doll) of the folder `Mathlib/Analysis/InnerProductSpace`; the
unitary matrices are in `Mathlib/LinearAlgebra/UnitaryGroup.lean` (by Shing Tak Lam).
There $\mathbb{F}^n$ with its inner product is the type `EuclideanSpace`, and an orthonormal
basis of a space $E$, of type `OrthonormalBasis`, is by definition an isometric isomorphism of
$E$ onto such a space, so that the correspondence of
{prf:ref}`prop-orthonormal-coordinates`(2) is the definition. Bases are indexed by finite
types instead of initial segments of the integers. The inner product of Mathlib is conjugate
linear in the first variable, so that the inner product of $x$ and $y$ there is
$\langle y,x\rangle$ in the notation of this page. The distance of a vector from its
projection, matrices with orthonormal rows, and the matrices of isometries are linked to Tau
Ceti, to the files `TauCeti/Analysis/InnerProductSpace/Orthonormal/Family.lean`,
`TauCeti/Analysis/InnerProductSpace/LinearIsometry/Matrix.lean`, and
`TauCeti/Analysis/Matrix/EuclideanLin.lean`.
