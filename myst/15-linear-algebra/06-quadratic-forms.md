(sec-quadratic-forms)=
# Quadratic forms and Sylvester's law of inertia

A quadratic form on a finite-dimensional vector space is a function that is given in coordinates by a homogeneous polynomial of degree $2$,
such as $x^2+3xy-y^2$. Over a field of characteristic different from $2$ a change of coordinates brings it to the form
$a_1x_1^2+\dots+a_nx_n^2$. Over the real numbers every such coordinate system gives the same number of positive and the same number of
negative coefficients, by Sylvester's law of inertia. For example, $xy=\frac14(x+y)^2-\frac14(x-y)^2$ has one positive and one negative
coefficient.

This page contains quadratic forms and isometries ({prf:ref}`def-quadratic-form`), with their relation to bilinear forms
({prf:ref}`prop-quadratic-and-bilinear-forms`); the radical and the rank ({prf:ref}`def-quadratic-radical`); the
diagonalisation of quadratic forms ({prf:ref}`thm-diagonalisation-of-quadratic-forms`); the signature over an ordered field
({prf:ref}`def-quadratic-signature`) and Sylvester's law of inertia ({prf:ref}`thm-sylvester-law-of-inertia`); the classification of
quadratic forms over the complex and over the real numbers ({prf:ref}`thm-classification-of-quadratic-forms`); and examples
({prf:ref}`ex-quadratic-forms`).

**Conventions.** On this page $R$ is a commutative ring with unit element and $K$ is a field. Bilinear forms, their matrices, and
orthogonal bases are as on the page [Bilinear forms](#sec-bilinear-forms). The characteristic of $K$ is different from $2$ if and only if
$2$ is invertible in $K$.

:::{prf:definition} Quadratic forms and isometries
:label: def-quadratic-form

Let $M$ be a module over $R$. A *quadratic form* on $M$ is a map $Q\colon M\to R$ such that $Q(ax)=a^2Q(x)$ for all $a\in R$ and
$x\in M$, and such that
$$
P_Q(x,y)=Q(x+y)-Q(x)-Q(y)
$$
is a bilinear form on $M$, the *polar form* of $Q$. An *isometry* of quadratic forms $Q$ on $M$ and $Q'$ on $M'$ is a bijective
linear map $f\colon M\to M'$ with $Q'(f(x))=Q(x)$ for all $x\in M$. If there is an isometry, then $Q$ and $Q'$ are *isometric*.
:::

:::{prf:proposition} Quadratic and bilinear forms
:label: prop-quadratic-and-bilinear-forms

Let $M$ be a module over $R$. For a bilinear form $B$ on $M$ let $Q_B(x)=B(x,x)$.

1. The map $Q_B$ is a quadratic form with the polar form $(x,y)\mapsto B(x,y)+B(y,x)$.
1. If $M$ has a basis $b_1,\dots,b_n$, then the quadratic forms on $M$ are the maps
   $$
   Q(x_1b_1+\dots+x_nb_n)=\sum_{1\leq i\leq j\leq n}a_{ij}x_ix_j
   $$
   with $a_{ij}\in R$. The coefficients are determined by $Q$: $a_{ii}=Q(b_i)$, and $a_{ij}=P_Q(b_i,b_j)$ for $i<j$. Every quadratic form on
   $M$ is of the form $Q_B$ for some bilinear form $B$.
1. If $2$ is invertible in $R$, then $B\mapsto Q_B$ is a bijection between the symmetric bilinear forms and the quadratic forms on $M$.
   The symmetric bilinear form that belongs to $Q$ is $\frac12P_Q$.
:::

:::{prf:proof}
(1) We have $B(ax,ax)=a^2B(x,x)$ and $B(x+y,x+y)-B(x,x)-B(y,y)=B(x,y)+B(y,x)$.

(2) Let $Q$ be a quadratic form. From $Q(x+y)=Q(x)+Q(y)+P_Q(x,y)$ we get by induction on the number of the coordinates that are not zero
$$
Q(x_1b_1+\dots+x_nb_n)=\sum_ix_i^2Q(b_i)+\sum_{i<j}x_ix_jP_Q(b_i,b_j).
$$
This is the form in the statement. Conversely let $a_{ij}\in R$ for $i\leq j$, and let $B$ be the bilinear form with $B(b_i,b_j)=a_{ij}$ for
$i\leq j$ and $B(b_i,b_j)=0$ for $i>j$, which exists by {prf:ref}`prop-gram-matrix`(1). Then $Q_B$ is the map in the statement. So
this map is a quadratic form by (1), and $Q_B(b_i)=a_{ii}$ and $P_{Q_B}(b_i,b_j)=a_{ij}$ for $i<j$.

(3) If $B$ is symmetric, then $P_{Q_B}=2B$ by (1), so $B=\frac12P_{Q_B}$ is determined by $Q_B$. If $Q$ is a quadratic form and
$B=\frac12P_Q$, then $B$ is symmetric, and $Q_B(x)=\frac12(Q(2x)-2Q(x))=\frac12(4-2)Q(x)=Q(x)$.
:::

:::{prf:definition} Radical and rank
:label: def-quadratic-radical

Let $K$ be a field of characteristic different from $2$, let $Q$ be a quadratic form on a vector space $V$ over $K$, and let $B=\frac12P_Q$
be its symmetric bilinear form. The *radical* of $Q$ is the subspace
$$
\operatorname{rad}Q=\operatorname{rad}B=\{v\in V:Q(v+w)=Q(w)\text{ for all }w\in V\}.
$$
The form $Q$ is *nondegenerate* if $\operatorname{rad}Q=\{0\}$. If $V$ has finite dimension, the number
$\dim V-\dim\operatorname{rad}Q$ is the *rank* of $Q$. A basis of $V$ is *orthogonal* for $Q$ if it is orthogonal for $B$.
:::

The two descriptions of the radical agree. If $B(v,w)=0$ for all $w$, then $Q(v)=B(v,v)=0$ and $Q(v+w)=Q(v)+Q(w)+2B(v,w)=Q(w)$. If
$Q(v+w)=Q(w)$ for all $w$, then the case $w=0$ gives $Q(v)=0$, and so $2B(v,w)=0$ for all $w$. An isometry maps the radical onto the
radical, so isometric forms have the same rank.

:::{prf:theorem} Diagonalisation of quadratic forms
:label: thm-diagonalisation-of-quadratic-forms

Let $K$ be a field of characteristic different from $2$, and let $Q$ be a quadratic form on a vector space $V$ over $K$ of finite dimension
$n$. Then $V$ has an orthogonal basis for $Q$. If $b_1,\dots,b_n$ is such a basis and $a_i=Q(b_i)$, then
$$
Q(x_1b_1+\dots+x_nb_n)=a_1x_1^2+\dots+a_nx_n^2 .
$$
So $Q$ is isometric to the quadratic form $a_1x_1^2+\dots+a_nx_n^2$ on $K^n$. The number of the coefficients $a_i$ that are not zero is the
rank of $Q$. If $c_1,\dots,c_n\in K$ are not zero, then $Q$ is also isometric to $a_1c_1^2x_1^2+\dots+a_nc_n^2x_n^2$.
:::

:::{prf:proof}
The first statement is {prf:ref}`thm-orthogonal-bases` for $B=\frac12P_Q$. The formula holds because $B(b_i,b_j)=0$ for $i\neq j$. The
elements $b_i$ with $a_i=0$ form a basis of the radical by the same theorem, which gives the rank. For the last statement take the basis
$c_1b_1,\dots,c_nb_n$.
:::

:::{prf:definition} Definite forms and signature
:label: def-quadratic-signature

Let $K$ be an ordered field and let $Q$ be a quadratic form on a vector space $V$ over $K$. The form is *positive definite* if $Q(v)>0$
for all $v\in V$ with $v\neq0$, and *negative definite* if $Q(v)<0$ for all $v\neq0$. If $V$ has finite dimension, let $p(Q)$ be the
largest dimension of a subspace of $V$ on which $Q$ is positive definite, and let $q(Q)$ be the largest dimension of a subspace on which $Q$
is negative definite. The pair $(p(Q),q(Q))$ is the *signature* of $Q$. Often the number $p(Q)-q(Q)$ is called the signature.
:::

:::{prf:theorem} Sylvester's law of inertia
:label: thm-sylvester-law-of-inertia

Let $K$ be an ordered field and let $Q$ be a quadratic form on a vector space $V$ over $K$ of finite dimension $n$. If $b_1,\dots,b_n$ is
any orthogonal basis of $V$ for $Q$, then $Q(b_i)>0$ for exactly $p(Q)$ of the indices $i$, and $Q(b_i)<0$ for exactly $q(Q)$ of them. In
particular
$$
p(Q)+q(Q)+\dim\operatorname{rad}Q=n .
$$
:::

:::{prf:proof}
An ordered field has characteristic $0$, and the squares of its nonzero elements are positive. Let $p'$ be the number of the indices $i$
with $Q(b_i)>0$. By {prf:ref}`thm-diagonalisation-of-quadratic-forms` we have $Q(\sum_ix_ib_i)=\sum_iQ(b_i)x_i^2$. So $Q$ is positive
definite on the subspace spanned by the $b_i$ with $Q(b_i)>0$, and $p(Q)\geq p'$. Let $N$ be the subspace spanned by the other $b_i$. It has
dimension $n-p'$, and $Q(v)\leq0$ for $v\in N$. If $Q$ is positive definite on a subspace $U$, then $U\cap N=\{0\}$, and
$\dim U+\dim N\leq n$ by {prf:ref}`cor-dimension-formulas`. So $\dim U\leq p'$, and $p(Q)=p'$. The statement on $q(Q)$ follows if we
apply this to $-Q$.

An orthogonal basis exists by {prf:ref}`thm-diagonalisation-of-quadratic-forms`, and by the same theorem the number of its elements with
$Q(b_i)=0$ is $\dim\operatorname{rad}Q$. This gives the formula.
:::

:::{prf:theorem} Classification over the complex and over the real numbers
:label: thm-classification-of-quadratic-forms

Let $Q$ be a quadratic form on a vector space $V$ over $K$ of finite dimension $n$.

1. Let $K$ be an algebraically closed field of characteristic different from $2$, for example $K=\mathbb{C}$. Then $Q$ is isometric to
   the form $x_1^2+\dots+x_r^2$ on $K^n$, where $r$ is the rank of $Q$. Two quadratic forms on finite-dimensional vector spaces over $K$ are
   isometric if and only if the spaces have the same dimension and the forms have the same rank.
1. Let $K$ be an ordered field in which every positive element is a square, for example $K=\mathbb{R}$. Then $Q$ is isometric to the form
   $$
   x_1^2+\dots+x_p^2-x_{p+1}^2-\dots-x_{p+q}^2
   $$
   on $K^n$, where $p=p(Q)$ and $q=q(Q)$. Two quadratic forms on finite-dimensional vector spaces over $K$ are isometric if and only if the
   spaces have the same dimension and the forms have the same signature.
1. Let $K=\mathbb{R}$, and let $G$ be the matrix of the bilinear form $\frac12P_Q$ with respect to a basis of $V$. Then $p(Q)$ is the
   number of the positive eigenvalues of $G$ and $q(Q)$ the number of the negative ones, where an eigenvalue $\lambda$ is counted
   $\dim E_\lambda(G)$ times.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-diagonalisation-of-quadratic-forms` there is an orthogonal basis $b_1,\dots,b_n$ in which $a_i=Q(b_i)$ is not zero
for $i\leq r$ and zero for $i>r$. For $i\leq r$ there is $c_i\in K$ with $c_i^2=a_i^{-1}$, and we multiply $b_i$ by $c_i$. Isometric forms
have the same dimension and rank, and forms with the same dimension and rank are isometric to the same form on $K^n$.

(2) By {prf:ref}`thm-sylvester-law-of-inertia` there is an orthogonal basis with $Q(b_i)>0$ for $i\leq p$, $Q(b_i)<0$ for $p<i\leq p+q$,
and $Q(b_i)=0$ for $i>p+q$. For $i\leq p+q$ there is $c_i\in K$ with $c_i^2=|Q(b_i)|^{-1}$, and we multiply $b_i$ by $c_i$. An isometry
preserves the dimension and the signature, by the definition of the signature, and forms with the same dimension and signature are isometric
to the same form on $K^n$.

(3) By {prf:ref}`prop-gram-matrix` and {prf:ref}`prop-quadratic-and-bilinear-forms`(3) the form $Q$ is isometric to the form
$x\mapsto x^{\mathsf T}Gx$ on $\mathbb{R}^n$, and $G$ is symmetric. By {prf:ref}`thm-finite-dimensional-spectral-theorem` there is an
orthonormal basis $v_1,\dots,v_n$ of $\mathbb{R}^n$, for the usual inner product, with $Gv_i=\lambda_iv_i$ and $\lambda_i\in\mathbb{R}$, and
each eigenvalue $\lambda$ occurs $\dim E_\lambda(G)$ times among the $\lambda_i$. Since $v_i^{\mathsf T}Gv_j=\lambda_jv_i^{\mathsf T}v_j$,
this basis is orthogonal for the form, with the values $\lambda_i$. Now apply {prf:ref}`thm-sylvester-law-of-inertia`.
:::

:::{prf:example} Binary forms and the necessity of the hypotheses
:label: ex-quadratic-forms

1. Let $Q(x,y)=ax^2+bxy+cy^2$ on $\mathbb{R}^2$. The matrix of the symmetric bilinear form of $Q$ has the rows $(a,\frac b2)$ and
   $(\frac b2,c)$ and the determinant $-\frac14(b^2-4ac)$. In an orthogonal basis the determinant is the product $a_1a_2$ of the
   coefficients, and it differs from the first one by the factor $\det(P)^2>0$. So $Q$ has the signature $(1,1)$ if and
   only if $b^2-4ac>0$, and $Q$ is positive or negative definite if and only if $b^2-4ac<0$; the sign of $a$ then tells which.
1. The forms $x^2+y^2$ and $x^2+2y^2$ on $\mathbb{Q}^2$ have the same signature $(2,0)$, but they are not isometric. For the determinants
   $1$ and $2$ of their matrices differ by the factor $2$, which is not the square of a rational number. So the hypothesis on squares in
   {prf:ref}`thm-classification-of-quadratic-forms`(2) cannot be omitted.
1. Let $K$ be a field of characteristic $2$ and $Q(x,y)=xy$ on $K^2$. The polar form is $P_Q((x,y),(x',y'))=xy'+x'y$, which is not zero.
   The polar form of $a_1x_1^2+a_2x_2^2$ is zero, so $Q$ is not isometric to a form of this kind. And $Q$ is not of the form $Q_B$ with a
   symmetric $B$, since the polar form of $Q_B$ would be $2B=0$. Hence the characteristic has to be different from $2$ in
   {prf:ref}`thm-diagonalisation-of-quadratic-forms` and in {prf:ref}`prop-quadratic-and-bilinear-forms`(3).
:::

% history

The law of inertia is named after Sylvester, who gave it in 1852 as a remark that is easily
proved. In his memoir of 1853 he calls it the law of inertia for quadratic forms and proves it
(Section IV, pp. 480–481 of {cite}`Sylvester1853`). Jacobi had found a proof earlier, which was
printed in 1857, after his death, together with a letter of Hermite and a comment of Borchardt; and
Gauss treated the law in his lectures of 1846, according to his student Riemann. The word
*signature* was introduced by Frobenius. This history is told by Ghys and Ranicki (Sections 1.2 and
1.3 of {cite}`GhysRanicki2016`), who describe many uses of the signature in topology and dynamics.

The proof on this page, with a subspace on which the form is positive definite and one on which it
has no positive value, is the one in Theorem 1.3 of {cite}`GhysRanicki2016`; it is close to the proof in
Section 4 of Chapter XV of the book of Lang {cite:p}`Lang2002`, which is for nondegenerate forms
over an ordered field. The definition of a quadratic form and the relation to bilinear forms
follow Section 7 of the book of Elman, Karpenko, and Merkurjev
{cite:p}`ElmanKarpenkoMerkurjev2008`, where the theory is developed over fields of any
characteristic. Quadratic forms over the real and the complex numbers are also in Section 9A of
the book of Axler {cite:p}`Axler2024`.
The law of inertia is also in the book of Knapp (Theorem 6.6 of {cite}`Knapp2016a`), which is
freely available.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra/QuadraticForm`. Quadratic forms,
more generally quadratic maps with values in a module, and the existence of an orthogonal basis are in `Basic` (by Anne Baanen,
Kexing Ying, and Eric Wieser), the formula with coefficients in `Basis` (by Eric Wieser), and isometries and sums of squares with
coefficients in `IsometryEquiv` (by Kexing Ying and Eric Wieser). The classification over algebraically closed fields is in
`AlgClosed`, and the normal form over the real numbers in `Real` (by Anne Baanen, Kexing Ying, and Eric Wieser). The radical
and the signature over an ordered field, with the uniqueness in the law of inertia, are in `Radical` and `Signature` (by David
Loeffler). Some statements were not found in Mathlib, but they are in Tau Ceti (by the Tau Ceti contributors). In the directory
`TauCeti/LinearAlgebra/QuadraticForm` the classification of real forms is in `Real.lean`, the form on the quotient by
the radical in `Radical.lean`, the classification of nondegenerate forms over separably closed fields in
`SepClosed.lean`, and the examples of binary forms are in `Binary.lean`, `Binary/Signature.lean`,
`CharTwo.lean`, and `Standard.lean`. The signature in terms of the eigenvalues is in
`TauCeti/Analysis/InnerProductSpace/Symmetric/Signature.lean`.
