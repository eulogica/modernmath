(sec-reduced-norm)=
# Reduced trace and reduced norm


The reduced trace and the reduced norm extend the trace and the determinant of matrices to all central simple algebras over a field. Such an
algebra becomes a matrix algebra over a larger field, and the trace and the determinant that are computed there have their values in the
original field.

For example, a real quaternion $x=a+bi+cj+dk$ has the reduced trace $2a$ and the reduced norm $a^2+b^2+c^2+d^2$. The left multiplication by
$x$ is a linear map of a real vector space of dimension $4$. Its trace $4a$ is twice the reduced trace, and its determinant
$(a^2+b^2+c^2+d^2)^2$ is the square of the reduced norm.

This page contains, as its main results, the theorem that the characteristic polynomial of an element in a splitting does not depend on the
splitting and has coefficients in the ground field ({prf:ref}`thm-reduced-characteristic-polynomial`), which gives the reduced
characteristic polynomial, the reduced trace, and the reduced norm ({prf:ref}`def-reduced-characteristic-polynomial`); their algebraic
properties ({prf:ref}`prop-reduced-norm-properties`); the determinant of an element on a module ({prf:ref}`prop-reduced-norm-isogeny`), with
the case of the endomorphisms of an isotypic module ({prf:ref}`cor-reduced-norm-endomorphism-ring`); the nondegeneracy of the trace form
({prf:ref}`prop-reduced-trace-form`); its signature over the real numbers, together with the compactness of the group of the elements of
reduced norm $1$ ({prf:ref}`prop-real-reduced-trace-signature`); and a test that decides at a real embedding, by counting sign changes,
which of the two real algebras an algebra becomes ({prf:ref}`cor-real-splitting-test`).

It also contains the extension of scalars of central simple algebras ({prf:ref}`lem-scalar-extension-central-simple`), with degrees and
splitting fields ({prf:ref}`def-degree-and-splitting-field`); Newton's identities for matrices ({prf:ref}`lem-newton-identities`); the
behaviour of the reduced norm under isomorphisms, extensions of the ground field, and the formation of matrices
({prf:ref}`prop-reduced-norm-functoriality`), and on subfields ({prf:ref}`prop-reduced-norm-subfields`); the examples of quaternion algebras
({prf:ref}`ex-reduced-norm-quaternion-algebras`) and cyclic algebras ({prf:ref}`ex-reduced-norm-cyclic-algebras`); the group of the elements
of reduced norm $1$ ({prf:ref}`def-reduced-norm-one-group`); the determinant of a linear map over a subfield
({prf:ref}`lem-determinant-restriction-of-scalars`); products of central simple algebras ({prf:ref}`def-reduced-norm-products`) and the
extension of a ground field below the centre ({prf:ref}`prop-reduced-norm-ground-field`); and Descartes' rule of signs
({prf:ref}`def-sign-changes`, {prf:ref}`thm-descartes-rule-of-signs`, and {prf:ref}`lem-real-rooted-sign-changes`), with an example of the
test ({prf:ref}`ex-real-splitting-test`).

**Conventions.** On this page $K$ is a field. An algebra over $K$ is associative and has a unit element, and homomorphisms of algebras
preserve the unit element. A central simple algebra has finite dimension ({prf:ref}`def-central-simple`). An extension field of $K$ is a
field $L$ with a homomorphism $K\to L$, which is written as an inclusion; it need not be algebraic. If $B$ is an algebra over $K$, then
$L\otimes_KB$ is an algebra over $L$. The variable of polynomials is $t$, and $\chi_A=\det(t\,1_n-A)$ is the characteristic polynomial of a
matrix $A$ with $n$ rows. The matrix units are $E_{ij}$. For an element $a$ of an algebra $B$ the maps $\lambda_a\colon y\mapsto ay$ and
$\rho_a\colon y\mapsto ya$ from $B$ to $B$ are the left and the right multiplication by $a$. Modules are left modules unless it is said
otherwise. The group of the invertible elements of a ring $B$ is $B^\times$.

(sec-splitting-fields-of-algebras)=
## Extension of scalars and splitting fields

:::{prf:lemma} Extension of scalars of central simple algebras
:label: lem-scalar-extension-central-simple

Let $B$ be a central simple algebra over a field $K$.

1. For every extension field $L$ of $K$ the algebra $L\otimes_KB$ is a central simple algebra over $L$, and $\dim_L(L\otimes_KB)=\dim_KB$.
1. There is exactly one integer $d\geq1$ with $\dim_KB=d^2$. If $L$ is an algebraically closed extension field of $K$, then
   $L\otimes_KB\cong M_d(L)$ as algebras over $L$.
1. Let $d$ be as in (2), let $L$ be an extension field of $K$, and let $\varphi\colon B\to M_d(L)$ be a homomorphism of $K$-algebras. Then

   $$
     \widehat\varphi\colon L\otimes_KB\to M_d(L),\qquad c\otimes b\mapsto c\,\varphi(b),
   $$

   is an isomorphism of $L$-algebras. In particular $\varphi$ is injective, and if $(b_i)$ is a basis of $B$ over $K$, then $(\varphi(b_i))$
   is a basis of $M_d(L)$ over $L$.
1. Let $B=M_n(D)$ with $n\geq1$ and a division algebra $D$ with centre $K$. Then $D$ has a maximal subfield $L$ that is separable over $K$.
   If $L$ is a maximal subfield of $D$, then $d=n[L:K]$, and there is a homomorphism of $K$-algebras $B\to M_d(L)$. So for every $B$ there
   are a finite separable extension $L$ of $K$ and a homomorphism $B\to M_d(L)$ of $K$-algebras.
:::

:::{prf:proof}
Let $B\cong M_n(D)$ with a division algebra $D$ of finite dimension and centre $K$ ({prf:ref}`def-central-simple`).

(1) By {prf:ref}`prop-tensor-products-of-standard-algebras`(2) and {prf:ref}`prop-tensor-product-of-algebras-isomorphisms`(1)

$$
\begin{aligned}
L\otimes_KM_n(D)&\cong L\otimes_K\bigl(D\otimes_KM_n(K)\bigr)\\
&\cong(L\otimes_KD)\otimes_KM_n(K)\cong M_n(L\otimes_KD),
\end{aligned}
$$

and $c\otimes(x_{ij})$ corresponds to the matrix $(c\otimes x_{ij})$, so this is an isomorphism of $L$-algebras. Since $D$ is a division
algebra with centre $K$ and $L$ is a division algebra over $K$, {prf:ref}`thm-tensor-division` says that $D\otimes_KL\cong L\otimes_KD$ is a
simple ring with the centre $L\otimes1$. So $M_n(L\otimes_KD)$ is simple by {prf:ref}`lem-matrix-ideals`. A matrix that commutes with all
$E_{ij}$ is a scalar matrix $z1_n$, and it is in the centre if and only if $z$ is in the centre $L$ of $L\otimes_KD$. So $L\otimes_KB$ is
central simple over $L$. The dimension is given by {prf:ref}`prop-extension-of-scalars`(1).

(2) Let $L$ be algebraically closed. The simple algebra $L\otimes_KB$ has finite dimension over $L$, so it is left artinian and hence
semisimple ({prf:ref}`thm-simple-artinian`). By {prf:ref}`cor-wedderburn-algebras` it is a product of matrix algebras over $L$, with only
one factor since it is simple. So $L\otimes_KB\cong M_e(L)$ for an $e\geq1$, and $e^2=\dim_KB$ by (1). Since $K$ has an algebraically closed
extension field ({prf:ref}`thm-algebraic-closure-existence`), this shows that $\dim_KB$ is the square of an integer $d\geq1$, which is
unique, and $e=d$ for every $L$.

(3) The homomorphism $\widehat\varphi$ exists by {prf:ref}`prop-tensor-product-of-algebras-isomorphisms`(2). Its kernel is a two-sided ideal
of $L\otimes_KB$ and does not contain $1$, because $M_d(L)\neq0$. By (1) the kernel is $0$, and both algebras have the dimension $d^2$ over
$L$. So $\widehat\varphi$ is bijective. The basis $(1\otimes b_i)$ of $L\otimes_KB$ ({prf:ref}`prop-extension-of-scalars`(1)) is mapped to
$(\varphi(b_i))$, and $\varphi(b)=\widehat\varphi(1\otimes b)$ is $0$ only for $b=0$.

(4) The first statement is the last statement of {prf:ref}`thm-maximal-subfields`. Let $L$ be a maximal subfield of $D$. By the same theorem
$L$ contains $K$, and $\dim_KD=r^2$ with $r=[L:K]$. So $d^2=\dim_KM_n(D)=n^2r^2$ and $d=nr$. Consider $D$ as a vector space over $L$ by
multiplication from the right. Its dimension is $r^2/r=r$, so the space $D^n$ of columns has the dimension $nr=d$ over $L$. The
multiplication of a column by a matrix $b\in M_n(D)$ from the left commutes with the multiplication by elements of $L$ from the right, so it
is an $L$-linear map $\ell_b$ of $D^n$, and $b\mapsto\ell_b$ is a homomorphism of $K$-algebras, since $K$ is in the centre of $D$. A basis
of $D^n$ over $L$ turns it into a homomorphism $M_n(D)\to M_d(L)$. The last statement follows with a separable $L$.
:::

:::{prf:definition} Degree, splittings, and splitting fields
:label: def-degree-and-splitting-field

Let $B$ be a central simple algebra over a field $K$. The integer $d\geq1$ with $\dim_KB=d^2$ is the *degree* $\deg B$ of $B$. A *splitting*
of $B$ over an extension field $L$ of $K$ is a homomorphism $\psi\colon B\to M_d(L)$ of $K$-algebras. The field $L$ is a *splitting field*
of $B$ if there is a splitting of $B$ over $L$. By {prf:ref}`lem-scalar-extension-central-simple`(3) this is the case if and only if
$L\otimes_KB\cong M_d(L)$ as algebras over $L$. The algebra $B$ is *split* if $K$ is a splitting field of $B$, and this means that $B\cong
M_d(K)$.
:::

An extension field of a splitting field is a splitting field, since $M_d(L)\subseteq M_d(L')$ for $L\subseteq L'$. By
{prf:ref}`lem-scalar-extension-central-simple` every central simple algebra has a splitting field that is a finite separable extension of
$K$, and every algebraically closed extension field of $K$ is a splitting field. The degree of $M_n(D)$ is $n\deg D$.

(sec-reduced-characteristic-polynomial)=
## The reduced characteristic polynomial

:::{prf:theorem} Independence of the splitting
:label: thm-reduced-characteristic-polynomial

Let $B$ be a central simple algebra of degree $d$ over a field $K$.

1. For every $a\in B$ there is a monic polynomial $P_a\in K[t]$ of degree $d$ such that $\chi_{\psi(a)}=P_a$ for every splitting $\psi\colon
   B\to M_d(L)$ of $B$ over any extension field $L$ of $K$.
1. Let $b_1,\dots,b_n$ be a basis of $B$ over $K$, where $n=d^2$. There are polynomials $S_1,\dots,S_d\in K[X_1,\dots,X_n]$ such that $S_k$
   is homogeneous of degree $k$ and for all $x_1,\dots,x_n\in K$ the element $a=x_1b_1+\dots+x_nb_n$ satisfies

   $$
     P_a=t^d+\sum_{k=1}^d(-1)^kS_k(x_1,\dots,x_n)\,t^{d-k}.
   $$
1. For $a\in B$ the $K$-linear maps $\lambda_a\colon y\mapsto ay$ and $\rho_a\colon y\mapsto ya$ of $B$ both have the characteristic
   polynomial $P_a^{\,d}$, and $P_a$ is the only monic polynomial in $K[t]$ whose $d$-th power is this polynomial.
:::

:::{prf:proof}
Let $b_1,\dots,b_n$ be a basis of $B$ over $K$, let $F=K(X_1,\dots,X_n)$ be the field of rational functions in $n$ variables, and let

$$
x=X_1\otimes b_1+\dots+X_n\otimes b_n\in F\otimes_KB .
$$

Let $\mu\in F[t]$ be the minimal polynomial of the $F$-linear map $\lambda_x$ on $F\otimes_KB$. For $p\in F[t]$ we have
$p(\lambda_x)=\lambda_{p(x)}$, so $p(x)=0$ if and only if $\mu$ divides $p$ ({prf:ref}`prop-minimal-polynomial-endomorphism`(1)). The
polynomial $\mu$ depends only on $B$ and the basis.

*Step 1: the matrix $Y$.* Let $\psi\colon B\to M_d(L)$ be a splitting, let $M=L(X_1,\dots,X_n)$ be the field of rational functions over $L$,
which contains $F$, and let $L[X]=L[X_1,\dots,X_n]$. The composite $B\to M_d(L)\subseteq M_d(M)$ is a splitting of $B$ over $M$, so by
{prf:ref}`lem-scalar-extension-central-simple`(3) the matrices $\psi(b_1),\dots,\psi(b_n)$ are a basis of $M_d(L)$ over $L$ and also a basis
of $M_d(M)$ over $M$. Let

$$
\theta\colon F\otimes_KB\to M_d(M),\qquad f\otimes b\mapsto f\,\psi(b),\qquad\text{and}\qquad Y=\theta(x)=\sum_{i=1}^nX_i\psi(b_i).
$$

The map $\theta$ is a homomorphism of $F$-algebras ({prf:ref}`prop-tensor-product-of-algebras-isomorphisms`(2)), and the entries of $Y$ are
linear forms in $X_1,\dots,X_n$ with coefficients in $L$. In particular $\chi_Y\in L[X][t]$. We show that $\mu=\chi_Y$.

*Step 2: the powers $1,Y,\dots,Y^{d-1}$ are linearly independent over $M$.* Suppose that they are linearly dependent. Write the entries of
$Y^k$, for $0\leq k<d$, as the $k$-th row of a matrix with $d$ rows and $d^2$ columns. Its entries are in $L[X]$. All its $d\times d$
subdeterminants are $0$, by {prf:ref}`prop-rank-and-minors`, and they remain $0$ if elements $y_1,\dots,y_n$ of $L$ are substituted for
$X_1,\dots,X_n$. Choose $y_1,\dots,y_n$ such that $\sum_iy_i\psi(b_i)$ is the matrix $N=E_{12}+E_{23}+\dots+E_{d-1,d}$. Then the same
proposition over $L$ shows that $1,N,\dots,N^{d-1}$ are linearly dependent over $L$. But $N^k=\sum_{i=1}^{d-k}E_{i,i+k}$ for $0\leq k<d$,
and these matrices are not $0$ and have their nonzero entries in different places. So they are linearly independent, a contradiction.

*Step 3: $\mu=\chi_Y$.* Let $\mu_Y\in M[t]$ be the minimal polynomial of $Y$ over $M$. Its degree is at least $d$ by Step 2, and it divides
the polynomial $\chi_Y$ of degree $d$, by {prf:ref}`thm-cayley-hamilton` and {prf:ref}`prop-minimal-polynomial-endomorphism`(1). So
$\mu_Y=\chi_Y$. Since $\mu(Y)=\theta(\mu(x))=0$, the polynomial $\mu_Y$ divides $\mu$. On the other hand the $d+1$ matrices $1,Y,\dots,Y^d$
are linearly dependent over $M$, because $\chi_Y(Y)=0$. The coordinates of $Y^k=\theta(x^k)$ with respect to the basis
$\psi(b_1),\dots,\psi(b_n)$ are the coordinates of $x^k$ with respect to $1\otimes b_1,\dots,1\otimes b_n$, and they are in $F$. By
{prf:ref}`prop-rank-and-minors` the rank of a matrix with entries in $F$ is the same over $F$ and over $M$. So $1,x,\dots,x^d$ are linearly
dependent over $F$, and $\mu$ has degree at most $d$. As $\mu$ and $\mu_Y$ are monic, $\mu=\mu_Y=\chi_Y$.

*Step 4: the coefficients of $\mu$.* The coefficients of $\mu=\chi_Y$ are in $F\cap L[X]$. This intersection is $K[X_1,\dots,X_n]$. For let
$f\in L[X]$ with $qf=p$, where $p,q\in K[X_1,\dots,X_n]$ and $q\neq0$. Choose a basis $(e_j)$ of $L$ over $K$ that contains $e_0=1$. Then
$f=\sum_je_jf_j$ and $p=\sum_je_jqf_j$ with uniquely determined $f_j\in K[X_1,\dots,X_n]$, almost all $0$. As $p\in K[X_1,\dots,X_n]$, we
get $qf_j=0$ and so $f_j=0$ for $j\neq0$. So $f=f_0$. By {prf:ref}`prop-characteristic-polynomial`(1) the coefficient of $t^{d-k}$ in
$\chi_Y$ is $(-1)^kS_k$, where $S_k$ is the sum of the principal $k$-minors of $Y$. This is a homogeneous polynomial of degree $k$ in
$X_1,\dots,X_n$, since the entries of $Y$ are linear forms. We have $S_k\in K[X_1,\dots,X_n]$, and $S_k$ does not depend on $\psi$ and $L$,
because $\mu$ does not.

(1) and (2) Let $a=\sum_ix_ib_i$ with $x_i\in K$. The homomorphism of $L$-algebras $L[X]\to L$ with $X_i\mapsto x_i$ takes the matrix $Y$ to
$\psi(a)$. So $\chi_{\psi(a)}$ arises from $\chi_Y$ by the substitution of $x_i$ for $X_i$ ({prf:ref}`prop-characteristic-polynomial`(2)),
and this is the formula in (2). Its right-hand side is a polynomial in $K[t]$ that does not depend on $\psi$ and $L$. Splittings exist by
{prf:ref}`lem-scalar-extension-central-simple`(4).

(3) Let $\psi\colon B\to M_d(L)$ be a splitting. With respect to the bases $(b_i)$ and $(1\otimes b_i)$
({prf:ref}`prop-extension-of-scalars`(1)) the map $\lambda_a$ on $B$ and the left multiplication by $1\otimes a$ on $L\otimes_KB$ have the
same matrix. By {prf:ref}`lem-scalar-extension-central-simple`(3) the latter has the same characteristic polynomial as the left
multiplication by $\psi(a)$ on $M_d(L)$. The space $M_d(L)$ is the direct sum of the $d$ spaces of the matrices with entries in one column,
and on each of them the left multiplication by $\psi(a)$ has the matrix $\psi(a)$. So $\chi_{\lambda_a}=\chi_{\psi(a)}^{\,d}=P_a^{\,d}$ by
{prf:ref}`prop-characteristic-polynomial`(3). For $\rho_a$ one uses rows in place of columns, on which the right multiplication by $\psi(a)$
has the transposed matrix, with the same characteristic polynomial ({prf:ref}`prop-characteristic-polynomial`(2)).

Let $P$ and $Q$ be monic polynomials in $K[t]$ with $P^d=Q^d$. Over an algebraic closure of $K$ ({prf:ref}`thm-algebraic-closure-existence`)
both are products of linear factors $t-\alpha$. The multiplicity of $\alpha$ as a zero of $P^d$ is $d$ times its multiplicity as a zero of
$P$, and the same holds for $Q$. So $P=Q$.
:::

:::{prf:definition} Reduced characteristic polynomial, reduced trace, and reduced norm
:label: def-reduced-characteristic-polynomial

Let $B$ be a central simple algebra of degree $d$ over a field $K$, and let $a\in B$. The polynomial $P_a\in K[t]$ of
{prf:ref}`thm-reduced-characteristic-polynomial` is the *reduced characteristic polynomial* of $a$. It is written

$$
\operatorname{Prd}_a=t^d-s_1(a)t^{d-1}+s_2(a)t^{d-2}-\dots+(-1)^ds_d(a),
$$

or $\operatorname{Prd}_{B,a}$ if the algebra has to be named. The *reduced trace* and the *reduced norm* of $a$ are the elements

$$
\operatorname{Trd}(a)=s_1(a)\qquad\text{and}\qquad\operatorname{Nrd}(a)=s_d(a)
$$

of $K$, also written $\operatorname{Trd}_B(a)$ and $\operatorname{Nrd}_B(a)$. So

$$
\operatorname{Prd}_a=\chi_{\psi(a)},\qquad\operatorname{Trd}(a)=\operatorname{tr}\psi(a),\qquad\operatorname{Nrd}(a)=\det\psi(a)
$$

for every splitting $\psi$ of $B$. We put $s_0(a)=1$. For $B=M_d(K)$ the reduced characteristic polynomial, the reduced trace, and the
reduced norm are the characteristic polynomial, the trace, and the determinant.
:::

:::{prf:example} Quaternion algebras
:label: ex-reduced-norm-quaternion-algebras

Let $K$ be a field of characteristic different from $2$, let $a,b\in K^\times$, and let $B$ be a $K$-algebra with a basis $1,i,j,k$ such
that

$$
i^2=a,\qquad j^2=b,\qquad ij=-ji=k .
$$

Such an algebra exists by {prf:ref}`ex-clifford-algebras-rank-two`. Then $B$ is a central simple algebra of degree $2$, a *quaternion
algebra*. For $x=x_0+x_1i+x_2j+x_3k$ with $x_0,\dots,x_3\in K$ and $\bar x=x_0-x_1i-x_2j-x_3k$ we have

$$
\begin{gathered}
\operatorname{Trd}(x)=2x_0,\qquad\operatorname{Nrd}(x)=x_0^2-ax_1^2-bx_2^2+abx_3^2=x\bar x=\bar xx,\\
\operatorname{Prd}_x=t^2-2x_0t+\operatorname{Nrd}(x).
\end{gathered}
$$

For $K=\mathbb{R}$ and $a=b=-1$ the algebra is $\mathbb{H}$, and $\operatorname{Nrd}(x)=x_0^2+x_1^2+x_2^2+x_3^2$.
:::

:::{prf:proof}
Let $L$ be an extension field of $K$ with an element $\alpha$ such that $\alpha^2=a$. The matrices

$$
I=\begin{pmatrix}\alpha&0\\0&-\alpha\end{pmatrix},\qquad J=\begin{pmatrix}0&b\\1&0\end{pmatrix},\qquad
IJ=\begin{pmatrix}0&\alpha b\\-\alpha&0\end{pmatrix}
$$

satisfy $I^2=a1_2$, $J^2=b1_2$, and $IJ=-JI$. The products of the basis elements $1,i,j,k$ follow from the given relations, for instance
$ik=i^2j=aj$ and $kj=ij^2=bi$. So the $K$-linear map $\psi\colon B\to M_2(L)$ with $1\mapsto1_2$, $i\mapsto I$, $j\mapsto J$, $k\mapsto IJ$
is a homomorphism of $K$-algebras, with

$$
\psi(x)=\begin{pmatrix}x_0+\alpha x_1&b(x_2+\alpha x_3)\\x_2-\alpha x_3&x_0-\alpha x_1\end{pmatrix}.
$$

As $2\alpha b\neq0$ in $L$, the four matrices $1_2$, $I$, $J$, $IJ$ are linearly independent over $L$. So $c\otimes x\mapsto c\,\psi(x)$ is
an isomorphism of $L$-algebras $L\otimes_KB\cong M_2(L)$ ({prf:ref}`prop-tensor-product-of-algebras-isomorphisms`(2) and
{prf:ref}`prop-extension-of-scalars`(1)). Now $B$ is simple: for a two-sided ideal $\mathfrak{A}$ of $B$ the subspace
$L\otimes_K\mathfrak{A}$ is a two-sided ideal of the simple algebra $L\otimes_KB$ ({prf:ref}`prop-matrix-division-ring`(1)), and it has the
dimension $\dim_K\mathfrak{A}$ over $L$, so $\dim_K\mathfrak{A}\in\{0,4\}$. If $Z$ is the centre of $B$, then $L\otimes_KZ$ is in the centre
of $M_2(L)$, which has dimension $1$ over $L$, so $\dim_KZ=1$. So $B$ is a central simple algebra of degree $2$, and $\psi$ is a splitting.
The formulas for the reduced trace, the reduced norm, and the reduced characteristic polynomial follow from

$$
\operatorname{tr}\psi(x)=2x_0,\qquad\det\psi(x)=x_0^2-\alpha^2x_1^2-b(x_2^2-\alpha^2x_3^2)=x_0^2-ax_1^2-bx_2^2+abx_3^2 .
$$

Finally $\psi(\bar x)=\operatorname{tr}(\psi(x))1_2-\psi(x)$ is the adjugate of $\psi(x)$, as one reads off the matrix, so $\psi(x\bar
x)=\psi(\bar xx)=\det\psi(x)1_2$, and $\psi$ is injective. The last statement is {prf:ref}`ex-quaternions`.
:::

(sec-reduced-norm-properties)=
## Properties of the reduced norm

:::{prf:lemma} Newton's identities for matrices
:label: lem-newton-identities

Let $R$ be a commutative ring, let $A\in M_n(R)$ with $n\geq1$, and write $\chi_A=\sum_{k=0}^n(-1)^ks_kt^{n-k}$. Put $s_k=0$ for $k>n$. Then
$s_0=1$, and

$$
k\,s_k=\sum_{i=1}^k(-1)^{i-1}s_{k-i}\operatorname{tr}(A^i)\qquad\text{for every }k\geq1 .
$$
:::

:::{prf:proof}
We have $s_0=1$ by {prf:ref}`prop-characteristic-polynomial`(1). Let $c_k=(-1)^ks_k$. After multiplication by $(-1)^{k}$ the assertion is

$$
k\,c_k+\sum_{i=1}^kc_{k-i}\operatorname{tr}(A^i)=0\qquad(k\geq1).
$$ (eq-newton-identity)

Let $C$ be the adjugate of the matrix $t\,1_n-A$ with entries in $R[t]$. Its entries are, up to sign, determinants of matrices with $n-1$
rows, so they are polynomials of degree at most $n-1$, and $C=\sum_{j=0}^{n-1}t^{n-1-j}C_j$ with $C_j\in M_n(R)$. Compare the coefficients
of $t^{n-j}$ in the equation $(t\,1_n-A)C=\chi_A1_n$ of {prf:ref}`thm-adjugate-inverse`. This gives $C_0=1_n$ and $C_j=AC_{j-1}+c_j1_n$ for
$1\leq j\leq n-1$, so

$$
C_j=\sum_{i=0}^jc_{j-i}A^i\qquad(0\leq j\leq n-1).
$$

The derivative of a determinant is the sum of the $n$ determinants in which one row is replaced by its derivative. In $\det(t\,1_n-A)$ the
derivative of the $i$-th row is the $i$-th unit vector, and the determinant with this row is the $i$-th diagonal entry of $C$. So
$\chi_A'=\operatorname{tr}C$. The coefficient of $t^{n-1-j}$ is $(n-j)c_j$ on the left, so

$$
(n-j)c_j=\operatorname{tr}C_j=n\,c_j+\sum_{i=1}^jc_{j-i}\operatorname{tr}(A^i)\qquad(0\leq j\leq n-1),
$$

and this is {eq}`eq-newton-identity` for $k=j$ with $1\leq k\leq n-1$. Let $k\geq n$. By {prf:ref}`thm-cayley-hamilton` the sum
$\sum_{i=0}^nc_{n-i}A^i$ is $0$. We multiply it by $A^{k-n}$, take the trace, and obtain $\sum_{m=k-n}^kc_{k-m}\operatorname{tr}(A^m)=0$. If
$k=n$, the term with $m=0$ is $n\,c_n$, and this is {eq}`eq-newton-identity`. If $k>n$, then $c_k=0$ and $c_{k-m}=0$ for $m<k-n$, so this is
again {eq}`eq-newton-identity`.
:::

:::{prf:proposition} Properties of the reduced trace and the reduced norm
:label: prop-reduced-norm-properties

Let $B$ be a central simple algebra of degree $d$ over a field $K$, let $a,b\in B$, and let $c\in K$.

1. The reduced trace is a $K$-linear map $B\to K$. We have $\operatorname{Trd}(ab)=\operatorname{Trd}(ba)$ and $\operatorname{Trd}(c)=dc$.
1. We have $\operatorname{Nrd}(ab)=\operatorname{Nrd}(a)\operatorname{Nrd}(b)$, $\operatorname{Nrd}(c)=c^d$, and
   $\operatorname{Nrd}(ca)=c^d\operatorname{Nrd}(a)$. More generally $s_k(ca)=c^ks_k(a)$ for $0\leq k\leq d$.
1. We have $\operatorname{Prd}_a(a)=0$. The element

   $$
     a^{\#}=(-1)^{d-1}\bigl(a^{d-1}-s_1(a)a^{d-2}+\dots+(-1)^{d-1}s_{d-1}(a)\bigr)
   $$

   satisfies $aa^{\#}=a^{\#}a=\operatorname{Nrd}(a)$. So $a$ is invertible in $B$ if and only if $\operatorname{Nrd}(a)\neq0$, and then
   $a^{-1}=\operatorname{Nrd}(a)^{-1}a^{\#}\in K[a]$. The algebra $B$ is a division algebra if and only if $\operatorname{Nrd}(x)\neq0$ for
   all $x\in B$ with $x\neq0$.
1. The $K$-linear maps $\lambda_a\colon y\mapsto ay$ and $\rho_a\colon y\mapsto ya$ of $B$ satisfy
   $\operatorname{tr}\lambda_a=\operatorname{tr}\rho_a=d\operatorname{Trd}(a)$ and $\det\lambda_a=\det\rho_a=\operatorname{Nrd}(a)^d$.
1. We have $\operatorname{Prd}_a(c)=\operatorname{Nrd}(c-a)$ and

   $$
     \operatorname{Nrd}(1+ca)=\sum_{k=0}^dc^ks_k(a).
   $$
1. For $1\leq k\leq d$

   $$
     k\,s_k(a)=\sum_{i=1}^k(-1)^{i-1}s_{k-i}(a)\operatorname{Trd}(a^i).
   $$

   If the characteristic of $K$ is $0$ or greater than $d$, then $\operatorname{Trd}(a^i)=d^{-1}\operatorname{tr}(\lambda_a^{\,i})$, and
   these formulas compute $\operatorname{Prd}_a$ from the traces of $\lambda_a,\lambda_a^{\,2},\dots,\lambda_a^{\,d}$.
:::

:::{prf:proof}
Let $\psi\colon B\to M_d(L)$ be a splitting. It is $K$-linear, multiplicative, and injective
({prf:ref}`lem-scalar-extension-central-simple`(3)), and $\psi(c)=c1_d$.

(1) and (2) follow from the rules for the trace and the determinant of matrices ({prf:ref}`prop-trace-of-a-product`,
{prf:ref}`thm-determinant-product`, and {prf:ref}`prop-determinant-rules`(1)). The sum $s_k(a)$ of the principal $k$-minors of $\psi(a)$ is
multiplied by $c^k$ if $\psi(a)$ is multiplied by $c$ ({prf:ref}`prop-characteristic-polynomial`(1)).

(3) {prf:ref}`thm-cayley-hamilton` for $\psi(a)$ gives $\psi(\operatorname{Prd}_a(a))=\operatorname{Prd}_a(\psi(a))=0$, so
$\operatorname{Prd}_a(a)=0$. This equation says that

$$
a\bigl(a^{d-1}-s_1(a)a^{d-2}+\dots+(-1)^{d-1}s_{d-1}(a)\bigr)=-(-1)^d\operatorname{Nrd}(a),
$$

and $a$ commutes with the second factor. So $aa^{\#}=a^{\#}a=\operatorname{Nrd}(a)$. If $\operatorname{Nrd}(a)\neq0$, then $a$ is invertible
with the stated inverse. If $a$ is invertible, then $\operatorname{Nrd}(a)\operatorname{Nrd}(a^{-1})=\operatorname{Nrd}(1)=1$ by (2), so
$\operatorname{Nrd}(a)\neq0$. The last statement follows, since $B\neq0$.

(4) By {prf:ref}`thm-reduced-characteristic-polynomial`(3) both maps have the characteristic polynomial $\operatorname{Prd}_a^{\,d}$ of
degree $d^2$. Its coefficient of $t^{d^2-1}$ is $-d\operatorname{Trd}(a)$, and its constant term is
$\bigl((-1)^d\operatorname{Nrd}(a)\bigr)^d=(-1)^{d^2}\operatorname{Nrd}(a)^d$. {prf:ref}`prop-characteristic-polynomial`(1) gives the claim.

(5) The value of $\chi_{\psi(a)}=\det(t1_d-\psi(a))$ at $c$ is $\det(c1_d-\psi(a))=\det\psi(c-a)$ by {prf:ref}`prop-determinant-rules`(2).
For $c=0$ the second formula says that $\operatorname{Nrd}(1)=1$. For $c\neq0$ we get from (2) and the first formula

$$
\begin{aligned}
\operatorname{Nrd}(1+ca)&=c^d\operatorname{Nrd}(c^{-1}-(-a))=c^d\operatorname{Prd}_{-a}(c^{-1})\\
&=\sum_{k=0}^d(-1)^kc^ks_k(-a)=\sum_{k=0}^dc^ks_k(a).
\end{aligned}
$$

(6) The first formula is {prf:ref}`lem-newton-identities` for the matrix $\psi(a)$. Since $\lambda_a^{\,i}=\lambda_{a^i}$, item (4) gives
$\operatorname{tr}(\lambda_a^{\,i})=d\operatorname{Trd}(a^i)$. If the characteristic of $K$ is $0$ or greater than $d$, then the integers
$1,\dots,d$ are invertible in $K$, and the formula gives $s_1(a),\dots,s_d(a)$ one after the other.
:::

For example $2\operatorname{Nrd}(a)=\operatorname{Trd}(a)^2-\operatorname{Trd}(a^2)$ if $d=2$.

:::{prf:proposition} Isomorphisms, extension of scalars, and matrices
:label: prop-reduced-norm-functoriality

Let $B$ be a central simple algebra of degree $d$ over a field $K$, and let $a\in B$.

1. Let $B'$ be a central simple algebra over a field $K'$, let $\sigma\colon K\to K'$ be an isomorphism of fields, and let $f\colon B\to B'$
   be a bijective additive map with $f(c)=\sigma(c)$ for all $c\in K$. Suppose that either $f(xy)=f(x)f(y)$ for all $x,y\in B$ or
   $f(xy)=f(y)f(x)$ for all $x,y\in B$. Then $B'$ has the degree $d$, and $\operatorname{Prd}_{f(a)}$ arises from $\operatorname{Prd}_a$ by
   application of $\sigma$ to the coefficients. In particular

   $$
     \operatorname{Trd}(f(a))=\sigma(\operatorname{Trd}(a))\qquad\text{and}\qquad\operatorname{Nrd}(f(a))=\sigma(\operatorname{Nrd}(a)).
   $$
1. Let $K'$ be an extension field of $K$. The element $1\otimes a$ of the central simple algebra $K'\otimes_KB$ over $K'$ has the reduced
   characteristic polynomial $\operatorname{Prd}_a$.
1. Let $B=M_r(C)$ with $r\geq1$ and a central simple algebra $C$ over $K$, and let $a=(a_{ij})$ with $a_{ij}\in C$. Then
   $\operatorname{Trd}_B(a)=\sum_{i=1}^r\operatorname{Trd}_C(a_{ii})$. If $a_{ij}=0$ for all $i>j$, then
   $\operatorname{Prd}_{B,a}=\prod_{i=1}^r\operatorname{Prd}_{C,a_{ii}}$ and
   $\operatorname{Nrd}_B(a)=\prod_{i=1}^r\operatorname{Nrd}_C(a_{ii})$.
:::

:::{prf:proof}
(1) In both cases $f(cx)=\sigma(c)f(x)$ for $c\in K$ and $x\in B$, because $c$ and $\sigma(c)$ are central. So $f$ takes a basis of $B$ over
$K$ to a basis of $B'$ over $K'$, and both algebras have the same dimension. Let $\psi'\colon B'\to M_d(L)$ be a splitting. Through the
homomorphism $K\to K'\subseteq L$ given by $\sigma$ the field $L$ is an extension field of $K$. Then $x\mapsto\psi'(f(x))$ in the first
case, and $x\mapsto\psi'(f(x))^{\mathsf T}$ in the second case, is a homomorphism of $K$-algebras $\psi\colon B\to M_d(L)$, so it is a
splitting of $B$. The image of $\operatorname{Prd}_a$ in $L[t]$, which is taken with $\sigma$, is $\chi_{\psi(a)}$, and this is
$\chi_{\psi'(f(a))}=\operatorname{Prd}_{f(a)}$, since a matrix and its transpose have the same characteristic polynomial
({prf:ref}`prop-characteristic-polynomial`(2)).

(2) The algebra $K'\otimes_KB$ is central simple of degree $d$ over $K'$ by {prf:ref}`lem-scalar-extension-central-simple`(1). Let
$\psi'\colon K'\otimes_KB\to M_d(L)$ be a splitting of it. Then $\psi(x)=\psi'(1\otimes x)$ defines a splitting $\psi$ of $B$ over $L$, and
both reduced characteristic polynomials are equal to $\chi_{\psi(a)}$.

(3) Let $C$ have degree $e$, so that $d=re$, and let $\psi\colon C\to M_e(L)$ be a splitting. The application of $\psi$ to each entry gives
a homomorphism of $K$-algebras $M_r(C)\to M_r(M_e(L))=M_{re}(L)$ into matrices that are divided into blocks. This is a splitting of $B$. The
trace is the sum of the traces of the diagonal blocks, and in the second case {prf:ref}`prop-characteristic-polynomial`(3) gives the
product.
:::

By item (1) with $K'=K$ and $\sigma=\mathrm{id}$, the reduced characteristic polynomial is invariant under isomorphisms and
anti-isomorphisms of $K$-algebras. In particular $\operatorname{Prd}_{uau^{-1}}=\operatorname{Prd}_a$ for $u\in B^\times$. An isomorphism of
rings $f\colon B\to B'$ between central simple algebras over $K$ and $K'$ maps the centre $K$ onto the centre $K'$, so item (1) applies to
it with the restriction $\sigma$ of $f$ to $K$.

:::{prf:proposition} Subfields
:label: prop-reduced-norm-subfields

Let $B$ be a central simple algebra of degree $d$ over a field $K$, and let $E$ be a subfield of $B$ that contains $K$, with $m=[E:K]$. Then
$m$ divides $d$, and for all $a\in E$

$$
\operatorname{Prd}_a=\chi_{E/K,a}^{\,d/m},\qquad\operatorname{Trd}(a)=\frac dm\operatorname{Tr}_{E/K}(a),\qquad
\operatorname{Nrd}(a)=\operatorname{N}_{E/K}(a)^{d/m}.
$$
:::

:::{prf:proof}
The opposite algebra $B^{\mathrm{op}}$ is a central simple algebra over $K$ as well, with the same two-sided ideals and the same centre. By
{prf:ref}`lem-scalar-extension-central-simple`(1) the algebra $S=E\otimes_KB^{\mathrm{op}}$ is central simple over $E$ of degree $d$. Let
$S\cong M_n(D)$ with a division algebra $D$ with centre $E$ and of degree $q$, so that $d=nq$. The space $B$ is a module over $S$ by
$(c\otimes y)z=czy$ for $c\in E$ and $y,z\in B$, since multiplications from the left and from the right commute. Every module over $M_n(D)$
is a direct sum of copies of the simple module $D^n$ ({prf:ref}`thm-semisimple-ring`, {prf:ref}`thm-simple-artinian`,
{prf:ref}`prop-semisimple-module`, and {prf:ref}`prop-matrix-division-ring`(2)), and $\dim_ED^n=nq^2=dq$. As a vector space over $E$, with
the multiplication from the left, $B$ has the dimension $d^2/m$. So there is an integer $u\geq1$ with $d^2/m=udq$, and $d=muq$. Therefore
$m$ divides $d$.

For $a\in E$ choose a basis of $B$ over $E$. It decomposes $B$ into $d^2/m$ subspaces, each of which is stable under $\lambda_a$ and
isomorphic to $E$ with the multiplication by $a$. So $\lambda_a$ has the characteristic polynomial

$$
\chi_{E/K,a}^{\,d^2/m}=\bigl(\chi_{E/K,a}^{\,d/m}\bigr)^d
$$

over $K$ ({prf:ref}`prop-characteristic-polynomial`(3)), and {prf:ref}`thm-reduced-characteristic-polynomial`(3) gives the first formula.
The other two are obtained from the coefficients of $t^{d-1}$ and of $t^0$, by {prf:ref}`prop-characteristic-polynomial`(1).
:::

:::{prf:example} Cyclic algebras
:label: ex-reduced-norm-cyclic-algebras

Let $E/K$ be a cyclic Galois extension of degree $s$ whose Galois group is generated by $\sigma$, let $c\in K^\times$, and let
$B=(E/K,\sigma,c)$ be the cyclic algebra of {prf:ref}`ex-cyclic-algebras`, with the element $x$ such that $x^s=c$ and $xb=\sigma(b)x$ for
$b\in E$. It has the degree $s$. Then $\operatorname{Nrd}(b)=\operatorname{N}_{E/K}(b)$ for $b\in E$, and

$$
\operatorname{Prd}_x=t^s-c,\qquad\operatorname{Nrd}(x)=(-1)^{s-1}c .
$$
:::

:::{prf:proof}
The dimension of $B$ is $s^2$, and $[E:K]=s$, so the first formula is {prf:ref}`prop-reduced-norm-subfields`. The elements
$1,x,\dots,x^{s-1}$ are linearly independent over $K$, so no nonzero polynomial in $K[t]$ of degree less than $s$ has the zero $x$. The
monic polynomials $t^s-c$ and $\operatorname{Prd}_x$ of degree $s$ have the zero $x$ ({prf:ref}`prop-reduced-norm-properties`(3)), so their
difference is $0$. The constant term $(-1)^s\operatorname{Nrd}(x)=-c$ gives the last formula.
:::

:::{prf:definition} Elements of reduced norm one
:label: def-reduced-norm-one-group

Let $B$ be a central simple algebra over a field $K$. By {prf:ref}`prop-reduced-norm-properties` the reduced norm is a homomorphism of
groups $B^\times\to K^\times$. Its kernel

$$
\operatorname{SL}_1(B)=\{x\in B:\operatorname{Nrd}(x)=1\}
$$

is the *group of the elements of reduced norm $1$*. It is a normal subgroup of $B^\times$. For $B=M_d(K)$ it is the group
$\operatorname{SL}_d(K)$.
:::

(sec-reduced-norm-modules)=
## Determinants on modules

:::{prf:lemma} Determinant and trace over a subfield
:label: lem-determinant-restriction-of-scalars

Let $K$ be a field, let $F$ be a subfield of $K$ with $[K:F]<\infty$, let $V$ be a vector space of finite dimension over $K$, and let
$f\colon V\to V$ be $K$-linear. Let $\det_Kf$ and $\operatorname{tr}_Kf$ be the determinant and the trace of $f$, and let $\det_Ff$ and
$\operatorname{tr}_Ff$ be those of $f$ as an $F$-linear map of the vector space $V$ over $F$. Then

$$
\det\nolimits_Ff=\operatorname{N}_{K/F}(\det\nolimits_Kf)\qquad\text{and}\qquad\operatorname{tr}_Ff=\operatorname{Tr}_{K/F}(\operatorname{tr}_Kf).
$$
:::

:::{prf:proof}
A basis of $V$ over $K$ identifies $V$ with $K^n$ and $f$ with a matrix $A=(a_{ij})\in M_n(K)$. As a vector space over $F$, $K^n$ is the
direct sum of $n$ copies of $K$, and $f$ is given by the blocks $\mu_{a_{ij}}$, where $\mu_a\colon K\to K$ is the multiplication by $a$. So

$$
\operatorname{tr}_Ff=\sum_{i=1}^n\operatorname{tr}\mu_{a_{ii}}=\sum_{i=1}^n\operatorname{Tr}_{K/F}(a_{ii})=\operatorname{Tr}_{K/F}(\operatorname{tr}_Kf).
$$

Both sides of the formula for the determinant are multiplicative in $A$. By {prf:ref}`thm-reduction-by-transvections` it is enough to prove
it for transvections $1_n+cE_{ij}$ with $i\neq j$ and for diagonal matrices. The matrix of blocks of a transvection is triangular, with the
identity in the diagonal blocks, so both sides are $1$. For a diagonal matrix with the diagonal entries $c_1,\dots,c_n$ the left-hand side
is $\prod_i\det\mu_{c_i}=\prod_i\operatorname{N}_{K/F}(c_i)$, and this is $\operatorname{N}_{K/F}(c_1\cdots c_n)$ by
{prf:ref}`prop-trace-norm-rules`(1).
:::

:::{prf:proposition} Determinant of an element on a module
:label: prop-reduced-norm-isogeny

Let $B$ be a central simple algebra of degree $d$ over a field $K$, and let $V$ be a $B$-module of finite dimension $n$ over $K$. For $a\in
B$ let $a_V\colon V\to V$ be the map $v\mapsto av$.

1. The integer $d$ divides $n$. For all $a\in B$ the $K$-linear map $a_V$ satisfies

   $$
     \chi_{a_V}=\operatorname{Prd}_a^{\,n/d},\qquad\operatorname{tr}a_V=\frac nd\operatorname{Trd}(a),\qquad\det
     a_V=\operatorname{Nrd}(a)^{n/d}.
   $$
1. Let $F$ be a subfield of $K$ with $[K:F]<\infty$. For all $a\in B$ the determinant and the trace of $a_V$ as an $F$-linear map are

   $$
     \det\nolimits_F(a_V)=\operatorname{N}_{K/F}(\operatorname{Nrd}(a))^{n/d}\qquad\text{and}\qquad
     \operatorname{tr}_F(a_V)=\frac nd\operatorname{Tr}_{K/F}(\operatorname{Trd}(a)).
   $$
:::

:::{prf:proof}
(1) Let $\psi\colon B\to M_d(L)$ be a splitting. The space $L\otimes_KV$ has the dimension $n$ over $L$, and it is a module over
$L\otimes_KB$, by $(c\otimes b)(c'\otimes v)=cc'\otimes bv$, and so by {prf:ref}`lem-scalar-extension-central-simple`(3) a module over
$M_d(L)$. Every module over $M_d(L)$ is a direct sum of copies of the module $L^d$ of columns ({prf:ref}`thm-semisimple-ring`,
{prf:ref}`thm-simple-artinian`, {prf:ref}`prop-semisimple-module`, and {prf:ref}`prop-matrix-division-ring`(2)). So
$L\otimes_KV\cong(L^d)^m$ with $dm=n$. The element $1\otimes a$ acts on $L\otimes_KV$ as $\mathrm{id}_L\otimes a_V$, which has the same
matrix as $a_V$ with respect to a basis of $V$ over $K$ ({prf:ref}`prop-extension-of-scalars`(1)), and it acts on each summand $L^d$ by the
matrix $\psi(a)$. {prf:ref}`prop-characteristic-polynomial`(3) gives $\chi_{a_V}=\chi_{\psi(a)}^{\,m}$. The other formulas follow from the
coefficients of $t^{n-1}$ and of $t^0$ if $n\geq1$, and all are trivial for $V=0$.

(2) follows from (1) with {prf:ref}`lem-determinant-restriction-of-scalars` and {prf:ref}`prop-trace-norm-rules`(1).
:::

:::{prf:corollary} Endomorphisms of an isotypic module
:label: cor-reduced-norm-endomorphism-ring

Let $F$ be a field, let $R$ be an algebra over $F$, let $S$ be a simple $R$-module of finite dimension over $F$, and let $V=S^m$ with
$m\geq1$. Then $B=\operatorname{End}_R(V)$ is a simple algebra of finite dimension over $F$. Its centre $K$ is a finite extension field of
$F$, and $V$ is a vector space over $K$. The degree of the central simple algebra $B$ over $K$ divides $\dim_KV$, the integer
$c=\dim_KV/\deg B$ does not depend on $m$, and

$$
\det\nolimits_F(b)=\operatorname{N}_{K/F}(\operatorname{Nrd}(b))^c\qquad\text{for all }b\in B .
$$

If $R$ is a simple algebra of finite dimension over $F$, then $K$ is isomorphic to the centre of $R$, over which $R$ is central simple of
degree $c$.
:::

:::{prf:proof}
By {prf:ref}`thm-schur` the ring $E=\operatorname{End}_R(S)$ is a division ring. It has finite dimension over $F$ as a subspace of the space
of the $F$-linear maps of $S$. An endomorphism of $S^m$ is a matrix with entries in $E$, so $B\cong M_m(E)$. This ring is simple by
{prf:ref}`lem-matrix-ideals`, and its centre $K$ consists of the scalar matrices with entries in the centre of $E$, which is a field and a
finite extension of $F$. So $B$ is a central simple algebra over $K$, and $\deg B=m\deg E$. The space $V$ is a $B$-module, so it is a vector
space over $K\subseteq B$, and $\dim_KV=m\dim_KS$. So $\dim_KV/\deg B=\dim_KS/\deg E$, and this number does not depend on $m$. It is an
integer, and the formula holds, by {prf:ref}`prop-reduced-norm-isogeny`.

Let $R$ be a simple algebra of finite dimension over $F$. By {prf:ref}`thm-simple-artinian` we may assume that $R=M_n(D)$ with a division
algebra $D$ of finite dimension over $F$, and then $S\cong D^n$ and $E\cong D^{\mathrm{op}}$ by {prf:ref}`prop-matrix-division-ring`. The
centre $Z$ of $D$ is also the centre of $E$ and of $R$. The centre of $E$ acts on $S=D^n$ by the multiplication with the elements of $Z$.
Let $r=\deg D$ over $Z$. Then $\dim_ZS=nr^2$ and $\deg E=r$, so $c=nr=\deg R$.
:::

:::{prf:definition} Products of central simple algebras
:label: def-reduced-norm-products

Let $K_1,\dots,K_r$ be fields with $r\geq1$, let $B_j$ be a central simple algebra over $K_j$ for $1\leq j\leq r$, and let
$B=B_1\times\dots\times B_r$, whose centre is $Z=K_1\times\dots\times K_r$. The reduced trace and the reduced norm of $a=(a_1,\dots,a_r)\in
B$ are the elements

$$
\operatorname{Trd}(a)=(\operatorname{Trd}(a_1),\dots,\operatorname{Trd}(a_r))\qquad\text{and}\qquad
\operatorname{Nrd}(a)=(\operatorname{Nrd}(a_1),\dots,\operatorname{Nrd}(a_r))
$$

of $Z$. Let $\operatorname{SL}_1(B)=\{a\in B:\operatorname{Nrd}(a)=1\}=\operatorname{SL}_1(B_1)\times\dots\times\operatorname{SL}_1(B_r)$.
:::

The factors of such a product are determined by the ring $B$: every two-sided ideal of $B$ is the product of some of the $B_j$, so the $B_j$
are the minimal nonzero two-sided ideals. By {prf:ref}`prop-reduced-norm-functoriality`(1) the reduced norm is therefore compatible with
isomorphisms of rings also for products.

:::{prf:proposition} Extension of a ground field below the centre
:label: prop-reduced-norm-ground-field

Let $K$ be a finite separable extension of a field $F$, let $B$ be a central simple algebra of degree $d$ over $K$, and let $F'$ be an
extension field of $F$.

1. There are finite separable extension fields $K_1,\dots,K_r$ of $F'$, with $r\geq1$, and homomorphisms of $F$-algebras $\kappa_j\colon
   K\to K_j$ such that the map

   $$
     F'\otimes_FK\to K_1\times\dots\times K_r,\qquad c\otimes x\mapsto(c\,\kappa_1(x),\dots,c\,\kappa_r(x)),
   $$

   is an isomorphism of $F'$-algebras.
1. Let $K_j$ be an extension field of $K$ through $\kappa_j$. The map

   $$
     F'\otimes_FB\to\prod_{j=1}^r(K_j\otimes_KB),\qquad c\otimes b\mapsto(c\otimes b)_j,
   $$

   is an isomorphism of $F'$-algebras. Its factors are central simple algebras of degree $d$ over $K_1,\dots,K_r$.
1. For $a\in B$ the image of $1\otimes a$ under the isomorphism in (2) has the reduced trace $(\kappa_j(\operatorname{Trd}(a)))_j$ and the
   reduced norm $(\kappa_j(\operatorname{Nrd}(a)))_j$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-primitive-element` there is $z\in K$ with $K=F(z)\cong F[t]/(g)$, where $g$ is the minimal polynomial of $z$ over $F$.
It is separable, also as a polynomial over $F'$ ({prf:ref}`prop-separable-polynomials`(4)), so $g=g_1\cdots g_r$ with different monic
irreducible polynomials $g_j\in F'[t]$, which are separable. Let $K_j=F'[t]/(g_j)$. By
{prf:ref}`prop-tensor-products-of-standard-algebras`(1) and (3) and {prf:ref}`thm-chinese-remainder`

$$
F'\otimes_FK\cong F'\otimes_F\bigl(F[t]/(g)\bigr)\cong F'[t]/(g)\cong K_1\times\dots\times K_r .
$$

Let $\kappa_j(x)$ be the $j$-th component of the image of $1\otimes x$. The field $K_j$ is generated over $F'$ by a zero of the separable
polynomial $g_j$, so it is a finite separable extension of $F'$ ({prf:ref}`thm-separable-generation`(1)).

(2) The map $F'\otimes_FB\to(F'\otimes_FK)\otimes_KB$ with $c\otimes b\mapsto(c\otimes1)\otimes b$ is a homomorphism of $F'$-algebras
({prf:ref}`prop-tensor-product-of-algebras-isomorphisms`(2)), and $(c\otimes x)\otimes b\mapsto c\otimes xb$ is the inverse map. With (1)
the target is isomorphic to $(K_1\times\dots\times K_r)\otimes_KB\cong\prod_j(K_j\otimes_KB)$, and $(c\otimes1)\otimes b$ corresponds to
$(c\otimes b)_j$. The factors are central simple of degree $d$ by {prf:ref}`lem-scalar-extension-central-simple`(1).

(3) This is {prf:ref}`prop-reduced-norm-functoriality`(2) for the extensions $\kappa_j\colon K\to K_j$.
:::

For example, let $K$ be a number field, $F=\mathbb{Q}$, and $F'=\mathbb{R}$. In the proof $g$ has real zeros and pairs of complex conjugate
zeros in $\mathbb{C}$. So the fields $K_j$ are copies of $\mathbb{R}$, one for each homomorphism $K\to\mathbb{R}$, and of $\mathbb{C}$, one
for each pair of complex conjugate homomorphisms $K\to\mathbb{C}$ whose values are not all real.

(sec-reduced-trace-form)=
## The trace form

:::{prf:proposition} Trace form of a central simple algebra
:label: prop-reduced-trace-form

Let $B$ be a central simple algebra of degree $d$ over a field $K$.

1. The map $(x,y)\mapsto\operatorname{Trd}(xy)$ is a nondegenerate symmetric bilinear form on the vector space $B$ over $K$. Let
   $b_1,\dots,b_n$ with $n=d^2$ be a basis of $B$ over $K$, let $\psi\colon B\to M_d(L)$ be a splitting, and let $P\in M_n(L)$ be a matrix
   whose $k$-th column consists of the entries of $\psi(b_k)$, in an order that is the same for all $k$. Then

   $$
     \det\bigl(\operatorname{Trd}(b_kb_l)\bigr)_{1\leq k,l\leq n}=(-1)^{d(d-1)/2}\det(P)^2 .
   $$
1. Let $K$ be a finite separable extension of a field $F$. The map $(x,y)\mapsto\operatorname{Tr}_{K/F}(\operatorname{Trd}(xy))$ is a
   nondegenerate symmetric bilinear form on the vector space $B$ over $F$.
1. For $z\in B$ let $\lambda_z\colon B\to B$ be the map $y\mapsto zy$. We have $\operatorname{tr}\lambda_{xy}=d\operatorname{Trd}(xy)$ for
   $x,y\in B$. The bilinear form $(x,y)\mapsto\operatorname{tr}\lambda_{xy}$ on $B$ is nondegenerate if the characteristic of $K$ does not
   divide $d$, and it is $0$ if the characteristic divides $d$.
:::

:::{prf:proof}
(1) The form is bilinear and symmetric by {prf:ref}`prop-reduced-norm-properties`(1). Let $\tau(X,Y)=\operatorname{tr}(XY)$ on $M_d(L)$.
Since $\operatorname{tr}(E_{ij}E_{kl})$ is $1$ if $(k,l)=(j,i)$, and $0$ otherwise, the matrix $G'$ of $\tau$ with respect to the basis of
the $E_{ij}$ is the permutation matrix of the permutation $(i,j)\mapsto(j,i)$. This permutation has $d$ fixed points and $d(d-1)/2$ cycles
of length $2$, so $\det G'=(-1)^{d(d-1)/2}$. The matrices $\psi(b_1),\dots,\psi(b_n)$ are a basis of $M_d(L)$
({prf:ref}`lem-scalar-extension-central-simple`(3)), so $\det P\neq0$. The matrix $G$ of $\tau$ with respect to it has the entries
$\operatorname{tr}\psi(b_kb_l)=\operatorname{Trd}(b_kb_l)$, and $G=P^{\mathsf T}G'P$ by {prf:ref}`prop-gram-matrix`(2). This gives the
formula for $\det G$. So $\det G\neq0$, and the form is nondegenerate by {prf:ref}`thm-nondegenerate-bilinear-forms`.

(2) The form is symmetric and bilinear over $F$, since $\operatorname{Tr}_{K/F}$ is $F$-linear ({prf:ref}`prop-trace-norm-rules`(1)). Let
$x\in B$ with $\operatorname{Tr}_{K/F}(\operatorname{Trd}(xy))=0$ for all $y\in B$. We replace $y$ by $cy$ with $c\in K$ and get
$\operatorname{Tr}_{K/F}(c\operatorname{Trd}(xy))=0$ for all $c\in K$. The trace form of $K/F$ is nondegenerate by
{prf:ref}`thm-trace-form-separable`, so $\operatorname{Trd}(xy)=0$ for all $y\in B$, and $x=0$ by (1).

(3) The formula is {prf:ref}`prop-reduced-norm-properties`(4). The rest follows from (1).
:::

(sec-real-central-simple-algebras)=
## Central simple algebras over the real numbers

A central simple algebra over $\mathbb{R}$ is a vector space of finite dimension over $\mathbb{R}$ and has the topology of this space. The
same holds over $\mathbb{C}$. The signature $(p(Q),q(Q))$ of a real quadratic form $Q$ is as in {prf:ref}`def-quadratic-signature`.

:::{prf:proposition} Real central simple algebras
:label: prop-real-reduced-trace-signature

Let $B$ be a central simple algebra of degree $d$ over $\mathbb{R}$, and let $Q(x)=\operatorname{Trd}(x^2)$ for $x\in B$.

1. Either $B\cong M_d(\mathbb{R})$, or $d$ is even and $B\cong M_{d/2}(\mathbb{H})$, but not both.
1. The quadratic form $Q$ has the signature

   $$
     \begin{aligned}
     &\Bigl(\frac{d(d+1)}2,\frac{d(d-1)}2\Bigr)&&\text{if }B\cong M_d(\mathbb{R}),\\
     &\Bigl(\frac{d(d-1)}2,\frac{d(d+1)}2\Bigr)&&\text{if }B\cong M_{d/2}(\mathbb{H}).
     \end{aligned}
   $$

   So $p(Q)-q(Q)$ is $d$ in the first case and $-d$ in the second case.
1. If $B\cong M_{d/2}(\mathbb{H})$, then $\operatorname{Nrd}(x)\geq0$ for all $x\in B$, and $\operatorname{Nrd}(B^\times)$ is the group of
   the positive real numbers. If $B\cong M_d(\mathbb{R})$, then $\operatorname{Nrd}(B^\times)=\mathbb{R}^\times$.
1. The group $\operatorname{SL}_1(B)$ is compact if and only if $B\cong\mathbb{R}$ or $B\cong\mathbb{H}$. If $C$ is a central simple algebra
   over $\mathbb{C}$, then $\operatorname{SL}_1(C)$ is compact if and only if $C\cong\mathbb{C}$.
:::

:::{prf:proof}
(1) We have $B\cong M_m(D)$ with a division algebra $D$ of finite dimension whose centre is $\mathbb{R}$. Every element of $D$ is algebraic
over $\mathbb{R}$, so $D$ is isomorphic to $\mathbb{R}$, $\mathbb{C}$, or $\mathbb{H}$ by {prf:ref}`thm-frobenius`, and $\mathbb{C}$ is not
possible because its centre is not $\mathbb{R}$. As $\dim_{\mathbb{R}}\mathbb{H}=4$, the degree of $M_m(\mathbb{H})$ is $2m$. The two cases
exclude each other by (2), since $d\neq-d$ and $Q$ is determined by $B$ up to isometry ({prf:ref}`prop-reduced-norm-functoriality`(1)).

(2) The polar form of $Q$ is $(x,y)\mapsto\operatorname{Trd}(xy)+\operatorname{Trd}(yx)=2\operatorname{Trd}(xy)$
({prf:ref}`prop-quadratic-and-bilinear-forms`(1)). In both cases we give an orthogonal basis of $B$ for the symmetric bilinear form
$(x,y)\mapsto\operatorname{Trd}(xy)$, which is then an orthogonal basis for $Q$, and count the signs of the values of $Q$
({prf:ref}`thm-sylvester-law-of-inertia`).

Let $B=M_d(\mathbb{R})$, so that $\operatorname{Trd}=\operatorname{tr}$. The elements $E_{ii}$, and $E_{ij}+E_{ji}$ and $E_{ij}-E_{ji}$ for
$i<j$, are an orthogonal basis, with the values $1$, $2$, and $-2$ of $Q$. So $p(Q)=d+d(d-1)/2$ and $q(Q)=d(d-1)/2$.

Let $B=M_m(\mathbb{H})$ with $d=2m$. By {prf:ref}`prop-reduced-norm-functoriality`(3) and {prf:ref}`ex-reduced-norm-quaternion-algebras` the
reduced trace of $(x_{ij})$ is $\sum_i2\operatorname{Re}(x_{ii})$, where $\operatorname{Re}(x_0+x_1i+x_2j+x_3k)=x_0$. Let $e$ and $f$ be
elements of the basis $1,i,j,k$ of $\mathbb{H}$, and let $\bar e$ be the conjugate of $e$. Then $\operatorname{Re}(ef)=0$ for $e\neq f$,
$\operatorname{Re}(e^2)$ is $1$ for $e=1$ and $-1$ for $e\neq1$, and $\operatorname{Re}(e\bar f)=\operatorname{Re}(\bar ef)$ is $1$ for
$e=f$ and $0$ for $e\neq f$. Consider the elements $eE_{hh}$ for $1\leq h\leq m$, and the elements
$u_{e,\varepsilon}=eE_{hl}+\varepsilon\bar eE_{lh}$ for $h<l$ and $\varepsilon\in\{1,-1\}$. They are $4m+8m(m-1)/2=4m^2$ elements, and they
span $B$ over $\mathbb{R}$, so they are a basis. Elements that belong to different places $\{h,l\}$ are orthogonal, because their products
have no entries on the diagonal or, for two elements $eE_{hh}$ and $fE_{ll}$ with $h\neq l$, are $0$. For the same places

$$
\begin{aligned}
\operatorname{Trd}(eE_{hh}\cdot fE_{hh})&=2\operatorname{Re}(ef),\\
\operatorname{Trd}(u_{e,\varepsilon}u_{f,\varepsilon'})&=2\operatorname{Re}(\varepsilon'e\bar f+\varepsilon\bar ef)
=2(\varepsilon+\varepsilon')\operatorname{Re}(e\bar f).
\end{aligned}
$$

So the basis is orthogonal, with $Q(eE_{hh})=2$ for $e=1$, $Q(eE_{hh})=-2$ for $e\neq1$, and $Q(u_{e,\varepsilon})=4\varepsilon$. Hence

$$
\begin{aligned}
p(Q)&=m+4\cdot\frac{m(m-1)}2=m(2m-1)=\frac{d(d-1)}2,\\
q(Q)&=3m+4\cdot\frac{m(m-1)}2=m(2m+1)=\frac{d(d+1)}2 .
\end{aligned}
$$

(3) Let $B=M_m(\mathbb{H})$ with $d=2m$, let $x\in B$, and let $V=\mathbb{H}^m$ be the $B$-module of columns. It has the dimension $4m=2d$
over $\mathbb{R}$, so the map $x_V$ has the characteristic polynomial $\operatorname{Prd}_x^{\,2}$ by
{prf:ref}`prop-reduced-norm-isogeny`(1). Let $\lambda\in\mathbb{R}$. By {prf:ref}`prop-generalised-eigenspaces`(3) the multiplicity of
$\lambda$ as a zero of $\operatorname{Prd}_x^{\,2}$ is the real dimension of $\ker(x_V-\lambda)^{4m}$. The map $x_V-\lambda$ commutes with
the multiplication by elements of $\mathbb{H}$ from the right, so this kernel is a right vector space over $\mathbb{H}$, and its real
dimension is divisible by $4$. Therefore every real zero of $\operatorname{Prd}_x$ has an even multiplicity. A monic real polynomial with
this property is a product of factors $(t-\lambda)^2$ with $\lambda\in\mathbb{R}$ and $(t-z)(t-\bar z)$ with
$z\in\mathbb{C}\setminus\mathbb{R}$, so it has no negative values on $\mathbb{R}$. As $d$ is even,
$\operatorname{Nrd}(x)=\operatorname{Prd}_x(0)\geq0$. For $c>0$ the diagonal matrix with the entries $\sqrt c,1,\dots,1$ has the reduced
norm $c$, by {prf:ref}`prop-reduced-norm-functoriality`(3) and {prf:ref}`ex-reduced-norm-quaternion-algebras`. With
{prf:ref}`prop-reduced-norm-properties`(3) this gives the first statement. In $M_d(\mathbb{R})$ the diagonal matrix with the entries
$c,1,\dots,1$ has the determinant $c$ for every $c\in\mathbb{R}^\times$.

(4) By {prf:ref}`thm-reduced-characteristic-polynomial`(2) the reduced norm is a polynomial function of the coordinates, so
$\operatorname{SL}_1(B)$ is a closed subset of $B$, and it is compact if and only if it is bounded ({prf:ref}`thm-heine-borel`(3)). If
$B=\mathbb{R}$, then $\operatorname{SL}_1(B)=\{1\}$. If $B=\mathbb{H}$, it is the set of the quaternions with $x_0^2+x_1^2+x_2^2+x_3^2=1$,
which is bounded. In the other cases $B=M_n(D)$ with $n\geq2$ and $D\in\{\mathbb{R},\mathbb{H}\}$. The diagonal matrices with the entries
$s,s^{-1},1,\dots,1$ for $s>0$ have the reduced norm $1$ by {prf:ref}`prop-reduced-norm-functoriality`(3) and
{prf:ref}`prop-reduced-norm-properties`(2), and they are not bounded. Over $\mathbb{C}$ we have $C\cong M_n(\mathbb{C})$ by
{prf:ref}`lem-scalar-extension-central-simple`(2). If $n=1$, then $\operatorname{SL}_1(C)=\{1\}$, and if $n\geq2$, the same diagonal
matrices show that $\operatorname{SL}_1(C)$ is not bounded.
:::

The next statements determine the signature from the signs of the coefficients of a characteristic polynomial, without the computation of
its zeros.

:::{prf:definition} Sign changes
:label: def-sign-changes

Let $f=c_nt^n+\dots+c_1t+c_0\in\mathbb{R}[t]$ with $f\neq0$. The *number of sign changes* $V(f)$ of $f$ is the number of pairs $i<l$ of
indices such that $c_ic_l<0$ and $c_h=0$ for all $h$ with $i<h<l$.
:::

So $V(f)$ is found if one leaves out the zeros in the sequence $c_0,\dots,c_n$ and counts the neighbours with different signs.

:::{prf:theorem} Descartes' rule of signs
:label: thm-descartes-rule-of-signs

Let $f\in\mathbb{R}[t]$ with $f\neq0$, and let $z(f)$ be the number of positive real zeros of $f$, counted with their multiplicities. Then
$z(f)\leq V(f)$, and $V(f)-z(f)$ is even.
:::

:::{prf:proof}
*The parity.* The number $V(f)$ is even if and only if the lowest and the highest nonzero coefficients of $f$ have the same sign. Write
$f=t^e(t-\alpha_1)\cdots(t-\alpha_z)g$, where $z=z(f)$, the numbers $\alpha_1,\dots,\alpha_z$ are the positive zeros, and $g(0)\neq0$. Then
$g$ is the product of its leading coefficient $c$ with factors $t+\beta$ with $\beta>0$ and factors $(t-w)(t-\bar
w)=t^2-2\operatorname{Re}(w)t+|w|^2$ with $w\in\mathbb{C}\setminus\mathbb{R}$. So $g(0)$ has the sign of $c$. The highest coefficient of $f$
is $c$, and the lowest nonzero coefficient is $(-1)^z\alpha_1\cdots\alpha_zg(0)$. So they have the same sign if and only if $z$ is even.

*The inequality.* We show that $V((t-\alpha)g)\geq V(g)+1$ for $\alpha>0$ and every polynomial $g\neq0$ in $\mathbb{R}[t]$. By induction on
$z(f)$ this gives $z(f)\leq V(f)$: the case $z(f)=0$ is trivial, and if $f=(t-\alpha)g$ with $\alpha>0$, then $z(f)=z(g)+1\leq V(g)+1\leq
V(f)$.

Let $g=\sum_{i=0}^ng_it^i$ with $g_n\neq0$, and put $g_i=0$ for $i<0$ and for $i>n$. Since $V(-g)=V(g)$, we may assume that $g_n>0$. Let
$v=V(g)$. Let $i_0=n$, and for $1\leq l\leq v$ let $i_l$ be the largest index $i<i_{l-1}$ for which $g_i$ and $g_{i_{l-1}}$ have opposite
signs. These indices exist, since the sign changes exactly $v$ times, and

$$
(-1)^lg_{i_l}>0\quad(0\leq l\leq v),\qquad(-1)^{l-1}g_i\geq0\quad(1\leq l\leq v,\ i_l<i\leq i_{l-1}).
$$ (eq-descartes-signs)

The coefficients $h_i=g_{i-1}-\alpha g_i$ of $h=(t-\alpha)g$ satisfy

$$
(-1)^lh_{i_l+1}=(-1)^lg_{i_l}+\alpha(-1)^{l-1}g_{i_l+1}>0\qquad(0\leq l\leq v),
$$

for $l=0$ because $g_{n+1}=0$, and for $l\geq1$ by {eq}`eq-descartes-signs`, since $i_l<i_l+1\leq i_{l-1}$. Let $e$ be the least index with
$g_e\neq0$. The sign does not change below $i_v$, so $e\leq i_v$ and $(-1)^vg_e>0$, and $h_e=g_{e-1}-\alpha g_e=-\alpha g_e$ gives
$(-1)^{v+1}h_e>0$. So the coefficients of $h$ with the indices

$$
i_0+1>i_1+1>\dots>i_v+1>e
$$

are not $0$ and have alternating signs. Therefore $V(h)\geq v+1$.
:::

:::{prf:lemma} Polynomials with real zeros
:label: lem-real-rooted-sign-changes

Let $f\in\mathbb{R}[t]$ be a polynomial of degree $n$ with $f(0)\neq0$ that is a product of linear factors over $\mathbb{R}$. Then $V(f)$ is
the number of positive zeros of $f$, and $V(f(-t))$ is the number of negative zeros, both counted with their multiplicities. In particular
$V(f)+V(f(-t))=n$.
:::

:::{prf:proof}
First $V(f)+V(f(-t))\leq n$. Let $0=i_0<i_1<\dots<i_r=n$ be the indices of the nonzero coefficients of $f$. The coefficient of $t^i$ in
$f(-t)$ is $(-1)^i$ times that of $f$. If $i_l-i_{l-1}$ is odd, then exactly one of the polynomials $f$ and $f(-t)$ has a change of sign
between the indices $i_{l-1}$ and $i_l$. If $i_l-i_{l-1}$ is even, then it is at least $2$, and either both polynomials or none of them have
a change there. In each case the number of these changes is at most $i_l-i_{l-1}$, and the sum of these differences is $n$.

Let $z_+$ and $z_-$ be the numbers of positive and of negative zeros of $f$. As $f(0)\neq0$ and $f$ is a product of $n$ linear factors,
$z_++z_-=n$. {prf:ref}`thm-descartes-rule-of-signs` gives $z_+\leq V(f)$, and $z_-\leq V(f(-t))$ because the negative zeros of $f$ are the
negatives of the positive zeros of $f(-t)$. So

$$
n=z_++z_-\leq V(f)+V(f(-t))\leq n,
$$

and both inequalities are equalities.
:::

:::{prf:corollary} Test for splitting at a real embedding
:label: cor-real-splitting-test

Let $B$ be a central simple algebra of degree $d$ over a field $K$, and let $\sigma\colon K\to\mathbb{R}$ be a homomorphism of fields. Let
$\mathbb{R}\otimes_{\sigma}B$ be the extension of scalars of $B$ through $\sigma$. Let $b_1,\dots,b_n$ be a basis of $B$ over $K$, where
$n=d^2$, let $G=(\operatorname{Trd}(b_kb_l))_{k,l}\in M_n(K)$, and let $f\in\mathbb{R}[t]$ arise from the characteristic polynomial
$\chi_G\in K[t]$ by application of $\sigma$ to the coefficients. Then

$$
V(f)=\begin{cases}d(d+1)/2&\text{if }\mathbb{R}\otimes_\sigma B\cong M_d(\mathbb{R}),\\
d(d-1)/2&\text{if }d\text{ is even and }\mathbb{R}\otimes_\sigma B\cong M_{d/2}(\mathbb{H}),\end{cases}
$$

and one of the two cases holds. So $\mathbb{R}$ is a splitting field of $B$ through $\sigma$ if and only if $V(f)=d(d+1)/2$.
:::

:::{prf:proof}
The algebra $B_\sigma=\mathbb{R}\otimes_\sigma B$ is central simple of degree $d$ over $\mathbb{R}$ by
{prf:ref}`lem-scalar-extension-central-simple`(1), and one of the two cases holds by {prf:ref}`prop-real-reduced-trace-signature`(1). The
elements $1\otimes b_k$ are a basis of $B_\sigma$, and by {prf:ref}`prop-reduced-norm-functoriality`(2) the matrix of the bilinear form
$(x,y)\mapsto\operatorname{Trd}(xy)$ of $B_\sigma$ with respect to it is the matrix $\sigma(G)$ with the entries
$\sigma(\operatorname{Trd}(b_kb_l))$. So $f=\chi_{\sigma(G)}$ by {prf:ref}`prop-characteristic-polynomial`(2). Let
$Q(x)=\operatorname{Trd}(x^2)$ on $B_\sigma$. The symmetric bilinear form that belongs to $Q$ is $(x,y)\mapsto\operatorname{Trd}(xy)$
({prf:ref}`prop-quadratic-and-bilinear-forms`(3)). By {prf:ref}`thm-classification-of-quadratic-forms`(3) the sum of the dimensions of the
eigenspaces of $\sigma(G)$ for the positive eigenvalues is $p(Q)$, and for the negative ones it is $q(Q)$. The form is nondegenerate by
{prf:ref}`prop-reduced-trace-form`(1), so $\det\sigma(G)\neq0$ and $p(Q)+q(Q)=n$ ({prf:ref}`thm-nondegenerate-bilinear-forms` and
{prf:ref}`thm-sylvester-law-of-inertia`). The multiplicity of a zero $\lambda$ of $f$ is at least the dimension of the eigenspace for
$\lambda$ ({prf:ref}`prop-generalised-eigenspaces`), and $f$ has the degree $n$. So $f$ is a product of linear factors over $\mathbb{R}$, it
has exactly $p(Q)$ positive zeros with multiplicities, and $f(0)\neq0$. By {prf:ref}`lem-real-rooted-sign-changes` $V(f)=p(Q)$, and
{prf:ref}`prop-real-reduced-trace-signature`(2) gives the two values. They are different, since $d\geq1$.
:::

:::{prf:example} A quaternion algebra over a real quadratic field
:label: ex-real-splitting-test

Let $K=\mathbb{Q}(w)$ with $w^2=2$, and let $B$ be the quaternion algebra over $K$ with $i^2=-1$, $j^2=-w$, and $ij=-ji=k$. The matrix $G$
of the form $(x,y)\mapsto\operatorname{Trd}(xy)$ with respect to $1,i,j,k$ is diagonal with the entries $2,-2,-2w,-2w$, and

$$
\chi_G=(t^2-4)(t+2w)^2=t^4+4w\,t^3+4t^2-16w\,t-32 .
$$

For the embedding $K\to\mathbb{R}$ with $w\mapsto\sqrt2$ the signs of the coefficients are $+,+,+,-,-$, with one change, and the algebra
becomes $\mathbb{H}$. For the embedding with $w\mapsto-\sqrt2$ they are $+,-,+,+,-$, with three changes, and the algebra becomes
$M_2(\mathbb{R})$.
:::

:::{prf:proof}
We have $\operatorname{Trd}(x)=2x_0$ by {prf:ref}`ex-reduced-norm-quaternion-algebras`, the products of two different elements of the basis
$1,i,j,k$ are multiples of $i$, $j$, or $k$, and $k^2=ijij=-i^2j^2=-w$. This gives $G$. Further $(t^2-4)(t^2+4wt+8)=t^4+4wt^3+4t^2-16wt-32$,
since $w^2=2$. {prf:ref}`cor-real-splitting-test` with $d=2$ says that the algebra becomes $\mathbb{H}$ if there is one change, and
$M_2(\mathbb{R})$ if there are three.
:::

% history

According to the book of Basu, Pollack, and Roy, the counting of the real zeros of polynomials began with the rule of signs of Descartes,
which Budan and Fourier generalised (Section 2.6, p. 72 of {cite}`BasuPollackRoy2003`). The form with multiplicities and parity in
{prf:ref}`thm-descartes-rule-of-signs`, the equality for polynomials with only real zeros in {prf:ref}`lem-real-rooted-sign-changes`, and
the computation of the signature of a quadratic form from the characteristic polynomial are in that book (Theorem 2.34, p. 37, Remark 2.42,
p. 41, and Proposition 8.40, p. 262 of {cite}`BasuPollackRoy2003`). {prf:ref}`lem-newton-identities` is a form for matrices of Newton's
formulas between symmetric functions and power sums, which the book of Macdonald attributes to Newton (pp. 23–24 of {cite}`Macdonald1995`).

Hasse studies the valuation and the norm in a division algebra over a $p$-adic field
(p. 500, note 10, and Sätze 7, 10–13, 22 and 31, pp. 500–511 of {cite}`Hasse1931`).
According to Roquette he extended the valuation $v$ of the
centre to a division algebra of dimension $n^2$ by the formula $\tfrac1nv(\operatorname{Nrd}(x))$, just as Hensel had done for commutative
extensions with the usual norm, and he used this extension to find the structure of these algebras (Section 6.1 of {cite}`Roquette2005`).

The group $\operatorname{SL}_1(B)$ contains all commutators of $B^\times$, and it was asked whether they generate it. Pierce reports in the
notes to his chapter on the reduced norm that Wang connected the reduced norm with the noncommutative determinant of Dieudonné and proved
that the answer is positive over number fields, that the general question was called the Tannaka–Artin problem, and that Platonov showed in
1975 that the answer is negative for some central simple algebras (pp. 312–313 of {cite}`Pierce1982`).

In the books of Reiner and of Pierce Galois theory is used to prove that the reduced characteristic polynomial has coefficients in the
ground field, for a splitting over a finite Galois extension, and two splittings are compared by means of the theorem of Skolem and Noether
(Theorem 9.3, pp. 113–114 of {cite}`Reiner2003`), (Section 16.1, pp. 295–296 of {cite}`Pierce1982`). The method of the generic element,
which is used here in the proof of {prf:ref}`thm-reduced-characteristic-polynomial`, is in the book of Voight, where the reduced
characteristic polynomial of a semisimple algebra is defined by it (Section 7.8 of {cite}`Voight2021`). According to the book of Knus,
Merkurjev, Rost, and Tignol, this polynomial of a generic element is classical for associative algebras, and Jacobson extended it to a class
of nonassociative algebras, the strictly power-associative ones (Section 32, pp. 449–450, and p. 508 of
{cite}`KnusMerkurjevRostTignol1998`). That book is also the source used here for splitting fields, for endomorphism algebras of modules, and
for the trace form (Section 1, pp. 3–6 of {cite}`KnusMerkurjevRostTignol1998`). The other properties of the reduced trace and the reduced
norm are in the books of Reiner (Section 9 of {cite}`Reiner2003`) and Pierce (Sections 16.1–16.3 of {cite}`Pierce1982`).

The signature of the trace form in {prf:ref}`prop-real-reduced-trace-signature`, the statement about compactness there, the test of
{prf:ref}`cor-real-splitting-test`, and the formula for the determinant in {prf:ref}`cor-reduced-norm-endomorphism-ring` for rational
representations of finite groups are used by Lupini in a preprint on epimorphisms onto virtually abelian groups, which has not been
refereed. They serve there to bound the size of certificates for the isomorphism of lattices over a finite group, and to verify them in
polynomial time (proof of Theorem 11.4, pp. 42–48 of {cite}`LupiniEpimorphism2026`). The preprint gives these facts with short arguments,
and they are proved here in full.

% formalisation-note

In Lean, Tau Ceti has the reduced trace of a central simple algebra in `TauCeti/Algebra/CentralSimple/ReducedTrace.lean`, with the
independence of the splitting, the nondegeneracy of the trace form, the comparison with the trace of the left multiplication, and the
compatibility with isomorphisms and extensions of scalars, and in `TauCeti/RingTheory/Semisimple/Trace/Reduced.lean` the reduced trace of a
semisimple algebra over a field of characteristic $0$, with values in that field. The files `Degree.lean`, `Splitting.lean`,
`BaseChange.lean`, `FiniteSeparable.lean`, and `Real.lean` in the folder of the first file contain degrees, splitting fields, extension of
scalars, finite separable splitting fields, and the central division algebras over the real numbers, and
`TauCeti/Algebra/Quaternion/NormForm.lean` has the reduced norm of a quaternion algebra as a quadratic form. Mathlib has Newton's identities
for symmetric polynomials in `Mathlib/RingTheory/MvPolynomial/Symmetric/NewtonIdentities.lean` by Michael Lee, the inequality in Descartes'
rule of signs in `Mathlib/Algebra/Polynomial/RuleOfSigns.lean` by Alex Meiburg, and the determinant of a linear map over a smaller ring in
`Mathlib/RingTheory/Norm/Transitivity.lean` by Junyan Xu; the corresponding formula for the trace is in
`TauCeti/LinearAlgebra/Trace/RestrictScalars.lean`. A reduced characteristic polynomial and a reduced norm for all central simple algebras,
the determinant of an element on a module, the signature of the trace form over the real numbers, and the equality in Descartes' rule for
polynomials with real zeros were not found in these libraries.
