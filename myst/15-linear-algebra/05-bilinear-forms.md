(sec-bilinear-forms)=
# Bilinear forms

A bilinear form on a vector space is a scalar-valued function of two vectors that is linear in each of them. With respect to a basis of a
finite-dimensional space it is given by a square matrix. The dot product $x_1y_1+x_2y_2$ on $\mathbb{R}^2$ is symmetric, and its matrix with
respect to the standard basis is the unit matrix; the determinant $x_1y_2-x_2y_1$ of two vectors is alternating, and its matrix has the rows
$(0,1)$ and $(-1,0)$.

This page contains bilinear forms and their matrices ({prf:ref}`def-bilinear-form` and {prf:ref}`prop-gram-matrix`); nondegenerate forms
({prf:ref}`def-nondegenerate-bilinear-form`), with criteria for nondegeneracy in finite dimension and the dual basis
({prf:ref}`thm-nondegenerate-bilinear-forms`); orthogonal complements ({prf:ref}`def-bilinear-orthogonal-complement` and
{prf:ref}`thm-bilinear-orthogonal-complement`); the existence of orthogonal bases for symmetric forms in characteristic different from $2$
({prf:ref}`thm-orthogonal-bases`); the classification of alternating forms ({prf:ref}`thm-alternating-bilinear-forms`); and examples
({prf:ref}`ex-bilinear-forms`).

**Conventions.** On this page $R$ is a commutative ring with unit element and $K$ is a field. Bases of modules, coordinates, and
matrices are as on the page [Determinants](#sec-determinants). The transpose of a matrix $A$ is $A^{\mathsf T}$, and an element of $R^n$ is
a column, so that $x^{\mathsf T}y=x_1y_1+\dots+x_ny_n$ for $x,y\in R^n$. The dual space of a vector space $V$ over $K$ is the space $V^*$ of
the linear maps $V\to K$. If $b_1,\dots,b_n$ is a basis of $V$, then the coordinate functions form a basis of $V^*$, so $\dim V^*=\dim V$ if
$V$ has finite dimension.

:::{prf:definition} Bilinear forms
:label: def-bilinear-form

Let $M$ be a module over $R$. A *bilinear form* on $M$ is a multilinear form $B\colon M\times M\to R$ in two variables: the maps
$x\mapsto B(x,y)$ and $y\mapsto B(x,y)$ are linear. It is

1. *symmetric* if $B(x,y)=B(y,x)$ for all $x,y\in M$;
1. *alternating* if $B(x,x)=0$ for all $x\in M$;
1. *skew-symmetric* if $B(x,y)=-B(y,x)$ for all $x,y\in M$.

If $b_1,\dots,b_n$ is a basis of $M$, then the matrix $G=(B(b_i,b_j))\in M_n(R)$ is the *matrix* of $B$, or its Gram matrix, with
respect to this basis.
:::

:::{prf:proposition} Matrices of bilinear forms
:label: prop-gram-matrix

Let $M$ be a module over $R$ with a basis $b_1,\dots,b_n$.

1. Let $x,y\in M$ have the coordinate columns $\xi,\eta\in R^n$. If $B$ is a bilinear form with the matrix $G$, then
   $B(x,y)=\xi^{\mathsf T}G\eta$. This gives a bijection between the bilinear forms on $M$ and the matrices in $M_n(R)$.
1. Let $c_1,\dots,c_m$ be another basis of $M$, and let $P$ be the matrix whose $j$-th column consists of the coordinates of $c_j$ with
   respect to $b_1,\dots,b_n$. Then the matrix of $B$ with respect to $c_1,\dots,c_m$ is $P^{\mathsf T}GP$.
1. The form $B$ is symmetric if and only if $G^{\mathsf T}=G$. It is skew-symmetric if and only if $G^{\mathsf T}=-G$, and alternating if
   and only if moreover all diagonal entries of $G$ are zero.
1. Every alternating form is skew-symmetric. If $2r=0$ implies $r=0$ for $r\in R$, then every skew-symmetric form is alternating.
:::

:::{prf:proof}
(1) If $x=\sum_i\xi_ib_i$ and $y=\sum_j\eta_jb_j$, then $B(x,y)=\sum_{i,j}\xi_i\eta_jB(b_i,b_j)=\xi^{\mathsf T}G\eta$. For every
$G\in M_n(R)$ this formula defines a bilinear form with the matrix $G$.

(2) If $x=\sum_j\xi'_jc_j$, then the coordinate column of $x$ with respect to $b_1,\dots,b_n$ is $P\xi'$. So
$B(x,y)=(P\xi')^{\mathsf T}G(P\eta')=\xi'^{\mathsf T}(P^{\mathsf T}GP)\eta'$, and the values at the $c_i$ and $c_j$ are the entries of
$P^{\mathsf T}GP$.

(4) If $B$ is alternating, then $0=B(x+y,x+y)=B(x,x)+B(x,y)+B(y,x)+B(y,y)=B(x,y)+B(y,x)$. If $B$ is skew-symmetric, then $2B(x,x)=0$.

(3) As $B(y,x)=\eta^{\mathsf T}G\xi=\xi^{\mathsf T}G^{\mathsf T}\eta$, the matrix of the form $(x,y)\mapsto B(y,x)$ is $G^{\mathsf T}$. This
gives the first two statements by (1). If $B$ is alternating, then $G^{\mathsf T}=-G$ by (4), and the entries $B(b_i,b_i)$ are $0$. If $G$
has these properties, then $B(x,x)=\sum_i\xi_i^2B(b_i,b_i)+\sum_{i<j}\xi_i\xi_j\bigl(B(b_i,b_j)+B(b_j,b_i)\bigr)=0$.
:::

:::{prf:definition} Nondegenerate bilinear forms
:label: def-nondegenerate-bilinear-form

A bilinear form $B$ on a vector space $V$ over $K$ is *nondegenerate* if for every $v\in V$ with $v\neq0$ there are $w,w'\in V$ with
$B(v,w)\neq0$ and $B(w',v)\neq0$. If $B$ is symmetric or alternating, then $B(w,v)=\pm B(v,w)$ for all $v,w\in V$, by
{prf:ref}`prop-alternating-maps`(2) in the second case. So
$$
\begin{aligned}
\operatorname{rad}B&=\{v\in V:B(v,w)=0\text{ for all }w\in V\}\\
&=\{v\in V:B(w,v)=0\text{ for all }w\in V\}
\end{aligned}
$$
is the *radical* of $B$, and $B$ is nondegenerate if and only if $\operatorname{rad}B=\{0\}$.
:::

:::{prf:theorem} Nondegenerate forms in finite dimension
:label: thm-nondegenerate-bilinear-forms

Let $B$ be a bilinear form on a finite-dimensional vector space $V$ over $K$, and let $G$ be its matrix with respect to a basis of $V$. The
following are equivalent:

1. $B$ is nondegenerate;
1. if $v\in V$ and $B(v,w)=0$ for all $w\in V$, then $v=0$;
1. if $v\in V$ and $B(w,v)=0$ for all $w\in V$, then $v=0$;
1. $\det G\neq0$;
1. the map $V\to V^*$ that sends $v$ to the linear map $w\mapsto B(v,w)$ is bijective.

In this case there is for every basis $b_1,\dots,b_n$ of $V$ exactly one family $c_1,\dots,c_n$ in $V$ with $B(c_i,b_i)=1$ and
$B(c_i,b_j)=0$ for $i\neq j$. It is a basis of $V$, the *dual basis* for $B$, and $\sum_iB(v,b_i)c_i=v$ for all $v\in V$.
:::

:::{prf:proof}
Let $\xi$ be the coordinate column of $v$. We have $B(v,w)=0$ for all $w$ if and only if $\xi^{\mathsf T}G=0$, that is,
$G^{\mathsf T}\xi=0$. By {prf:ref}`cor-invertible-matrices`(2) this has only the solution $\xi=0$ if and only if
$\det G^{\mathsf T}=\det G$ is not zero. So (2) and (4) are equivalent. In the same way (3) says that $G\xi=0$ implies $\xi=0$, and is
equivalent to (4). Hence (1), which is the conjunction of (2) and (3), is equivalent to each of them. The map in (5) is linear, and (2) says
that it is injective. As $\dim V^*=\dim V$, this means that it is bijective ({prf:ref}`cor-injective-surjective`).

Let $B$ be nondegenerate. By (5) there is exactly one $c_i\in V$ such that $w\mapsto B(c_i,w)$ is the $i$-th coordinate function of the
basis $b_1,\dots,b_n$; these are the conditions in the statement. If $v\in V$, then $v-\sum_iB(v,b_i)c_i$ is mapped to $0$ in (5), since its
value at each $b_j$ is $0$. So it is $0$. Hence $c_1,\dots,c_n$ span $V$, and they form a basis by {prf:ref}`prop-dimension-of-subspaces`(2).
:::

:::{prf:definition} Orthogonal complement
:label: def-bilinear-orthogonal-complement

Let $B$ be a symmetric or alternating bilinear form on a vector space $V$. Vectors $v,w\in V$ are *orthogonal* for $B$ if $B(v,w)=0$;
this is the same as $B(w,v)=0$, for alternating forms by {prf:ref}`prop-alternating-maps`(2). The *orthogonal complement* of a
subspace $W$ of $V$ is the subspace
$$
W^\perp=\{v\in V:B(w,v)=0\text{ for all }w\in W\}.
$$
A basis $b_1,\dots,b_n$ of $V$ is *orthogonal* for $B$ if $B(b_i,b_j)=0$ for $i\neq j$, that is, if the matrix of $B$ is a diagonal matrix.
:::

:::{prf:theorem} Orthogonal complements
:label: thm-bilinear-orthogonal-complement

Let $B$ be a symmetric or alternating bilinear form on a finite-dimensional vector space $V$ over $K$, and let $W$ be a subspace of $V$.

1. We have $\dim W+\dim W^\perp=\dim V+\dim(W\cap\operatorname{rad}B)$.
1. The restriction of $B$ to $W$ is nondegenerate if and only if $W\cap W^\perp=\{0\}$, and if and only if every element of $V$ is in
   exactly one way the sum of an element of $W$ and an element of $W^\perp$.
1. If $B$ is nondegenerate, then $\dim W^\perp=\dim V-\dim W$ and $(W^\perp)^\perp=W$, and the restriction of $B$ to $W$ is nondegenerate
   if and only if its restriction to $W^\perp$ is.
:::

:::{prf:proof}
(1) The linear map $W\to V^*$ that sends $w$ to $v\mapsto B(w,v)$ has the kernel $W\cap\operatorname{rad}B$. Let $\varphi_1,\dots,\varphi_d$
be a basis of its image, so $d=\dim W-\dim(W\cap\operatorname{rad}B)$ by {prf:ref}`thm-rank-nullity`. Then $W^\perp$ is the kernel of the
linear map $\varphi\colon V\to K^d$, $v\mapsto(\varphi_1(v),\dots,\varphi_d(v))$. This map is surjective: otherwise there is a linear map
$K^d\to K$ that is not zero, and is zero on $\varphi(V)$; it has the form $x\mapsto\sum_ia_ix_i$, so $\sum_ia_i\varphi_i=0$ with
coefficients that are not all zero, and $\varphi_1,\dots,\varphi_d$ are not linearly independent. Hence $\dim W^\perp=\dim V-d$ by
{prf:ref}`thm-rank-nullity`.

(2) The radical of the restriction is $W\cap W^\perp$. This gives the first equivalence. If every element of $V$ is in exactly one way a sum
$w+w'$ with $w\in W$ and $w'\in W^\perp$, then $W\cap W^\perp=\{0\}$. Conversely let $W\cap W^\perp=\{0\}$. The sums $w+w'$ are then
uniquely determined by $w$ and $w'$, and they form a subspace of dimension $\dim W+\dim W^\perp\geq\dim V$ by
{prf:ref}`cor-dimension-formulas` and (1), so this subspace is $V$.

(3) If $\operatorname{rad}B=\{0\}$, then (1) gives the first equation, and for $W^\perp$ in the place of $W$ it gives
$\dim(W^\perp)^\perp=\dim W$. Clearly $W\subseteq(W^\perp)^\perp$, so the two are equal. The last statement follows from (2), since
$W^\perp\cap(W^\perp)^\perp=W^\perp\cap W$.
:::

:::{prf:theorem} Orthogonal bases for symmetric forms
:label: thm-orthogonal-bases

Let $K$ be a field of characteristic different from $2$, and let $B$ be a symmetric bilinear form on a finite-dimensional vector space $V$
over $K$. Then $V$ has a basis that is orthogonal for $B$. In other words, for every symmetric matrix $G\in M_n(K)$ there is an
invertible matrix $P\in M_n(K)$ such that $P^{\mathsf T}GP$ is a diagonal matrix.

If $b_1,\dots,b_n$ is an orthogonal basis for $B$, over a field of any characteristic, then the $b_i$ with $B(b_i,b_i)=0$ form a basis of
$\operatorname{rad}B$. In particular $B$ is nondegenerate if and only if $B(b_i,b_i)\neq0$ for all $i$.
:::

:::{prf:proof}
The first statement is proved by induction on $\dim V$. If $B=0$, every basis is orthogonal. Otherwise let $B(x,y)\neq0$. Since
$$
2B(x,y)=B(x+y,x+y)-B(x,x)-B(y,y)
$$
and $2\neq0$ in $K$, there is $b\in V$ with $B(b,b)\neq0$. The restriction of $B$ to $W=Kb$ is nondegenerate, so $V$ is the direct sum of
$W$ and $W^\perp$ by {prf:ref}`thm-bilinear-orthogonal-complement`(2). By the induction hypothesis $W^\perp$ has an orthogonal basis, and
together with $b$ it is an orthogonal basis of $V$. For the statement on matrices take the form on $K^n$ with the matrix $G$ and use
{prf:ref}`prop-gram-matrix`(2); the matrix $P$ is invertible, because its columns form a basis of $K^n$
({prf:ref}`cor-invertible-matrices`).

For the last statement let $v=\sum_ix_ib_i$. Then $B(v,b_j)=x_jB(b_j,b_j)$. So $v\in\operatorname{rad}B$ if and only if $x_j=0$ for all $j$
with $B(b_j,b_j)\neq0$.
:::

:::{prf:theorem} Classification of alternating forms
:label: thm-alternating-bilinear-forms

Let $B$ be an alternating bilinear form on a finite-dimensional vector space $V$ over a field $K$ of any characteristic. Then there is a basis
$$
e_1,f_1,\dots,e_m,f_m,g_1,\dots,g_r
$$
of $V$ with $B(e_i,f_i)=1=-B(f_i,e_i)$ for $i=1,\dots,m$, such that $B$ is zero at all other pairs of elements of the basis. The elements
$g_1,\dots,g_r$ form a basis of $\operatorname{rad}B$. In particular $\dim V-\dim\operatorname{rad}B$ is even, and the dimension of a space
with a nondegenerate alternating form is even. The determinant of the matrix of $B$ with respect to any basis of $V$ is a square in $K$.
:::

:::{prf:proof}
The first statement is proved by induction on $\dim V$. If $B=0$, take $m=0$ and any basis. Otherwise there are $e,f\in V$ with
$B(e,f)\neq0$, and if we multiply $f$ by a scalar, we get $B(e,f)=1$. These elements are linearly independent: from $xe+yf=0$ we get
$0=B(e,xe+yf)=y$ and $0=B(xe+yf,f)=x$. The matrix of the restriction of $B$ to the subspace $W$ spanned by $e$ and $f$ has the rows $(0,1)$
and $(-1,0)$ and the determinant $1$. So $V$ is the direct sum of $W$ and $W^\perp$ by {prf:ref}`thm-nondegenerate-bilinear-forms`
and {prf:ref}`thm-bilinear-orthogonal-complement`(2). Now apply the induction hypothesis to $W^\perp$.

Let $v=\sum_i(x_ie_i+y_if_i)+\sum_kz_kg_k$. Then $B(v,f_i)=x_i$ and $B(e_i,v)=y_i$. So $v\in\operatorname{rad}B$ if and only if all $x_i$
and $y_i$ are $0$. The determinant of the matrix of $B$ with respect to the basis in the statement is $1$ if $r=0$, and $0$ if $r>0$, since
then the matrix has a column of zeros. For another basis it is multiplied by $\det(P)^2$, by {prf:ref}`prop-gram-matrix`(2).
:::

:::{prf:example} Bilinear forms with special properties
:label: ex-bilinear-forms

1. On $M_n(K)$ the form $B(X,Y)=\operatorname{tr}(XY)$ is symmetric by {prf:ref}`prop-trace-of-a-product`. It is nondegenerate: if
   $E_{ij}$ is the matrix with the entry $1$ in row $i$ and column $j$ and $0$ elsewhere, then $\operatorname{tr}(XE_{ji})$ is the entry of
   $X$ in row $i$ and column $j$. The dual basis of the $E_{ij}$ consists of the matrices $E_{ji}$.
1. Let $B$ be the form on $K^2$ whose matrix has the rows $(0,1)$ and $(1,0)$. It is symmetric and nondegenerate, and its restriction to
   the subspace $W$ spanned by $e_1$ is zero, so $W^\perp=W$. If the characteristic of $K$ is not $2$, then $e_1+e_2$ and $e_1-e_2$ form an
   orthogonal basis. If it is $2$, then $B$ is alternating, and there is no orthogonal basis: the matrix of $B$ would be a diagonal matrix
   with zeros on the diagonal, but $B\neq0$.
1. In infinite dimension a nondegenerate form need not give a bijection of $V$ and $V^*$. On the space $V=K[t]$ let
   $B(\sum_ia_it^i,\sum_ib_it^i)=\sum_ia_ib_i$. This form is symmetric and nondegenerate, and the linear map $V\to K$, $p\mapsto p(1)$, is
   not of the form $q\mapsto B(p,q)$, since $B(p,t^i)=0$ if $i$ is larger than the degree of $p$. For the subspace $W$ of the polynomials $p$
   with $p(1)=0$ we have $W^\perp=\{0\}$ and $(W^\perp)^\perp\neq W$.
:::

A symmetric bilinear form over the real numbers with $B(v,v)>0$ for all $v\neq0$ is an inner product. For a symmetric operator on a
finite-dimensional space with an inner product there is even an orthonormal basis of eigenvectors
({prf:ref}`thm-finite-dimensional-spectral-theorem`).

% history

The theorem that a quadratic form with real coefficients can be written as a sum of multiples of
squares of linear forms, which is the statement of {prf:ref}`thm-orthogonal-bases` for the real
numbers, is usually attributed to Lagrange, who proved it in 1759; a proof by completing squares is
given by Ghys and Ranicki (Section 1.2, pp. 7–8 of {cite}`GhysRanicki2016`). Bilinear forms and
their matrices were studied by Frobenius in his paper of 1878 on linear substitutions and bilinear
forms {cite:p}`Frobenius1878`. In the paper that he published in 1879 on total differential
equations he called $m$ the rank of a determinant if all its subdeterminants of degree $m+1$ are
zero but not all those of degree $m$ are (p. 1 of {cite}`Frobenius1879`).

The page follows Section 1 of the book of Elman, Karpenko, and Merkurjev
{cite:p}`ElmanKarpenkoMerkurjev2008` and Sections 1, 3, and 8 of Chapter XV of the book of Lang
{cite:p}`Lang2002`. Both treat symmetric and alternating forms together, the former over fields of
any characteristic. The matrices of bilinear forms are treated in Section 9A of the book of Axler
{cite:p}`Axler2024`, over the real and the complex numbers.
Bilinear forms on finite-dimensional vector spaces are also treated in the book of Knapp (Chapter
VI of {cite}`Knapp2016a`), which is freely available.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`. Bilinear forms are defined in
`BilinearMap` (by Kenny Lau and Mario Carneiro). Their properties, orthogonal complements, and the dual basis are in
`BilinearForm` (by Andreas Swerdlow and Kexing Ying), perfect pairings in `PerfectPairing/Basic` (by Oliver Nash and
Yaël Dillies), the comparison of alternating and skew-symmetric forms in
`SesquilinearForm/Basic` (by Andreas Swerdlow), the matrices in `Matrix/BilinearForm` (by Anne Baanen and Kexing Ying),
and orthogonal bases in `QuadraticForm/Basic` (by Anne Baanen, Kexing Ying, and Eric Wieser). Mathlib states the results on
orthogonal complements for reflexive forms, that is, forms for which $B(x,y)=0$ implies $B(y,x)=0$. A classification of alternating forms
and a name for skew-symmetric forms were not found in Mathlib, but they are in Tau Ceti, in the directory `TauCeti/LinearAlgebra`
(by the Tau Ceti contributors). The classification, for free modules over principal ideal domains, is in
`BilinearForm/ElementaryDivisors.lean`, with the dimensions in `BilinearForm/SymplecticBasis.lean` and the determinant
in `Matrix/Determinant/Skew.lean`; the skew-symmetric forms are in `BilinearForm/Symmetric.lean`. Other files there
contain the criterion for the matrix of an alternating form (`Matrix/BilinearForm.lean` and
`Matrix/Alternating/Basic.lean`) and the coordinates with respect to an orthogonal basis, which give the radical
(`BilinearForm/Diagonalization.lean`). The form $\operatorname{tr}(XY)$ on matrices is in
`TauCeti/Algebra/Lie/GeneralLinear/TraceForm.lean`.
