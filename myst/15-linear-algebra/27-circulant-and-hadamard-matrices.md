(sec-circulant-and-hadamard-matrices)=
# Circulant matrices and Hadamard matrices

A circulant matrix is a square matrix in which every row is the row above it, moved cyclically by one place to the right, and a Hadamard
matrix is a square matrix with entries $1$ and $-1$ whose rows are orthogonal to each other. For example,

$$
\begin{pmatrix}-1&1&1&1\\1&-1&1&1\\1&1&-1&1\\1&1&1&-1\end{pmatrix}
$$

has both properties. The circulant matrices of order $n$ are the polynomials in one matrix, the cyclic shift. So over the complex numbers a
single matrix diagonalises all of them, the matrix with the entries $e^{2\pi ijk/n}$. Its entries have the absolute value $1$ and its rows
are orthogonal: it is a Hadamard matrix with complex entries. Among all complex matrices of a given order with entries of absolute value at
most $1$, the complex Hadamard matrices are those whose determinant has the largest absolute value.

This page contains circulant matrices and the more general group matrices ({prf:ref}`def-circulant-matrix`) and their algebra
({prf:ref}`prop-properties-of-circulant-matrices`); the eigenvalues, the determinant, and the rank of a circulant matrix over any
field, and the exact condition for it to be diagonalisable over some extension of the field
({prf:ref}`thm-eigenvalues-of-circulant-matrices`), with an example ({prf:ref}`ex-circulant-matrices-of-order-three`); Hadamard
matrices over a ring with an involution ({prf:ref}`def-hadamard-matrix`), the operations on them
({prf:ref}`prop-operations-on-hadamard-matrices`), their determinant ({prf:ref}`thm-determinant-of-hadamard-matrices`), and
restrictions for their orders ({prf:ref}`thm-orders-of-hadamard-matrices`); and two constructions, from the characters of a finite
abelian group ({prf:ref}`prop-fourier-matrices-of-finite-abelian-groups`) and from the squares in a finite field
({prf:ref}`thm-paley-construction-of-hadamard-matrices`).

**Conventions.** On this page $S$ is a ring with unit element, commutative or not, which may be zero, and $K$ is a field. Matrices
with arbitrary finite sets of indices are written as on the page Kronecker products and Hadamard products of matrices
([](#sec-kronecker-products)): $M_{I,J}(S)$ is the set of the $I\times J$ matrices over $S$, $M_I(S)=M_{I,I}(S)$, $1_I$ is the unit
matrix, and $A^{\mathsf T}$ is the transpose of $A$. For $c\in S$ the matrices $cA$ and $Ac$ have the entries $ca_{ij}$ and $a_{ij}c$. The
determinant and the characteristic polynomial $\chi_A$ of a matrix $A\in M_I(S)$ over a commutative ring $S$ are those of the matrix that
arises when the elements of $I$ are numbered; they do not depend on the numbering. The *order* of a square matrix is the number of its
rows. Finite groups are written multiplicatively with the unit element $e$, except for the additive groups $\mathbb{Z}/n\mathbb{Z}$ and
$\mathbb{F}_q$. For a finite group $G$ a function $G\to S$ is also regarded as a column with the set of indices $G$.

(sec-algebra-of-circulant-matrices)=
## Circulant matrices

:::{prf:definition} Circulant matrices and group matrices
:label: def-circulant-matrix

Let $S$ be a ring, $G$ a finite group, and $v\colon G\to S$ a function. The *group matrix* of $v$ is the matrix $C(v)\in M_G(S)$ with
the entries

$$
C(v)_{g,h}=v(gh^{-1})\qquad(g,h\in G).
$$

Let $n\geq1$ be an integer. A *circulant matrix* of order $n$ over $S$ is a group matrix $C(v)$ for the additive group
$G=\mathbb{Z}/n\mathbb{Z}$. Its entries are $C(v)_{i,j}=v(i-j)$. With $v_k=v(k)$ for $k=0,\dots,n-1$ it is

$$
C(v)=\begin{pmatrix}
v_0&v_{n-1}&v_{n-2}&\cdots&v_1\\
v_1&v_0&v_{n-1}&\cdots&v_2\\
v_2&v_1&v_0&\cdots&v_3\\
\vdots&\vdots&\vdots&\ddots&\vdots\\
v_{n-1}&v_{n-2}&v_{n-3}&\cdots&v_0
\end{pmatrix},
$$

and it is also denoted by $C(v_0,\dots,v_{n-1})$.
:::

The column of $C(v)$ with the index $e$ is $v$. So $(v_0,\dots,v_{n-1})$ is the first *column* of $C(v_0,\dots,v_{n-1})$. Often the
first row is given instead. Then the matrix has the entries $v(j-i)$; it is the transpose of the matrix here, and it is again circulant by
{prf:ref}`prop-properties-of-circulant-matrices`(3), so both conventions give the same set of matrices. In formulas the change of
the convention replaces $v(k)$ by $v(-k)$. The matrices with the entries $v(i+j)$ are in general not circulant if $n\geq3$: they arise from
circulant matrices by the permutation $j\mapsto-j$ of the columns, whose sign is $(-1)^{(n-1)(n-2)/2}$.

:::{prf:proposition} Algebra of group matrices
:label: prop-properties-of-circulant-matrices

Let $S$ be a ring, let $G$ be a finite group with unit element $e$, let $v,w\colon G\to S$ be functions, and let $C(v)$ and $C(w)$ be their
group matrices.

1. The map $v\mapsto C(v)$ is injective, $C(v+w)=C(v)+C(w)$, and $C(cv)=cC(v)$ and $C(vc)=C(v)c$ for $c\in S$, where $(cv)(g)=cv(g)$ and
   $(vc)(g)=v(g)c$. For $k\in G$ let $\delta_k\colon G\to S$ be the function with the value $1$ at $k$ and $0$ elsewhere. Then
   $C(\delta_e)=1_G$, and

   $$
   C(v)C(w)=C(v*w)\qquad\text{with}\qquad(v*w)(g)=\sum_{h\in G}v(gh^{-1})w(h)\qquad(g\in G).
   $$

   So $\sum_gv(g)g\mapsto C(v)$ is an injective homomorphism of rings from the group ring $SG$ to $M_G(S)$.
1. For $k\in G$ let $R_k\in M_G(S)$ be the matrix whose entry in the row $g$ and the column $h$ is $1$ if $g=hk$, and $0$ otherwise. Let
   $T$ be a subset that generates the group $G$. For $A=(a_{g,h})\in M_G(S)$ the following are equivalent: $A$ is a group matrix;
   $a_{gk,hk}=a_{g,h}$ for all $g,h,k\in G$; $AR_k=R_kA$ for all $k\in T$. In particular a matrix $A\in M_{\mathbb{Z}/n\mathbb{Z}}(S)$ is
   circulant if and only if it commutes with the *cyclic shift* $P=C(\delta_1)$, whose entry in the row $i$ and the column $j$ is $1$ if
   $i=j+1$, and $0$ otherwise.
1. We have $C(v)^{\mathsf T}=C(v')$ with $v'(g)=v(g^{-1})$. So $C(v)$ is symmetric if and only if $v(g^{-1})=v(g)$ for all $g\in G$.
1. If $S$ and $G$ are commutative, then $C(v)C(w)=C(w)C(v)$.
1. If $C(v)$ is invertible in $M_G(S)$, then its inverse is a group matrix.
:::

:::{prf:proof}
(1) The column of $C(v)$ with the index $e$ is $v$, so $C$ is injective. The rules for sums and scalars hold entry by entry, and
$\delta_e(gh^{-1})$ is $1$ for $g=h$ and $0$ otherwise. The entry of $C(v)C(w)$ in the row $g$ and the column $h$ is
$\sum_{x\in G}v(gx^{-1})w(xh^{-1})$. With $x=yh$ this is $\sum_{y\in G}v(gh^{-1}y^{-1})w(y)=(v*w)(gh^{-1})$. In the group
ring the coefficient of $g$ in the product $\bigl(\sum_av(a)a\bigr)\bigl(\sum_bw(b)b\bigr)=\sum_{a,b}v(a)w(b)\,ab$ is
$\sum_bv(gb^{-1})w(b)=(v*w)(g)$ too.

(2) If $A=C(v)$, then $a_{gk,hk}=v(gkk^{-1}h^{-1})=a_{g,h}$. If on the other hand $a_{gk,hk}=a_{g,h}$ for all $g,h,k$, then $k=h^{-1}$ gives
$a_{g,h}=a_{gh^{-1},e}$, so $A=C(v)$ with $v(g)=a_{g,e}$. The entry of $AR_k$ in the row $g$ and the column $h$ is $a_{g,hk}$, and that of
$R_kA$ is $a_{gk^{-1},h}$. So $AR_k=R_kA$ means that $a_{gk,hk}=a_{g,h}$ for all $g,h\in G$. The elements $k$ with this property form a
subgroup of $G$. If it contains $T$, it is $G$. The last statement is the case $G=\mathbb{Z}/n\mathbb{Z}$ and $T=\{1\}$, because
$R_1=C(\delta_1)$: both have the entry $1$ in the row $i$ and the column $j$ if $i=j+1$, and $0$ otherwise.

(3) The entry of $C(v)^{\mathsf T}$ in the row $g$ and the column $h$ is $v(hg^{-1})=v'(gh^{-1})$. The second statement follows, since $C$
is injective.

(4) We have $(v*w)(g)=\sum v(a)w(b)$, where the sum is over all pairs $(a,b)$ with $ab=g$. If $S$ and $G$ are commutative, this is
symmetric in $v$ and $w$.

(5) If $C(v)$ commutes with $R_k$, then so does its inverse. Now (2) applies.
:::

For a function $v\colon G\to S$ the matrix $C(v)$ describes the multiplication by $\sum_gv(g)g$ from the left on the group ring $SG$ in the
basis $G$, since $\bigl(\sum_gv(g)g\bigr)h=\sum_gv(gh^{-1})g$ for $h\in G$. In particular, if $S$ is a field, then $C(\delta_k)$ is the
matrix of $k\in G$ in the left regular representation ({prf:ref}`def-permutation-and-regular-representations`).

:::{prf:theorem} Eigenvalues, determinant, and rank of circulant matrices
:label: thm-eigenvalues-of-circulant-matrices

Let $K$ be a field and $n\geq1$ an integer. Let $v\colon\mathbb{Z}/n\mathbb{Z}\to K$ be a function, $C(v)$ its circulant matrix, and
$f_v=\sum_{k=0}^{n-1}v(k)t^k\in K[t]$. Let $P\in M_{\mathbb{Z}/n\mathbb{Z}}(K)$ be the cyclic shift, whose entry in the row $i$ and the
column $j$ is $1$ if $i=j+1$, and $0$ otherwise. The characteristic polynomial of $C(v)$ is denoted by $\chi_{C(v)}$.

1. We have $C(v)=f_v(P)$, and the rank of $C(v)$ is $n-\deg d$, where $d$ is the greatest common divisor of $f_v$ and $t^n-1$. So $C(v)$
   is invertible if and only if $f_v$ and $t^n-1$ are coprime.
1. If $\zeta\in K$ and $\zeta^n=1$, then the column $(\zeta^{-j})_{j\in\mathbb{Z}/n\mathbb{Z}}$ is an eigenvector of $C(v)$ for the
   eigenvalue $f_v(\zeta)$. If $t^n-1=\prod_{k=1}^n(t-\zeta_k)$ with $\zeta_1,\dots,\zeta_n\in K$, then

   $$
   \chi_{C(v)}=\prod_{k=1}^n\bigl(t-f_v(\zeta_k)\bigr)\qquad\text{and}\qquad\det C(v)=\prod_{k=1}^nf_v(\zeta_k).
   $$
1. Let $\zeta$ be an element of order $n$ of the multiplicative group of $K$. Then $n\cdot1\neq0$ in $K$, the matrix
   $F=(\zeta^{jk})_{j,k\in\mathbb{Z}/n\mathbb{Z}}$ is invertible with the inverse $n^{-1}(\zeta^{-jk})_{j,k}$, and $FC(v)F^{-1}$ is the
   diagonal matrix with the entries $f_v(\zeta^j)$, $j\in\mathbb{Z}/n\mathbb{Z}$. If on the other hand the multiplicative group of $K$ has no
   element of order $n$, then $P$ is not diagonalisable over $K$.
1. Let $q=1$ if $K$ has characteristic $0$, and otherwise let $q$ be the largest power of the characteristic that divides $n$. There is
   an extension of $K$ over which $C(v)$ is diagonalisable if and only if $v(k)=0$ for all $k\in\{0,\dots,n-1\}$ that are not divisible by
   $q$. In particular this holds for all $v$ if the characteristic of $K$ does not divide $n$, and it does not hold for $P$ if the
   characteristic divides $n$.
:::

:::{prf:proof}
(1) With the functions $\delta_k$ of {prf:ref}`prop-properties-of-circulant-matrices`, $P=C(\delta_1)$. By item (1) of this
proposition $C(\delta_k)C(\delta_l)=C(\delta_{k+l})$, so $C(\delta_k)=P^k$ for $k=0,\dots,n-1$, and $P^n=1$. This gives $C(v)=f_v(P)$. The
linear map $K[t]\to K^{\mathbb{Z}/n\mathbb{Z}}$, $g\mapsto g(P)\delta_0$, sends $t^k$ to $\delta_k$ for $k=0,\dots,n-1$, so it is
surjective, and its kernel contains the ideal $(t^n-1)$, whose quotient has the dimension $n$. So it induces an isomorphism
$K[t]/(t^n-1)\to K^{\mathbb{Z}/n\mathbb{Z}}$, under which the multiplication by $f_v$ corresponds to the map $x\mapsto C(v)x$. Write
$t^n-1=dh$ and $f_v=df'$. Then $h$ and $f'$ are coprime. So $t^n-1$ divides $f_vg$ if and only if $h$ divides $g$. The kernel of the
multiplication by $f_v$ is therefore $(h)/(t^n-1)$, which has the dimension $n-\deg h=\deg d$. So the rank of $C(v)$ is $n-\deg d$
({prf:ref}`thm-rank-nullity`), and $C(v)$ is invertible if and only if $\deg d=0$.

(2) Let $x=(\zeta^{-j})_j$. The entry of $Px$ with the index $i$ is $\zeta^{-(i-1)}$. So $Px=\zeta x$, hence $C(v)x=f_v(P)x=f_v(\zeta)x$,
and $x\neq0$. For the second statement we determine the minimal polynomial of $P$. The matrices $1,P,\dots,P^{n-1}$ are linearly
independent by (1), since their first columns are $\delta_0,\dots,\delta_{n-1}$, and $P^n=1$. So the minimal polynomial is $t^n-1$. It
divides $\chi_P$ ({prf:ref}`prop-minimal-polynomial-endomorphism`(2)), which has the same degree, so $\chi_P=t^n-1$. If this is
$\prod_k(t-\zeta_k)$, then there is an invertible matrix $B$ over $K$ such that $B^{-1}PB$ is upper triangular
({prf:ref}`thm-triangularisable-endomorphisms`). By {prf:ref}`prop-characteristic-polynomial`(3) its diagonal entries are
$\zeta_1,\dots,\zeta_n$ in some order. So $B^{-1}C(v)B=f_v(B^{-1}PB)$ is upper triangular with the diagonal entries $f_v(\zeta_k)$. This
gives $\chi_{C(v)}$ by the same proposition, and the determinant by {prf:ref}`cor-trace-determinant-eigenvalues`.

(3) Suppose that $n\cdot1=0$ in $K$. Then the characteristic of $K$ is a prime number $p$ that divides $n$, and
$(\zeta^{n/p}-1)^p=\zeta^n-1=0$. So $\zeta^{n/p}=1$, which contradicts the order of $\zeta$. The entry of the product of $F$ and
$(\zeta^{-jk})_{j,k}$ in the row $j$ and the column $l$ is $\sum_{k=0}^{n-1}\zeta^{(j-l)k}$. This is $n$ for $j=l$. For $j\neq l$ the
element $\omega=\zeta^{j-l}$ is not $1$, and $(\omega-1)\sum_k\omega^k=\omega^n-1=0$, so the entry is $0$. So $F$ is invertible with the
inverse $n^{-1}(\zeta^{-jk})_{j,k}$ ({prf:ref}`cor-invertible-matrices`(1)). The entry of $FC(v)$ in the row $j$ and the column $l$ is

$$
\sum_{k\in\mathbb{Z}/n\mathbb{Z}}\zeta^{jk}v(k-l)=\sum_{m\in\mathbb{Z}/n\mathbb{Z}}\zeta^{j(m+l)}v(m)=f_v(\zeta^j)\,\zeta^{jl}.
$$

This is the entry of $DF$, where $D$ is the diagonal matrix with the entries $f_v(\zeta^j)$. Now let $P$ be diagonalisable over $K$. By
{prf:ref}`thm-diagonalisable-endomorphisms` its minimal polynomial $t^n-1$ has $n$ distinct zeros in $K$. They form a subgroup of order
$n$ of the multiplicative group of $K$. It is cyclic ({prf:ref}`thm-finite-multiplicative-subgroups`), so it has an element of order
$n$.

(4) Let $n=qm$, and let $L$ be an extension of $K$ over which $t^m-1$ is a product $\prod_{i=1}^m(t-\eta_i)$
({prf:ref}`thm-splitting-field`). The derivative $mt^{m-1}$ of $t^m-1$ has no zero in common with $t^m-1$, because $m\cdot1\neq0$ in
$K$. So $\eta_1,\dots,\eta_m$ are distinct. If $q>1$, it is a power of the characteristic of $K$, so $(x-y)^q=x^q-y^q$ in every commutative
ring that contains $K$; for $q=1$ this is trivial. Hence $\eta_1^q,\dots,\eta_m^q$ are distinct, and

$$
t^n-1=(t^m-1)^q=\prod_{i=1}^m(t-\eta_i)^q=\prod_{i=1}^m(t^q-\eta_i^q).
$$

Let $v(k)=0$ for all $k$ that are not divisible by $q$. Then $f_v=g(t^q)$ with a polynomial $g\in K[t]$, so $C(v)=g(P^q)$. Since
$\prod_i(P^q-\eta_i^q)=P^n-1=0$, the minimal polynomial of $P^q$ over $L$ is a product of distinct polynomials $t-\eta_i^q$, and $P^q$ is
diagonalisable over $L$ ({prf:ref}`thm-diagonalisable-endomorphisms`). So $g(P^q)$ is diagonalisable over $L$.

Now let $C(v)$ be diagonalisable over an extension $M$ of $K$. It remains diagonalisable over every extension of $M$, so by
{prf:ref}`thm-splitting-field` we can assume that $\eta_1,\dots,\eta_m\in M$. The minimal polynomial $\mu$ of $C(v)$ over $M$ is a
product of distinct factors $t-\lambda$. As $\mu(f_v)(P)=\mu(C(v))=0$ and $t^n-1$ is the minimal polynomial of $P$, the product $\mu(f_v)$
of the polynomials $f_v-\lambda$ is divisible by $(t-\eta_i)^q$ for every $i$. The polynomials $f_v-\lambda$ are pairwise coprime, since
their differences are nonzero constants. So $(t-\eta_i)^q$ divides one of them, namely $f_v-\lambda_i$ with $\lambda_i=f_v(\eta_i)$. The
elements $\eta_1^q,\dots,\eta_m^q$ are distinct. So by {prf:ref}`prop-vandermonde-determinant` there is a polynomial $g\in M[t]$ of
degree less than $m$ with $g(\eta_i^q)=\lambda_i$ for all $i$. Then $g(t^q)-\lambda_i$ is divisible by $t^q-\eta_i^q=(t-\eta_i)^q$. Hence
$f_v-g(t^q)$ is divisible by $(t-\eta_i)^q$ for every $i$, and so by $t^n-1$. Its degree is at most $n-1$. So $f_v=g(t^q)$, and $v(k)=0$
for all $k$ that are not divisible by $q$.

If the characteristic does not divide $n$, then $q=1$, and there is no condition. Otherwise $q>1$, and $\delta_1(1)=1\neq0$, although $1$ is
not divisible by $q$.
:::

By (3) all circulant matrices of order $n$ are diagonalised by the same matrix $F$ if $K$ contains an element of order $n$, for example if
$K=\mathbb{C}$. If the characteristic of $K$ divides $n$, it is not enough to enlarge the field, by (4). If $n=p$ is the characteristic of
$K$, then $t^p-1=(t-1)^p$, so $\chi_{C(v)}=(t-s)^p$ with $s=\sum_kv(k)$, and by (4) $C(v)$ is diagonalisable only if it is a multiple of the
unit matrix. By {prf:ref}`prop-properties-of-circulant-matrices`(1) the circulant matrices of order $n$ over $K$ form an algebra that
is isomorphic to the group algebra of $\mathbb{Z}/n\mathbb{Z}$, and the condition that the characteristic does not divide $n$ is the one in
Maschke's theorem ({prf:ref}`thm-maschke`).

:::{prf:example} Circulant matrices of order three
:label: ex-circulant-matrices-of-order-three

For elements $a$, $b$, and $c$ of a commutative ring $R$ let

$$
C(a,b,c)=\begin{pmatrix}a&c&b\\b&a&c\\c&b&a\end{pmatrix},\qquad N(a,b,c)=a^2+b^2+c^2-ab-bc-ca.
$$

1. We have $C(a,b,c)C(a',b',c')=C(aa'+bc'+cb',\,ab'+ba'+cc',\,ac'+bb'+ca')$. For example, $C(1,2,0)C(0,1,1)=C(2,1,3)$. The determinant
   is

   $$
   \det C(a,b,c)=a^3+b^3+c^3-3abc=(a+b+c)N(a,b,c).
   $$

   So the product of two elements of the form $a^3+b^3+c^3-3abc$ of $R$ has this form too.
1. The characteristic polynomial is $\chi_{C(a,b,c)}=(t-a-b-c)\bigl(t^2-(2a-b-c)t+N(a,b,c)\bigr)$.
1. Let $a,b,c\in\mathbb{R}$. Then $C(a,b,c)$ is diagonalisable over $\mathbb{R}$ if and only if $b=c$. Over $\mathbb{C}$ it is always
   diagonalisable.
1. Let $a$, $b$, and $c$ be elements of a field $K$ of characteristic $3$. Then $\chi_{C(a,b,c)}=(t-a-b-c)^3$, and $C(a,b,c)$ is
   diagonalisable over some extension of $K$ if and only if $b=c=0$.
:::

:::{prf:proof}
(1) The product is $v*w$ in {prf:ref}`prop-properties-of-circulant-matrices`(1). The Leibniz formula gives the determinant, and the
product $(a+b+c)N(a,b,c)$ is computed directly. The last statement is $\det(AB)=\det(A)\det(B)$ ({prf:ref}`thm-determinant-product`).

(2) We have $t1-C(a,b,c)=C(t-a,-b,-c)$. By (1) the determinant of this matrix over $R[t]$ is $(t-a-b-c)N(t-a,-b,-c)$, and
$N(t-a,-b,-c)=(t-a)^2+b^2+c^2+(t-a)b-bc+(t-a)c=t^2-(2a-b-c)t+N(a,b,c)$.

(3) The discriminant of the quadratic factor in (2) is $(2a-b-c)^2-4N(a,b,c)=-3(b-c)^2$. If $b\neq c$, it is negative, so $\chi_{C(a,b,c)}$
is not a product of factors of degree $1$ over $\mathbb{R}$, and $C(a,b,c)$ is not diagonalisable
({prf:ref}`thm-diagonalisable-endomorphisms`). If $b=c$, then $C(a,b,b)=(a-b)1+bJ$, where $J$ is the matrix with all entries $1$. As
$J^2=3J$, the minimal polynomial of $J$ divides $t(t-3)$, so $J$ is diagonalisable by the same theorem, and so is $C(a,b,b)$. The statement
on $\mathbb{C}$ is {prf:ref}`thm-eigenvalues-of-circulant-matrices`(3).

(4) This is {prf:ref}`thm-eigenvalues-of-circulant-matrices`(2) and (4) with $n=q=3$, because $t^3-1=(t-1)^3$ in $K[t]$ and
$f_v(1)=a+b+c$.
:::

(sec-properties-of-hadamard-matrices)=
## Hadamard matrices

:::{prf:definition} Hadamard matrix
:label: def-hadamard-matrix

Let $S$ be a ring with an *involution*, that is, an additive map $s\mapsto s^*$ from $S$ to $S$ with $(st)^*=t^*s^*$ and $s^{**}=s$
for all $s,t\in S$, and let $A^*$ be the conjugate transpose of a matrix $A$ over $S$ ({prf:ref}`def-hermitian-matrix`). An element
$u\in S$ is *unitary* if $uu^*=u^*u=1$.

Let $I$ and $J$ be finite sets with the same number $n$ of elements. A *Hadamard matrix* of order $n$ over $S$ is a matrix
$H\in M_{I,J}(S)$ whose entries are all unitary and for which

$$
HH^*=n\cdot1_I\qquad\text{and}\qquad H^*H=n\cdot1_J.
$$

If nothing else is said, the involution of $\mathbb{Z}$ is the identity and that of $\mathbb{C}$ is the complex conjugation. So a Hadamard
matrix over $\mathbb{Z}$ is a square matrix $H$ with entries $1$ and $-1$ and $HH^{\mathsf T}=H^{\mathsf T}H=n\cdot1$, and a Hadamard matrix
over $\mathbb{C}$, also called a *complex Hadamard matrix*, has entries of absolute value $1$.
:::

If all entries of $H$ are unitary, the diagonal entries of $HH^*$ are $n$. So the first equation says that different rows of $H$ are
orthogonal, and the second one says the same of the columns. The name Hadamard matrix without further addition often means a Hadamard matrix
over $\mathbb{Z}$. Some degenerate cases are allowed here. The matrix without rows and columns is a Hadamard matrix of order $0$. A matrix
$(u)$ of order $1$ is a Hadamard matrix if and only if $u$ is unitary. Over the zero ring every square matrix is a Hadamard matrix.

:::{prf:proposition} Operations on Hadamard matrices
:label: prop-operations-on-hadamard-matrices

Let $S$ be a ring with an involution, and let $H\in M_{I,J}(S)$ be a Hadamard matrix of order $n$ over $S$.

1. The matrix $H^*$ is a Hadamard matrix. If $S$ is commutative, then $H^{\mathsf T}$ is a Hadamard matrix.
1. If the rows and the columns of $H$ are permuted, or if every row is multiplied from the left by a unitary element of $S$ and every
   column from the right by a unitary element of $S$, the result is a Hadamard matrix. If $n\geq1$, then for given $i_0\in I$ and $j_0\in J$
   one can achieve in this way that all entries in the row $i_0$ and in the column $j_0$ are $1$.
1. If $H'\in M_{I',J'}(S)$ is a Hadamard matrix of order $n'$ over $S$, then the Kronecker product $H\otimes H'$ is a Hadamard matrix of
   order $nn'$. In particular the *Sylvester–Hadamard matrices*

   $$
   W_0=(1),\qquad W_{k+1}=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\otimes W_k=\begin{pmatrix}W_k&W_k\\W_k&-W_k\end{pmatrix}\qquad(k\geq0)
   $$

   are symmetric Hadamard matrices of the orders $2^k$ over $\mathbb{Z}$.
1. Let $S$ be commutative, and suppose that $nx=0$ implies $x=0$ for $x\in S$. If $A\in M_{I,J}(S)$ is a matrix with unitary entries,
   $|I|=|J|=n$, and $AA^*=n\cdot1_I$, then $A$ is a Hadamard matrix.
:::

:::{prf:proof}
We use that $n\cdot1$ commutes with all elements of $S$, that $(AB)^*=B^*A^*$, and that $1^*=1$, since $1^*=1^*1=(1^*1)^*=1^{**}=1$.

(1) If $u$ is unitary, then $u^*$ is unitary, and $(H^*)^*=H$. If $S$ is commutative, then $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$,
and $H^{\mathsf T}(H^{\mathsf T})^*=(H^*H)^{\mathsf T}=n\cdot1_J$ and $(H^{\mathsf T})^*H^{\mathsf T}=(HH^*)^{\mathsf T}=n\cdot1_I$.

(2) Permutations of the rows and the columns do not change the conditions. Let $D$ and $E$ be diagonal matrices with unitary diagonal
entries. The entries of $DHE$ are products of unitary elements, so they are unitary, and $DHE(DHE)^*=DHEE^*H^*D^*=nDD^*=n\cdot1_I$ and in
the same way $(DHE)^*DHE=n\cdot1_J$. For the last statement multiply first every column $j$ from the right by $h_{i_0j}^*$. Then the row
$i_0$ has the entries $1$. After this multiply every row $i$ from the left by $x^*$, where $x$ is its entry in the column $j_0$. For
$i=i_0$ this is $1$, so the row $i_0$ does not change.

(3) The entries $h_{ij}h'_{kl}$ of $H\otimes H'$ are unitary. The entry of $(H\otimes H')(H\otimes H')^*$ in the row $(i,k)$ and the column
$(i',k')$ is

$$
\sum_{j\in J}\sum_{l\in J'}h_{ij}h'_{kl}(h'_{k'l})^*h_{i'j}^*=\sum_{j\in J}h_{ij}\Bigl(\sum_{l\in J'}h'_{kl}(h'_{k'l})^*\Bigr)h_{i'j}^*.
$$

The inner sum is $n'$ for $k=k'$ and $0$ otherwise. So the entry is $nn'$ if $(i,k)=(i',k')$, and $0$ otherwise. In the same way the entry
of $(H\otimes H')^*(H\otimes H')$ in the row $(j,l)$ and the column $(j',l')$ is
$\sum_k(h'_{kl})^*\bigl(\sum_ih_{ij}^*h_{ij'}\bigr)h'_{kl'}$, which is $nn'$ if $(j,l)=(j',l')$, and $0$ otherwise. The matrix $W_1$ is a
symmetric Hadamard matrix, since $W_1^2=2\cdot1$, and a Kronecker product of symmetric matrices over $\mathbb{Z}$ is symmetric
({prf:ref}`prop-properties-of-kronecker-products`(3)). So the statement on $W_k$ follows by induction.

(4) Number the elements of $I$ and $J$, so that $A$ is an $n\times n$ matrix. As $S$ is commutative, the involution is an automorphism of
$S$. So $\det(A^*)=\det(A)^*$ by {prf:ref}`prop-determinant-transpose` and {prf:ref}`prop-determinant-rules`(2), and
$\det(A)\det(A)^*=n^n$. If $\det(A)x=0$ for an element $x\in S$, then $n^nx=0$, and so $x=0$ by the hypothesis. Now
$A(A^*A-n\cdot1)=(AA^*-n\cdot1)A=0$. The multiplication with the adjugate of $A$ from the left gives $\det(A)(A^*A-n\cdot1)=0$
({prf:ref}`thm-adjugate-inverse`). So $A^*A=n\cdot1$.
:::

The hypothesis on $n$ in (4) is needed. Let $A$ be the matrix of order $6$ over $\mathbb{F}_3$ whose first five rows are $(1,1,1,1,1,1)$ and
whose last row is $(1,1,1,-1,-1,-1)$. As $6=0$ in $\mathbb{F}_3$, we have $AA^{\mathsf T}=0=6\cdot1$. But the product of the first and the
last column is $5-1=1\neq0$ in $\mathbb{F}_3$.

:::{prf:theorem} Determinant of a Hadamard matrix
:label: thm-determinant-of-hadamard-matrices

1. Let $S$ be a commutative ring with an involution, and let $H\in M_I(S)$ be a Hadamard matrix of order $n$ over $S$. Then
   $\det(H)\det(H)^*=n^n$. So $|\det H|=n^{n/2}$ for $S=\mathbb{Z}$ and for $S=\mathbb{C}$.
1. Let $A=(a_{ij})\in M_n(\mathbb{C})$ with $|a_{ij}|\leq1$ for all $i$ and $j$. Then

   $$
   |\det A|\leq n^{n/2},
   $$

   with equality if and only if $A$ is a complex Hadamard matrix. If all $a_{ij}$ are real, equality holds if and only if $A$ is a Hadamard
   matrix over $\mathbb{Z}$.
:::

:::{prf:proof}
(1) As $S$ is commutative, the involution is an automorphism of $S$. So $\det(H^*)=\det(H)^*$ by
{prf:ref}`prop-determinant-transpose` and {prf:ref}`prop-determinant-rules`(2), and $\det(H)\det(H^*)=\det(n\cdot1_I)=n^n$.

(2) For $n=0$ both sides are $1$, and the matrix is a Hadamard matrix. Let $n\geq1$, and let $a_1,\dots,a_n$ be the columns of $A$. Their
lengths are at most $\sqrt n$, so $|\det A|\leq\prod_j\|a_j\|\leq n^{n/2}$ by {prf:ref}`thm-hadamard-determinant-inequality`(2). Suppose
that $|\det A|=n^{n/2}$. Then $\|a_j\|=\sqrt n$ for all $j$, so all entries have the absolute value $1$, and no column is $0$. By the same
theorem the columns are pairwise orthogonal, that is, $A^*A=n\cdot1$. So $A^*$ is a complex Hadamard matrix by
{prf:ref}`prop-operations-on-hadamard-matrices`(4), and $A$ is one by item (1) of the same proposition. The converse is (1). A real
number of absolute value $1$ is $1$ or $-1$, so a complex Hadamard matrix with real entries is a Hadamard matrix over $\mathbb{Z}$.
:::

:::{prf:theorem} Orders of Hadamard matrices
:label: thm-orders-of-hadamard-matrices

Let $n\geq1$ be an integer.

1. If there are $x,y,z\in\{1,-1\}^n$ with $\sum_{j=1}^nx_jy_j=\sum_{j=1}^nx_jz_j=\sum_{j=1}^ny_jz_j=0$ in $\mathbb{Z}$, then $4$ divides
   $n$. So if there is a Hadamard matrix of order $n$ over $\mathbb{Z}$, then $n$ is $1$, $2$, or a multiple of $4$.
1. Let $S$ be a ring with an involution such that $nx=0$ implies $x=0$ for $x\in S$, let $H\in M_{I,J}(S)$ be a Hadamard matrix of order
   $n$ over $S$, and let $s\in S$. If the sum of the entries is $s$ in every row of $H$, then $n\cdot1=s^*s$. If it is $s$ in every column of
   $H$, then $n\cdot1=ss^*$.
1. If there is a Hadamard matrix of order $n$ over $\mathbb{Z}$ in which all rows have the same sum $s$, then $n=s^2$, and $n=1$ or
   $n=4k^2$ with an integer $k\geq1$. This applies to every Hadamard matrix over $\mathbb{Z}$ that is a group matrix $C(v)$ of a finite
   group $G$, with $s=\sum_{g\in G}v(g)$, and so to every circulant Hadamard matrix over $\mathbb{Z}$.
:::

:::{prf:proof}
(1) We have $\sum_j(x_j+y_j)(x_j+z_j)=\sum_jx_j^2+\sum_jx_jz_j+\sum_jy_jx_j+\sum_jy_jz_j=n$. Both $x_j+y_j$ and $x_j+z_j$ are $0$ or
$2x_j$, so every product $(x_j+y_j)(x_j+z_j)$ is $0$ or $4$. So $4$ divides $n$. If the order of a Hadamard matrix over $\mathbb{Z}$ is at
least $3$, we can take three of its rows for $x$, $y$, and $z$.

(2) Let $w_I$ and $w_J$ be the columns with all entries $1$ and the sets of indices $I$ and $J$, and let $w_I^{\mathsf T}$ and
$w_J^{\mathsf T}$ be the corresponding rows. If all row sums are $s$, then $Hw_J=w_Is$ and $w_J^{\mathsf T}H^*=s^*w_I^{\mathsf T}$. So

$$
n\,(n\cdot1)=w_J^{\mathsf T}H^*Hw_J=s^*w_I^{\mathsf T}w_Is=n\,s^*s,
$$

and the hypothesis gives $n\cdot1=s^*s$. If all column sums are $s$, then $w_I^{\mathsf T}H=sw_J^{\mathsf T}$ and $H^*w_I=w_Js^*$, and
$n\,(n\cdot1)=w_I^{\mathsf T}HH^*w_I=n\,ss^*$.

(3) By (2) $n=s^2$. If $n\neq1$, then $n\geq4$, since $2$ and $3$ are not squares. By (1) $4$ divides $s^2$, so $s$ is even, and
$n=4(s/2)^2$. The sum of the row $g$ of $C(v)$ is $\sum_{h\in G}v(gh^{-1})=\sum_{x\in G}v(x)$, for every $g\in G$.
:::

The matrix at the beginning of this page is the circulant Hadamard matrix $C(-1,1,1,1)$ with the row sums $2$. Its Kronecker product with
itself is a Hadamard matrix of order $16$ with the row sums $4$, and it is a group matrix for the group
$\mathbb{Z}/4\mathbb{Z}\times\mathbb{Z}/4\mathbb{Z}$.

Item (1) uses that the entries are $1$ and $-1$ and that the characteristic is $0$. Over $\mathbb{F}_3$, with the identity as the
involution, the symmetric circulant matrix $C(-1,1,1,1,1,1,1)$ is a Hadamard matrix of order $7$, since the product of two different rows
is $5-2=3=0$. With other entries of absolute value $1$ in $\mathbb{C}$ all orders occur, even for circulant matrices; this is part of the
next proposition.

(sec-constructions-of-hadamard-matrices)=
## Constructions

:::{prf:proposition} Fourier matrices of finite abelian groups
:label: prop-fourier-matrices-of-finite-abelian-groups

Let $G$ be a finite abelian group with $n$ elements, and let $\widehat G$ be the group of its characters
$\psi\colon G\to\mathbb{C}^\times$. The *Fourier matrix* of $G$ is
$F_G=(\psi(g))_{\psi\in\widehat G,\,g\in G}\in M_{\widehat G,G}(\mathbb{C})$. For a function $v\colon G\to\mathbb{C}$ let $C(v)$ be its
group matrix, and let $\widehat v(\psi)=\sum_{g\in G}v(g)\psi(g)$ for $\psi\in\widehat G$.

1. The matrix $F_G$ is a complex Hadamard matrix of order $n$.
1. We have $F_GC(v)=DF_G$, where $D\in M_{\widehat G}(\mathbb{C})$ is the diagonal matrix with the entries $\widehat v(\psi)$. So

   $$
   \chi_{C(v)}=\prod_{\psi\in\widehat G}\bigl(t-\widehat v(\psi)\bigr)\qquad\text{and}\qquad
   \det C(v)=\prod_{\psi\in\widehat G}\widehat v(\psi).
   $$
1. The matrix $C(v)$ is a complex Hadamard matrix if and only if $|v(g)|=1$ for all $g\in G$ and $|\widehat v(\psi)|=\sqrt n$ for all
   $\psi\in\widehat G$.
1. Let $G'$ be another finite abelian group. If $(\psi,\psi')\in\widehat G\times\widehat{G'}$ is identified with the character
   $(g,g')\mapsto\psi(g)\psi'(g')$ of $G\times G'$, then $F_{G\times G'}=F_G\otimes F_{G'}$. For $G=\mathbb{Z}/n\mathbb{Z}$ and a suitable
   numbering of the characters $F_G=(e^{2\pi ijk/n})_{j,k\in\mathbb{Z}/n\mathbb{Z}}$. For $G=(\mathbb{Z}/2\mathbb{Z})^r$ with $r\geq0$ and
   suitable numberings $F_G$ is the Sylvester–Hadamard matrix $W_r$.
1. For every $n\geq1$ there is a complex Hadamard matrix of order $n$ that is circulant, namely $C(v)$ with $v(k)=e^{2\pi ik^2/n}$ if
   $n$ is odd, and $v(k)=e^{\pi ik^2/n}$ if $n$ is even, for $k\in\mathbb{Z}/n\mathbb{Z}$.
:::

:::{prf:proof}
(1) The values of characters are roots of unity, so they have the absolute value $1$, and $|\widehat G|=n$
({prf:ref}`prop-finite-abelian-characters`(2)). The entry of $F_GF_G^*$ in the row $\psi$ and the column $\varphi$ is
$\sum_g\psi(g)\overline{\varphi(g)}=\sum_g(\psi\varphi^{-1})(g)$, which is $n$ for $\psi=\varphi$ and $0$ otherwise
({prf:ref}`thm-character-orthogonality`(1)). By {prf:ref}`prop-operations-on-hadamard-matrices`(4) $F_G$ is a Hadamard matrix.

(2) The entry of $F_GC(v)$ in the row $\psi$ and the column $h$ is $\sum_{g\in G}\psi(g)v(gh^{-1})=\sum_{x\in G}\psi(xh)v(x)$,
which is $\widehat v(\psi)\psi(h)$. If the elements of $G$ and of $\widehat G$ are numbered, $F_G$ becomes an invertible matrix by (1), and
$C(v)=F_G^{-1}DF_G$. So $C(v)$ and $D$ have the same characteristic polynomial and the same determinant.

(3) By {prf:ref}`prop-operations-on-hadamard-matrices`(4) $C(v)$ is a Hadamard matrix if and only if $|v(g)|=1$ for all $g$ and
$C(v)C(v)^*=n\cdot1_G$. By (1) and (2) $C(v)=n^{-1}F_G^*DF_G$, so

$$
C(v)C(v)^*=n^{-2}F_G^*DF_GF_G^*D^*F_G=n^{-1}F_G^*DD^*F_G\qquad\text{and}\qquad F_GC(v)C(v)^*F_G^*=n\,DD^*.
$$

So $C(v)C(v)^*=n\cdot1_G$ implies $n\,DD^*=nF_GF_G^*=n^2\cdot1$, that is, $DD^*=n\cdot1$. If on the other hand $DD^*=n\cdot1$, then
$C(v)C(v)^*=F_G^*F_G=n\cdot1_G$. The diagonal entries of $DD^*$ are $|\widehat v(\psi)|^2$.

(4) The map $\widehat G\times\widehat{G'}\to\widehat{G\times G'}$ is an injective homomorphism, since $\psi$ and $\psi'$ are the
restrictions of the character of $G\times G'$ to $G\times\{e\}$ and $\{e\}\times G'$. Both groups have $|G||G'|$ elements
({prf:ref}`prop-finite-abelian-characters`(2)), so it is bijective. The entry of $F_{G\times G'}$ in the row $(\psi,\psi')$ and the
column $(g,g')$ is $\psi(g)\psi'(g')$, as for the Kronecker product. A character of $\mathbb{Z}/n\mathbb{Z}$ is determined by its value at
$1$, which is an $n$-th root of unity. So the $n$ characters are $k\mapsto e^{2\pi ijk/n}$ for $j\in\mathbb{Z}/n\mathbb{Z}$. For $n=2$ this
matrix is $W_1$, and for the trivial group $F_G=(1)=W_0$. So the statement on $W_r$ follows by induction on $r$, since
$(\mathbb{Z}/2\mathbb{Z})^{r+1}=\mathbb{Z}/2\mathbb{Z}\times(\mathbb{Z}/2\mathbb{Z})^r$ and $W_{r+1}=W_1\otimes W_r$.

(5) Let $\omega=e^{2\pi i/n}$ if $n$ is odd, and $\omega=e^{\pi i/n}$ if $n$ is even, so that $v(k)=\omega^{k^2}$. This depends only on the
class of $k$ modulo $n$, because $(k+n)^2-k^2=n(2k+n)$, and $\omega^n=1$ if $n$ is odd, while $\omega^{2n}=1$ and $2k+n$ is even if $n$ is
even. In both cases $\omega^2$ has the order $n$. For $r,s\in\mathbb{Z}/n\mathbb{Z}$ and $c=r-s$ the entry of $C(v)C(v)^*$ in the row $r$
and the column $s$ is

$$
\sum_{l}v(r-l)\overline{v(s-l)}=\sum_{k}v(k+c)\overline{v(k)}=\omega^{c^2}\sum_{k=0}^{n-1}\omega^{2ck}.
$$

For $c=0$ this is $n$. For $c\neq0$ we have $\omega^{2c}\neq1$ and $(\omega^{2c})^n=1$, so the sum is $0$. Now
{prf:ref}`prop-operations-on-hadamard-matrices`(4) applies.
:::

:::{prf:theorem} Hadamard matrices from the squares in a finite field
:label: thm-paley-construction-of-hadamard-matrices

Let $q$ be a power of an odd prime number, and let $\mathbb{F}_q$ be a field with $q$ elements. For $a\in\mathbb{F}_q$ let
$\eta(a)\in\mathbb{Z}$ be $0$ if $a=0$, $1$ if $a=b^2$ for some $b\neq0$ in $\mathbb{F}_q$, and $-1$ otherwise. Let
$Q=(\eta(x-y))_{x,y}\in M_{\mathbb{F}_q}(\mathbb{Z})$, which is the group matrix of $\eta$ for the additive group of $\mathbb{F}_q$. Let
$J$ be the matrix with all entries $1$ in $M_{\mathbb{F}_q}(\mathbb{Z})$, and let $w$ be the column with all entries $1$ and the set of
indices $\mathbb{F}_q$.

1. We have $\eta(ab)=\eta(a)\eta(b)$ for $a,b\in\mathbb{F}_q$, $\eta(-1)=(-1)^{(q-1)/2}$, $\sum_{a\in\mathbb{F}_q}\eta(a)=0$, and

   $$
   QQ^{\mathsf T}=q\cdot1-J,\qquad QJ=JQ=0,\qquad Q^{\mathsf T}=(-1)^{(q-1)/2}Q.
   $$
1. If $q\equiv3\pmod4$, then

   $$
   \begin{pmatrix}1&w^{\mathsf T}\\-w&1+Q\end{pmatrix}
   $$

   is a Hadamard matrix of order $q+1$ over $\mathbb{Z}$.
1. If $q\equiv1\pmod4$, then $B=\begin{pmatrix}0&w^{\mathsf T}\\w&Q\end{pmatrix}$ is symmetric with $B^2=q\cdot1$, and

   $$
   B\otimes\begin{pmatrix}1&1\\1&-1\end{pmatrix}+1\otimes\begin{pmatrix}1&-1\\-1&-1\end{pmatrix}
   $$

   is a symmetric Hadamard matrix of order $2(q+1)$ over $\mathbb{Z}$.
1. If $k\geq0$ and $2^k(q+1)$ is divisible by $4$, then there is a Hadamard matrix of order $2^k(q+1)$ over $\mathbb{Z}$.
:::

:::{prf:proof}
(1) The multiplicative group of $\mathbb{F}_q$ is cyclic ({prf:ref}`thm-finite-multiplicative-subgroups`), and its order $q-1$ is even.
Let $\gamma$ be a generator. The parity of $k$ is determined by $\gamma^k$, and $\gamma^k$ is a square if and only if $k$ is even. So
$\eta(\gamma^k)=(-1)^k$. This gives $\eta(ab)=\eta(a)\eta(b)$ for $a,b\neq0$, and for $ab=0$ both sides are $0$. The values $1$ and $-1$
occur equally often, so the sum of all values is $0$. The square of $\gamma^{(q-1)/2}$ is $1$, but $\gamma^{(q-1)/2}\neq1$. The only
elements of the field with the square $1$ are $1$ and $-1$, so $\gamma^{(q-1)/2}=-1$, and $\eta(-1)=(-1)^{(q-1)/2}$.

The entry of $QQ^{\mathsf T}$ in the row $x$ and the column $y$ is $\sum_z\eta(x-z)\eta(y-z)$. For $x=y$ this is $q-1$. Let $c=x-y\neq0$.
With $a=y-z$ the entry is

$$
\sum_{a\in\mathbb{F}_q}\eta(a+c)\eta(a)=\sum_{a\neq0}\eta\bigl(a^2(1+ca^{-1})\bigr)=\sum_{a\neq0}\eta(1+ca^{-1})=-\eta(1)=-1,
$$

because $1+ca^{-1}$ runs through all elements of $\mathbb{F}_q$ except $1$, each once. So $QQ^{\mathsf T}=q\cdot1-J$. The row sums and the
column sums of $Q$ are $\sum_a\eta(a)=0$, so $QJ=JQ=0$. Finally $\eta(y-x)=\eta(-1)\eta(x-y)$.

(2) Let $B=\begin{pmatrix}0&w^{\mathsf T}\\-w&Q\end{pmatrix}$. By (1) $Q^{\mathsf T}=-Q$, so $B^{\mathsf T}=-B$. The rows of $Q$ have the
sum $0$, that is, $Qw=0$, and $ww^{\mathsf T}=J$. So

$$
BB^{\mathsf T}=\begin{pmatrix}w^{\mathsf T}w&(Qw)^{\mathsf T}\\Qw&ww^{\mathsf T}+QQ^{\mathsf T}\end{pmatrix}=q\cdot1.
$$

The matrix in the statement is $H=1+B$, and $HH^{\mathsf T}=1+B+B^{\mathsf T}+BB^{\mathsf T}=(q+1)\cdot1$. The diagonal entries of $B$ are
$0$ and all others are $1$ or $-1$, so the entries of $H$ are $1$ and $-1$. By {prf:ref}`prop-operations-on-hadamard-matrices`(4)
$H$ is a Hadamard matrix.

(3) Now $Q^{\mathsf T}=Q$ by (1), so $B$ is symmetric, and as in (2) $B^2=BB^{\mathsf T}=q\cdot1$. Let
$X=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ and $Y=\begin{pmatrix}1&-1\\-1&-1\end{pmatrix}$. Then $X^2=Y^2=2\cdot1$ and $XY=-YX$. The matrix
$H=B\otimes X+1\otimes Y$ is symmetric, and by {prf:ref}`prop-properties-of-kronecker-products`(1) and (5)

$$
HH^{\mathsf T}=H^2=B^2\otimes X^2+B\otimes(XY+YX)+1\otimes Y^2=(2q+2)\cdot1.
$$

The diagonal entries of $B$ are $0$ and all others are $1$ or $-1$. So $H$ consists of the blocks $Y$ on the diagonal and $X$ or $-X$
outside the diagonal, and its entries are $1$ and $-1$. {prf:ref}`prop-operations-on-hadamard-matrices`(4) applies again.

(4) If $q\equiv3\pmod4$, take the Kronecker product of $W_k$ and the matrix in (2). If $q\equiv1\pmod4$, then $k\geq1$, and we take the
Kronecker product of $W_{k-1}$ and the matrix in (3) ({prf:ref}`prop-operations-on-hadamard-matrices`(3)).
:::

For $q=3$, with the elements $0$, $1$, and $2$ of $\mathbb{F}_3$ in this order, $Q=C(0,1,-1)$, and the matrix in (2) is

$$
\begin{pmatrix}1&1&1&1\\-1&1&-1&1\\-1&1&1&-1\\-1&-1&1&1\end{pmatrix}.
$$

If $q=p$ is a prime number, then $\eta(a)$ is the Legendre symbol ({prf:ref}`def-legendre-symbol`), $Q$ is a circulant matrix, and
its eigenvalues over $\mathbb{C}$ in {prf:ref}`thm-eigenvalues-of-circulant-matrices` are $0$ and the numbers $\eta(j)\tau$ for
$j=1,\dots,p-1$, where $\tau$ is the quadratic Gauss sum ({prf:ref}`thm-quadratic-gauss-sum`). For every power $q$ of a prime number
there is a field with $q$ elements ({prf:ref}`thm-finite-field-existence`). So the orders $2^k$ of the Sylvester–Hadamard matrices and
the orders $2^k(q+1)$ in (4) include all multiples of $4$ from $4$ to $88$. The number $92$ is not among them, since $91=7\cdot13$ and
$45=9\cdot5$ are not powers of prime numbers and $22$ is even.

% history

In 1846 Catalan considered the determinant of the matrix with the rows $(a_1,\dots,a_n)$, $(a_2,\dots,a_n,a_1)$, and so on, and split off
the factor $a_1+\dots+a_n$ (No. 21, pp. 549–550 of {cite}`Catalan1846`); according to Conrad circulants were first introduced there
(p. 1 of {cite}`Conrad1998`). According to Muir, Bertrand's algebra of 1850 has the identity for the products of two numbers $a^3+b^3+c^3-3abc$
as an exercise (p. 405 of {cite}`Muir1911`). Spottiswoode stated in 1856, without proof, that the determinant of the matrix with the entries
$A_{i+j}$ is the product of the values of a polynomial at the roots of unity (p. 375 of {cite}`Spottiswoode1856`). A sign is missing in this
formula, as Muir (p. 406 of {cite}`Muir1911`) and Conrad (p. 3 of {cite}`Conrad1998`) point out. According to Muir, Cremona published in 1856 a proof
that is said to be due to Brioschi and multiplies the matrix by the matrix of the powers of the roots of unity, and a theorem of Souillart
of 1858 says in later language that the product of two circulants is a circulant (pp. 407–408 and 411 of {cite}`Muir1911`). Conrad treats this
determinant in every characteristic, and reports that Davenport needed it in positive characteristic and gave a proof with resultants
(Theorem 1 and pp. 2–4 of {cite}`Conrad1998`). The formula for the rank is quoted in the manuscript of Clark from a paper of Ingleton of 1956
(p. 213 of {cite}`Clark2025Field`), and the diagonal form over the complex numbers is in the review of Gray (formula (3.1) and Theorem 3.1, pp. 31–35 of {cite}`Gray2006`).

According to Conrad, Dedekind found around 1880 that for a finite abelian group $G$ the determinant of the matrix $(x_{gh^{-1}})$ is the
product of the linear forms $\sum_g\chi(g)x_g$ over the characters $\chi$ of $G$, Burnside proved this too, and a letter of Dedekind on the
determinant for other groups led Frobenius to the theory of characters of finite groups (Sections 3 and 4, pp. 4–8 of {cite}`Conrad1998`).

In 1867 Sylvester studied inverse orthogonal matrices, in which the product of an entry and its first minor is the same nonzero number for
all entries (Nos. 1 and 3, pp. 615–616 of {cite}`Sylvester1867`). The paper contains the matrix of the powers of the $n$-th roots of unity for
prime numbers $n$, for every decomposition of $n$ into factors, prime or not, the product of the matrices of the roots of unity whose
orders are the factors, and the remark that the decomposition $2\cdot2\cdots2$ gives an orthogonal matrix with entries $1$ and $-1$
(Nos. 4–8, pp. 617–621 of {cite}`Sylvester1867`). In 1893 Hadamard proved that a determinant of order $n$ with entries of absolute value at
most $1$ has at most the absolute value $n^{n/2}$, described the case of equality, showed that $n$ is a multiple of $4$ if the entries are
real, without mention of the exceptions $1$ and $2$, and constructed real matrices for $n=12$ and $n=20$ (Nos. 4–7, pp. 242–246 of {cite}`Hadamard1893`). In a note of the same year Hadamard says that it could not be decided with certainty whether such matrices
exist whenever $n$ is divisible by $4$ (pp. 1500–1501 of {cite}`Hadamard1893Module`).

In 1933 Paley gave the proof of {prf:ref}`thm-orders-of-hadamard-matrices`(1) that is used here, the construction from the squares in a
finite field, and a table that has a matrix for every multiple of $4$ up to $200$ except $92$, $116$, $156$, $172$, $184$, and $188$; for
the theorem that every multiple of $4$ is an order Paley says that it seems probable, but has every appearance of difficulty
(pp. 311–317 of {cite}`Paley1933`). Paley says that Todd and Coxeter suggested the problem and showed the proof for prime numbers
$q\equiv3\pmod4$ (p. 311 of {cite}`Paley1933`). The order $92$ was settled later by a computation of Baumert, Golomb, and Hall
(p. 1 of {cite}`EganKotsireasLondonOCathain2026`). According to a survey of Egan, Kotsireas, London, and Ó Catháin, in its version of 13
December 2026, the question whether every multiple of $4$ is an order was open at that time. In August 2026 Alpöge, Voinov, and
Reynolds-Haertle had announced Hadamard matrices over $\mathbb{Z}$ for the twelve multiples of $4$ below $2000$ for which none had been
known, of which $668$ is the smallest, and the authors of the survey verified them. So such matrices were known for all multiples of $4$
below $2000$, and $3452$ was the smallest multiple of $4$ for which none was known (pp. 1–2 and 10 of {cite}`EganKotsireasLondonOCathain2026`).

Turyn studied in 1965 the Hadamard matrices over $\mathbb{Z}$ that are group matrices of commutative groups, in the language of difference
sets. The order of such a matrix, if it is greater than $1$, has the form $4k^2$. Apart from the order $1$, circulant matrices of this kind
were known only for the order $4$. It had been conjectured that there are none of a greater order, and Turyn proved that $k$ is odd for
them (pp. 319–320 and 330 of {cite}`Turyn1965`). Banica, Nechita, and Schlenker prove directly that the order of a circulant matrix of this
kind is a square, and they give circulant complex Hadamard matrices of every order (Proposition 1.1 and pp. 26–31 of {cite}`BanicaNechitaSchlenker2014`). The survey attributes the conjecture to Ryser, and it reports that in October 2026 OpenAI released
a manuscript, produced by one of its models, that claims a proof, and that its main theorem is formalised in Lean
(p. 13 of {cite}`EganKotsireasLondonOCathain2026`). It was not read for this page, and
nothing here depends on it. Of the works used here, that of Clark is a book manuscript and the survey is a preprint; neither of them has
been refereed.

% formalisation-note

Circulant matrices are in Mathlib in the file `Mathlib/LinearAlgebra/Matrix/Circulant.lean` (by Lu-Ming Zhang), with the
convention of this page: the matrix of $v$ has the entries $v(i-j)$ and the first column $v$. The set of indices there is any type with a
subtraction, so the group matrices of all groups, written additively, are also called circulant. Hadamard matrices over a ring with an
involution are in `Mathlib/LinearAlgebra/Matrix/HadamardMatrix.lean` (by Dennj Osele), with the definition of this page for one
set of indices for the rows and the columns, their Kronecker products, the one-sided condition, the determinant, the divisibility by $4$,
and the constant row and column sums. The declaration `Matrix.hadamard` is something else, the entrywise product. Tau Ceti (by
the Tau Ceti contributors) has the description of circulant matrices as the matrices that commute with a shift in
`TauCeti/LinearAlgebra/Matrix/Circulant.lean`, and the eigenvalues, the characteristic polynomial, and the determinant of a
circulant matrix over $\mathbb{C}$ in `TauCeti/Analysis/Fourier/ZMod/Matrix.lean`, where the Fourier matrix has the entries
$e^{-2\pi ijk/n}$ instead of $e^{2\pi ijk/n}$, and the factorisation of the determinant in
{prf:ref}`prop-fourier-matrices-of-finite-abelian-groups`(2) for the group $(\mathbb{Z}/n\mathbb{Z})^\times$ in
`TauCeti/NumberTheory/DirichletCharacter/GroupDeterminant.lean`. The sums of products of values of $\eta$ in
{prf:ref}`thm-paley-construction-of-hadamard-matrices`(1) are in
`TauCeti/NumberTheory/LegendreSymbol/QuadraticChar/Basic.lean`, and the inequality between the absolute value of a determinant
and the product of the lengths of its rows, which implies {prf:ref}`thm-determinant-of-hadamard-matrices`(2), is in
`TauCeti/Analysis/InnerProductSpace/Gram/Hadamard.lean`. No declarations were found for circulant matrices over fields of
positive characteristic, for the rank of a circulant matrix, for the Sylvester–Hadamard matrices, and for the Hadamard matrices in
{prf:ref}`thm-paley-construction-of-hadamard-matrices`.
