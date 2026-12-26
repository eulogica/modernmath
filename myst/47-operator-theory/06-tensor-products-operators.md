(sec-tensor-products-operators)=
# Tensor products of operators on Hilbert spaces

The tensor product of two Hilbert spaces is the completion of their algebraic tensor product for
the inner product that multiplies the inner products of the factors, and two bounded operators,
one on each factor, have a tensor product, a bounded operator that acts on each factor
separately.

For instance, the tensor product of the spaces of square summable families over two sets is the
space of square summable families over the product of the sets, with
$(a\otimes b)_{\alpha\beta}=a_\alpha b_\beta$, and the tensor product of the linear maps of
$\mathbb{F}^m$ and $\mathbb{F}^n$ given by matrices $(s_{ij})$ and $(t_{kl})$ has the matrix
with the entries $s_{ij}t_{kl}$, their Kronecker product.

This page contains the following. The tensor product $H\otimes K$ of Hilbert spaces
({prf:ref}`def-hilbert-tensor-product`) is determined by its elementary tensors $x\otimes y$
({prf:ref}`prop-elementary-tensors`), and it is commutative and associative up to unitary
operators ({prf:ref}`prop-tensor-canonical-unitaries`). Orthonormal bases of the factors give
an orthonormal basis of it ({prf:ref}`prop-tensor-orthonormal-basis`), and an orthonormal
basis of $K$ identifies $H\otimes K$ with a Hilbert sum of copies of $H$
({prf:ref}`prop-tensor-hilbert-sum`). Bounded operators $S$ and $T$ have a tensor product
$S\otimes T$, whose norm is $\|S\|\,\|T\|$ ({prf:ref}`thm-tensor-product-operators`). It
respects sums, products, adjoints, and inverses ({prf:ref}`prop-tensor-operator-rules`), and
isometries, unitary operators, projections, and positive operators
({prf:ref}`prop-tensor-operator-classes`); in particular the tensor product of closed
subspaces is a closed subspace. In orthonormal bases, $S\otimes T$
is a matrix of operators ({prf:ref}`prop-tensor-operator-matrices`) and, in finite
dimension, a Kronecker product ({prf:ref}`cor-kronecker-product`). The operators
$S\otimes T$ satisfy no linear relations beyond those of the algebraic tensor product
({prf:ref}`prop-tensor-operators-independent`).

The conventions of [](#sec-hilbert-spaces) and [](#sec-hilbert-space-operators) hold:
$\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, inner products are linear in the first variable, and
$B(H,K)$ is the space of bounded operators between Hilbert spaces $H$ and $K$, with $B(H)=B(H,H)$.
On this page $H\odot K$ is the algebraic tensor product of the vector spaces $H$ and $K$
({prf:ref}`def-tensor-product-of-modules`), for which
[](#sec-hilbert-spaces) writes $H\otimes K$, and $H\otimes K$ is the Hilbert space that
completes it. The tensor products of von Neumann algebras
({prf:ref}`def-vn-tensor-product`) act on these spaces.

:::{prf:definition} Tensor product of Hilbert spaces
:label: def-hilbert-tensor-product

Let $H$ and $K$ be Hilbert spaces over $\mathbb{F}$, and let $H\odot K$ be their algebraic tensor
product as vector spaces, with the inner product for which
$$
\langle x\otimes y,x'\otimes y'\rangle=\langle x,x'\rangle\langle y,y'\rangle
\quad\text{for }x,x'\in H\text{ and }y,y'\in K
$$
({prf:ref}`prop-tensor-product-inner-product`). The *Hilbert tensor product*, or
*tensor product*, $H\otimes K$ is the Hilbert space that completes $H\odot K$
({prf:ref}`prop-hilbert-completion`). The space $H\odot K$ is identified with its image, a
dense subspace of $H\otimes K$, and the vectors $x\otimes y$ with $x\in H$ and $y\in K$ are the
*elementary tensors*.
:::

:::{prf:proposition} Elementary tensors
:label: prop-elementary-tensors

Let $H$ and $K$ be Hilbert spaces over $\mathbb{F}$.

1. The map $H\times K\to H\otimes K$, $(x,y)\mapsto x\otimes y$, is bilinear and continuous.
   For $x,x'\in H$ and $y,y'\in K$, $\|x\otimes y\|=\|x\|\,\|y\|$ and
   $$
   \|x\otimes y-x'\otimes y'\|\leq\|x\|\,\|y-y'\|+\|x-x'\|\,\|y'\|.
   $$
1. If $S\subseteq H$ and $T\subseteq K$ have dense linear spans, then
   $\{s\otimes t:s\in S,\ t\in T\}$ has dense linear span in $H\otimes K$.
1. With $S$ and $T$ as in (2), vectors $u,v\in H\otimes K$ with
   $\langle u,s\otimes t\rangle=\langle v,s\otimes t\rangle$ for all $s\in S$ and $t\in T$ are
   equal, and so are two bounded linear maps of $H\otimes K$ into a normed space that agree on
   $s\otimes t$ for all $s\in S$ and $t\in T$.
1. Let $L$ be a Hilbert space and $b\colon H\times K\to L$ a bilinear map with
   $\langle b(x,y),b(x',y')\rangle=\langle x,x'\rangle\langle y,y'\rangle$ for all $x,x'\in H$ and
   $y,y'\in K$. There is a unique bounded linear map $V\colon H\otimes K\to L$ with
   $V(x\otimes y)=b(x,y)$ for all $x\in H$ and $y\in K$. It is an isometry, and it is a unitary
   operator of $H\otimes K$ onto $L$ if and only if the linear span of $\{b(x,y):x\in H,\ y\in K\}$
   is dense in $L$.
:::

:::{prf:proof}
(1) The map is bilinear by the definition of the algebraic tensor product, and
$\|x\otimes y\|=\|x\|\,\|y\|$ by {prf:ref}`prop-tensor-product-inner-product`. The
inequality follows from $x\otimes y-x'\otimes y'=x\otimes(y-y')+(x-x')\otimes y'$, and it gives the
continuity, since $\|y'\|$ is bounded for $y'$ near $y$.

(2) Let $N$ be the closed linear span of the vectors $s\otimes t$. For $s\in S$ the set of the
$y\in K$ with $s\otimes y\in N$ is a closed subspace, by (1), and contains $T$, so it is $K$. For
$y\in K$ the set of the $x\in H$ with $x\otimes y\in N$ is a closed subspace that contains $S$, so
it is $H$. Hence $N$ contains all elementary tensors, whose linear span $H\odot K$ is dense.

(3) A vector orthogonal to a set with dense linear span is $0$
({prf:ref}`prop-orthogonality`), and bounded linear maps that agree on a set agree on its
closed linear span.

(4) Uniqueness is (3). The bilinear map $b$ factors through a linear map $V_0\colon H\odot K\to L$
with $V_0(x\otimes y)=b(x,y)$ ({prf:ref}`thm-tensor-product-universal-property`(2)). For $u=\sum_ix_i\otimes y_i\in H\odot K$,
$$
\|V_0u\|^2=\sum_{i,j}\langle b(x_i,y_i),b(x_j,y_j)\rangle
=\sum_{i,j}\langle x_i,x_j\rangle\langle y_i,y_j\rangle=\|u\|^2,
$$
so $V_0$ extends by continuity to a linear isometry $V$ of the completion $H\otimes K$ into $L$. Its
range is complete, hence closed, and it is the closed linear span of the vectors $b(x,y)$.
:::

:::{prf:proposition} Commutativity, associativity, and unit
:label: prop-tensor-canonical-unitaries

Let $H$, $K$, and $L$ be Hilbert spaces over $\mathbb{F}$. There are unique unitary operators

1. $\sigma$ of $H\otimes K$ onto $K\otimes H$ with $\sigma(x\otimes y)=y\otimes x$;
1. $\lambda$ of $\mathbb{F}\otimes H$ onto $H$ with $\lambda(c\otimes x)=cx$, and $\rho$ of
   $H\otimes\mathbb{F}$ onto $H$ with $\rho(x\otimes c)=cx$;
1. $\alpha$ of $(H\otimes K)\otimes L$ onto $H\otimes(K\otimes L)$ with
   $\alpha((x\otimes y)\otimes z)=x\otimes(y\otimes z)$,

for all $x\in H$, $y\in K$, $z\in L$, and $c\in\mathbb{F}$.
:::

:::{prf:proof}
(1) and (2) are {prf:ref}`prop-elementary-tensors`(4) for the bilinear maps
$(x,y)\mapsto y\otimes x$, $(c,x)\mapsto cx$, and $(x,c)\mapsto cx$, whose values have dense linear
span; for instance $\langle cx,c'x'\rangle=c\overline{c'}\langle x,x'\rangle$.

(3) Let $z\in L$ be nonzero. The bilinear map $(x,y)\mapsto\|z\|^{-1}x\otimes(y\otimes z)$ satisfies
the hypothesis of {prf:ref}`prop-elementary-tensors`(4), since
$\langle x\otimes(y\otimes z),x'\otimes(y'\otimes z)\rangle
=\|z\|^2\langle x,x'\rangle\langle y,y'\rangle$. So there is a bounded operator $R_z$ from
$H\otimes K$ to $H\otimes(K\otimes L)$ with $R_z(x\otimes y)=x\otimes(y\otimes z)$; put $R_0=0$. The
map $b(u,z)=R_zu$ is bilinear on $(H\otimes K)\times L$,
since $R_{cz+z'}$ and $cR_z+R_{z'}$ agree on elementary tensors, and
$\langle b(u,z),b(u',z')\rangle=\langle u,u'\rangle\langle z,z'\rangle$ holds for elementary tensors
$u$ and $u'$, hence for all $u,u'\in H\otimes K$, both sides being linear and continuous in $u$ and
conjugate linear and continuous in $u'$. By {prf:ref}`prop-elementary-tensors`(2) and (4), $b$
defines a unitary operator $\alpha$, the values $x\otimes(y\otimes z)$ having dense linear span.
Uniqueness follows from {prf:ref}`prop-elementary-tensors`(3), as the vectors
$(x\otimes y)\otimes z$ have dense linear span.
:::

:::{prf:proposition} Orthonormal bases of a tensor product
:label: prop-tensor-orthonormal-basis

Let $H$ and $K$ be Hilbert spaces with orthonormal bases $(e_\alpha)_{\alpha\in A}$ and
$(f_\beta)_{\beta\in B}$.

1. $(e_\alpha\otimes f_\beta)_{(\alpha,\beta)\in A\times B}$ is an orthonormal basis of
   $H\otimes K$, and
   $\langle x\otimes y,e_\alpha\otimes f_\beta\rangle=\langle x,e_\alpha\rangle
   \langle y,f_\beta\rangle$ for $x\in H$ and $y\in K$.
1. The dimension of $H\otimes K$ is the product of the dimensions of $H$ and $K$.
1. There is a unitary operator of $\ell^2(A)\otimes\ell^2(B)$ onto $\ell^2(A\times B)$ that
   maps $a\otimes b$ to the family $(a_\alpha b_\beta)_{(\alpha,\beta)\in A\times B}$ for all
   $a\in\ell^2(A)$ and $b\in\ell^2(B)$.
:::

:::{prf:proof}
(1) The family is orthonormal ({prf:ref}`prop-tensor-product-inner-product`), and its linear
span is dense by {prf:ref}`prop-elementary-tensors`(2). The formula is the definition of the
inner product. (2) follows by counting. (3) For $a,a'\in\ell^2(A)$ and $b,b'\in\ell^2(B)$ the
families $(a_\alpha\overline{a'_\alpha})$ and $(b_\beta\overline{b'_\beta})$ are absolutely
summable, so
$$
\sum_{\alpha,\beta}a_\alpha b_\beta\overline{a'_\alpha b'_\beta}
=\Bigl(\sum_\alpha a_\alpha\overline{a'_\alpha}\Bigr)
\Bigl(\sum_\beta b_\beta\overline{b'_\beta}\Bigr)=\langle a,a'\rangle\langle b,b'\rangle;
$$
for $a=a'$ and $b=b'$ this shows that $(a_\alpha b_\beta)$ lies in $\ell^2(A\times B)$. So
$(a,b)\mapsto(a_\alpha b_\beta)$ is a bilinear map as in
{prf:ref}`prop-elementary-tensors`(4). Its values include the families that are $1$ at one point of $A\times B$ and $0$ elsewhere, whose
linear span is dense in $\ell^2(A\times B)$.
:::

:::{prf:proposition} Tensor products and Hilbert sums
:label: prop-tensor-hilbert-sum

Let $H$ and $K$ be Hilbert spaces and $(f_\beta)_{\beta\in B}$ an orthonormal basis of $K$.

1. The map $W\colon\ell^2(B,H)\to H\otimes K$, $W(x_\beta)_\beta=\sum_\beta x_\beta\otimes f_\beta$,
   is a unitary operator. So every $u\in H\otimes K$ is
   $u=\sum_{\beta\in B}x_\beta\otimes f_\beta$ for a unique family $(x_\beta)$ in $H$ with
   $\sum_\beta\|x_\beta\|^2<\infty$, and then $\|u\|^2=\sum_\beta\|x_\beta\|^2$ and
   $\langle x_\beta,x\rangle=\langle u,x\otimes f_\beta\rangle$ for $x\in H$.
1. $H\odot K=H\otimes K$ if and only if $H$ or $K$ is finite-dimensional.
:::

:::{prf:proof}
(1) For $\beta\in B$ the map $x\mapsto x\otimes f_\beta$ is a linear isometry of $H$ into
$H\otimes K$, so its range $M_\beta$ is a closed subspace; $M_\beta\perp M_\gamma$ for
$\beta\neq\gamma$, and the $M_\beta$ span a dense subspace by
{prf:ref}`prop-elementary-tensors`(2). So
{prf:ref}`prop-orthogonal-family`(3) shows that $W$ is an isometric isomorphism. For
$u=\sum_\gamma x_\gamma\otimes f_\gamma$ the inner product with $x\otimes f_\beta$ is
$\sum_\gamma\langle x_\gamma,x\rangle\langle f_\gamma,f_\beta\rangle=\langle x_\beta,x\rangle$.

(2) If $K$ is finite-dimensional, then $B$ is finite, and by (1) every element of $H\otimes K$ is a
finite sum of elementary tensors. If $H$ is finite-dimensional, the unitary operator of
$H\otimes K$ onto $K\otimes H$ that exchanges the factors
({prf:ref}`prop-tensor-canonical-unitaries`(1)) reduces the statement to this case. Suppose
that $H$ and $K$ are infinite-dimensional, let $(e_n)_{n\geq1}$ and $(g_n)_{n\geq1}$ be
orthonormal sequences in $H$ and $K$, for instance members of orthonormal bases
({prf:ref}`thm-orthonormal-basis-existence`). The vectors $e_n\otimes g_n$ are orthonormal
({prf:ref}`prop-tensor-product-inner-product`), so $u=\sum_n2^{-n}e_n\otimes g_n$ is a
convergent sum ({prf:ref}`thm-orthonormal-sets`(2)). If $u$ were a sum $\sum_{i=1}^mx_i\otimes y_i$, the
matrix with the entries $\langle u,e_n\otimes g_k\rangle
=\sum_{i=1}^m\langle x_i,e_n\rangle\langle y_i,g_k\rangle$, for $1\leq n,k\leq m+1$, would have
rank at most $m$; but it is diagonal with the nonzero entries $2^{-1},\dots,2^{-m-1}$. So $u$ does
not lie in $H\odot K$.
:::

:::{prf:theorem} Tensor product of bounded operators
:label: thm-tensor-product-operators

Let $H_1$, $H_2$, $K_1$, and $K_2$ be Hilbert spaces over $\mathbb{F}$, $S\in B(H_1,H_2)$, and
$T\in B(K_1,K_2)$. There is a unique bounded operator
$S\otimes T\in B(H_1\otimes K_1,H_2\otimes K_2)$, the *tensor product* of $S$ and $T$, with
$$
(S\otimes T)(x\otimes y)=Sx\otimes Ty\quad\text{for all }x\in H_1\text{ and }y\in K_1.
$$
Moreover $\|S\otimes T\|=\|S\|\,\|T\|$.
:::

:::{prf:proof}
Uniqueness is {prf:ref}`prop-elementary-tensors`(3). First let $K_1=K_2=K$ and $T=I$. Let
$(f_\beta)_{\beta\in B}$ be an orthonormal basis of $K$, and let $W_1$ and $W_2$ be the unitary
operators of $\ell^2(B,H_1)$ onto $H_1\otimes K$ and of $\ell^2(B,H_2)$ onto $H_2\otimes K$ of
{prf:ref}`prop-tensor-hilbert-sum`(1). The map
$S_B\colon\ell^2(B,H_1)\to\ell^2(B,H_2)$, $S_B(x_\beta)=(Sx_\beta)$, is linear, and
$\sum_\beta\|Sx_\beta\|^2\leq\|S\|^2\sum_\beta\|x_\beta\|^2$, so $\|S_B\|\leq\|S\|$. Put
$S\otimes I=W_2S_BW_1^{-1}$, so that $\|S\otimes I\|\leq\|S\|$. For $x\in H_1$ and $\beta\in B$ the
family with $x$ at $\beta$ and $0$ elsewhere shows that $(S\otimes I)(x\otimes f_\beta)
=Sx\otimes f_\beta$. For fixed $x$ both sides of $(S\otimes I)(x\otimes y)=Sx\otimes y$ are linear
and continuous in $y\in K$ ({prf:ref}`prop-elementary-tensors`(1)), and they agree for
$y=f_\beta$, so they agree for every $y$.

Exchanging the factors ({prf:ref}`prop-tensor-canonical-unitaries`(1)), one obtains in the
same way an operator $I\otimes T\in B(H\otimes K_1,H\otimes K_2)$ for every Hilbert space $H$, with
$(I\otimes T)(x\otimes y)=x\otimes Ty$ and $\|I\otimes T\|\leq\|T\|$. In general let
$S\otimes T=(I\otimes T)(S\otimes I)$, with $S\otimes I\in B(H_1\otimes K_1,H_2\otimes K_1)$ and
$I\otimes T\in B(H_2\otimes K_1,H_2\otimes K_2)$. Then $(S\otimes T)(x\otimes y)=Sx\otimes Ty$ and
$\|S\otimes T\|\leq\|S\|\,\|T\|$. Finally, for $x\in H_1$ and $y\in K_1$ with $\|x\|\leq1$ and
$\|y\|\leq1$, $\|Sx\|\,\|Ty\|=\|(S\otimes T)(x\otimes y)\|\leq\|S\otimes T\|$, and the supremum over
$x$ and $y$ gives $\|S\|\,\|T\|\leq\|S\otimes T\|$.
:::

:::{prf:proposition} Rules for tensor products of operators
:label: prop-tensor-operator-rules

Let $H_1$, $H_2$, $H_3$, $K_1$, $K_2$, and $K_3$ be Hilbert spaces over $\mathbb{F}$,
$S\in B(H_1,H_2)$, and $T\in B(K_1,K_2)$.

1. $S\otimes T$ is linear in $S$ and in $T$, and $S\otimes T=0$ if and only if $S=0$ or $T=0$.
1. $(S'\otimes T')(S\otimes T)=(S'S)\otimes(T'T)$ for $S'\in B(H_2,H_3)$ and
   $T'\in B(K_2,K_3)$, and the tensor product of the identities of $H_1$ and $K_1$ is the identity
   of $H_1\otimes K_1$. In particular $(S\otimes T)^n=S^n\otimes T^n$ if $H_1=H_2$, $K_1=K_2$, and
   $n\geq0$, and $S\otimes T=(S\otimes I)(I\otimes T)=(I\otimes T)(S\otimes I)$, where $I$ is the
   identity of the space in question.
1. $(S\otimes T)^*=S^*\otimes T^*$.
1. If $S$ and $T$ are invertible, then so is $S\otimes T$, and
   $(S\otimes T)^{-1}=S^{-1}\otimes T^{-1}$.
1. $\theta_{x,w}\otimes\theta_{y,z}=\theta_{x\otimes y,\,w\otimes z}$ for the rank-one operators
   ({prf:ref}`def-rank-one-operator`) of $x\in H_2$, $w\in H_1$, $y\in K_2$, and $z\in K_1$.
:::

:::{prf:proof}
By {prf:ref}`prop-elementary-tensors`(3), two bounded operators on $H_1\otimes K_1$ are equal
if they agree on elementary tensors. This gives the linearity in (1), for instance
$((S+S')\otimes T)(x\otimes y)=Sx\otimes Ty+S'x\otimes Ty$, and the formulas of (2), and (5), as
$(\theta_{x,w}\otimes\theta_{y,z})(a\otimes c)=\langle a,w\rangle\langle c,z\rangle x\otimes y
=\langle a\otimes c,w\otimes z\rangle x\otimes y$. The second statement of (1) follows from
$\|S\otimes T\|=\|S\|\,\|T\|$ ({prf:ref}`thm-tensor-product-operators`). (3) For $x\in H_1$,
$y\in K_1$, $x'\in H_2$, and $y'\in K_2$,
$$
\langle(S\otimes T)(x\otimes y),x'\otimes y'\rangle=\langle Sx,x'\rangle\langle Ty,y'\rangle
=\langle x,S^*x'\rangle\langle y,T^*y'\rangle
=\langle x\otimes y,(S^*\otimes T^*)(x'\otimes y')\rangle,
$$
so $(S\otimes T)^*(x'\otimes y')=(S^*\otimes T^*)(x'\otimes y')$ by
{prf:ref}`prop-elementary-tensors`(3), and the two operators are equal. (4) By (2) the
products of $S\otimes T$ and $S^{-1}\otimes T^{-1}$, in both orders, are identities.
:::

:::{prf:proposition} Isometries, projections, and positive operators
:label: prop-tensor-operator-classes

Let $H$, $H'$, $K$, and $K'$ be Hilbert spaces over $\mathbb{F}$.

1. If $S\in B(H,H')$ and $T\in B(K,K')$ are isometries, then so is $S\otimes T$, and if they are
   unitary operators of $H$ onto $H'$ and of $K$ onto $K'$, then $S\otimes T$ is a unitary operator
   of $H\otimes K$ onto $H'\otimes K'$.
1. If $S\in B(H)$ and $T\in B(K)$ are both self-adjoint, both normal, or both positive, then so
   is $S\otimes T$. If $0\leq S\leq S'$ in $B(H)$ and $0\leq T\leq T'$ in $B(K)$, then
   $S\otimes T\leq S'\otimes T'$.
1. Let $M\subseteq H$ and $N\subseteq K$ be closed subspaces, with orthogonal projections $P_M$
   and $P_N$. The tensor product of the inclusions is an isometry of the Hilbert space $M\otimes N$
   into $H\otimes K$, whose range is the closed linear span of $\{x\otimes y:x\in M,\ y\in N\}$, and
   $P_M\otimes P_N$ is the orthogonal projection of $H\otimes K$ onto this range.
:::

:::{prf:proof}
(1) $S\in B(H,H')$ is an isometry if and only if $S^*S=I$
({prf:ref}`prop-isometries-unitaries`(2)). So if $S$ and $T$ are isometries,
$(S\otimes T)^*(S\otimes T)=S^*S\otimes T^*T=I$ ({prf:ref}`prop-tensor-operator-rules`). If
they are moreover surjective, the range of $S\otimes T$ is closed, since $S\otimes T$ is an
isometry, and contains all elementary tensors, so it is $H'\otimes K'$.

(2) The first two cases follow from $(S\otimes T)^*=S^*\otimes T^*$ and the rule for products. Let
$S$ and $T$ be positive. Then $S\otimes T$ is self-adjoint, and by continuity it suffices to show
$\langle(S\otimes T)u,u\rangle\geq0$ for $u=\sum_{i=1}^mx_i\otimes y_i$ in $H\odot K$. Let $N$ be the
span of $y_1,\dots,y_m$ and $P$ the orthogonal projection onto $N$. The restriction of $PT$ to $N$
is a positive linear map of the finite-dimensional space $N$ into itself, so $N$ has an orthonormal
basis $g_1,\dots,g_n$ with $\langle Tg_k,g_l\rangle=\langle PTg_k,g_l\rangle=t_k\delta_{kl}$ and
$t_k\geq0$ ({prf:ref}`thm-finite-dimensional-spectral-theorem`). Writing the $y_i$ in this basis,
one gets $u=\sum_kz_k\otimes g_k$ with $z_k\in H$, and
$$
\langle(S\otimes T)u,u\rangle=\sum_{k,l}\langle Sz_k,z_l\rangle\langle Tg_k,g_l\rangle
=\sum_kt_k\langle Sz_k,z_k\rangle\geq0.
$$
For the last statement,
$S'\otimes T'-S\otimes T=(S'-S)\otimes T'+S\otimes(T'-T)$ is a sum of positive operators, since
$T'\geq T\geq0$.

(3) The inclusions are isometries, so by (1) their tensor product is an isometry; its range is
closed and is the closed linear span of the vectors $x\otimes y$ with $x\in M$ and $y\in N$. By
{prf:ref}`prop-tensor-operator-rules`, $P_M\otimes P_N$ is self-adjoint and equal to its
square, so it is the orthogonal projection onto its range
({prf:ref}`prop-projections`(2)). The range is closed, contains $x\otimes y$ for $x\in M$
and $y\in N$, and is contained in the closed linear span of these vectors, because the values
$P_Mx\otimes P_Ny$ on elementary tensors are such vectors.
:::

:::{prf:proposition} Tensor products as matrices of operators
:label: prop-tensor-operator-matrices

Let $H$ and $K$ be Hilbert spaces, $(f_\beta)_{\beta\in B}$ an orthonormal basis of $K$, and $W$ the
unitary operator of $\ell^2(B,H)$ onto $H\otimes K$ with
$W(x_\beta)=\sum_\beta x_\beta\otimes f_\beta$. Let $S\in B(H)$ and $T\in B(K)$, and put
$t_{\beta\gamma}=\langle Tf_\gamma,f_\beta\rangle$.

1. For $(x_\beta)\in\ell^2(B,H)$, the $\beta$th coordinate of $W^*(S\otimes T)W(x_\beta)$ is
   $\sum_{\gamma\in B}t_{\beta\gamma}Sx_\gamma$, a convergent sum. In particular
   $W^*(S\otimes I)W(x_\beta)=(Sx_\beta)$; the operator $S\otimes I$ is called the
   *amplification* of $S$.
1. If $(e_\alpha)_{\alpha\in A}$ is an orthonormal basis of $H$, then
   $\langle(S\otimes T)(e_{\alpha'}\otimes f_\gamma),e_\alpha\otimes f_\beta\rangle
   =\langle Se_{\alpha'},e_\alpha\rangle\langle Tf_\gamma,f_\beta\rangle$ for
   $\alpha,\alpha'\in A$ and $\beta,\gamma\in B$.
:::

:::{prf:proof}
(1) Let $u=W(x_\beta)=\sum_\gamma x_\gamma\otimes f_\gamma$ and $\beta\in B$. The map
$R\colon H\to H\otimes K$, $Rx=x\otimes f_\beta$, is an isometry, and by
{prf:ref}`prop-tensor-hilbert-sum`(1) the $\beta$th coordinate of $W^*v$ is $R^*v$ for every
$v\in H\otimes K$. For $x\in H$ and $y\in K$, $R^*(x\otimes y)=\langle y,f_\beta\rangle x$. Since
$R^*(S\otimes T)$ is bounded, it may be applied to the sum $u$ term by term, and
$R^*(S\otimes T)(x_\gamma\otimes f_\gamma)=\langle Tf_\gamma,f_\beta\rangle Sx_\gamma$. For $T=I$
this is $Sx_\beta$ for $\gamma=\beta$ and $0$ otherwise. (2) is the formula
$\langle Sx\otimes Ty,x'\otimes y'\rangle=\langle Sx,x'\rangle\langle Ty,y'\rangle$.
:::

:::{prf:corollary} Kronecker product
:label: cor-kronecker-product

Let $H$, $H'$, $K$, and $K'$ be finite-dimensional Hilbert spaces over $\mathbb{F}$ with orthonormal
bases $(e_j)$, $(e'_i)$, $(f_l)$, and $(f'_k)$, and let $S\colon H\to H'$ and $T\colon K\to K'$ be
linear maps with the matrices $s_{ij}=\langle Se_j,e'_i\rangle$ and
$t_{kl}=\langle Tf_l,f'_k\rangle$. Then $H\otimes K=H\odot K$, and in the orthonormal bases
$(e_j\otimes f_l)$ and $(e'_i\otimes f'_k)$ the matrix of $S\otimes T$ has the entry
$s_{ij}t_{kl}$ in the row $(i,k)$ and the column $(j,l)$. This matrix is the *Kronecker product* of the matrices of $S$ and $T$.
:::

:::{prf:proof}
$H\otimes K=H\odot K$ by {prf:ref}`prop-tensor-hilbert-sum`(2), the two families are
orthonormal bases by {prf:ref}`prop-tensor-orthonormal-basis`(1), and
$\langle(S\otimes T)(e_j\otimes f_l),e'_i\otimes f'_k\rangle
=\langle Se_j,e'_i\rangle\langle Tf_l,f'_k\rangle$.
:::

:::{prf:proposition} Independence of tensor products of operators
:label: prop-tensor-operators-independent

Let $H$, $H'$, $K$, and $K'$ be Hilbert spaces over $\mathbb{F}$, let
$S_1,\dots,S_n\in B(H,H')$, and let $T_1,\dots,T_n\in B(K,K')$ be linearly independent. If
$\sum_{i=1}^nS_i\otimes T_i=0$, then $S_1=\cdots=S_n=0$. Consequently the linear map of the
algebraic tensor product $B(H,H')\odot B(K,K')$ into $B(H\otimes K,H'\otimes K')$ that sends the
elementary tensor of $S$ and $T$ to the operator $S\otimes T$ is injective.
:::

:::{prf:proof}
Let $x\in H$ and $x'\in H'$. For all $y\in K$ and $y'\in K'$,
$$
0=\Bigl\langle\sum_i(S_i\otimes T_i)(x\otimes y),x'\otimes y'\Bigr\rangle
=\Bigl\langle\sum_i\langle S_ix,x'\rangle T_iy,y'\Bigr\rangle,
$$
so $\sum_i\langle S_ix,x'\rangle T_i=0$, and $\langle S_ix,x'\rangle=0$ for every $i$ by linear
independence. As $x$ and $x'$ are arbitrary, $S_i=0$ for every $i$. Every element of the algebraic
tensor product is a sum $\sum_{i=1}^nS_i\otimes T_i$ with linearly independent $T_i$, so the map
is injective.
:::

% history

The tensor product of Hilbert spaces is the subject of the second chapter of the first paper of
Murray and von Neumann on rings of operators, of 1936, where it is called the direct product. They
obtain it as a completion, show that the products of the members of complete orthonormal sets form a
complete orthonormal set (Lemma 2.2.1 of {cite}`MurrayvonNeumann1936`), extend an operator on a factor to
the product, and prove that this respects adjoints, sums, and products
(Lemmas 2.3.1 to 2.3.4 of {cite}`MurrayvonNeumann1936`). They also write the operators on the product as
matrices whose entries are operators on one factor (Section 2.4 of {cite}`MurrayvonNeumann1936`). Von
Neumann extended the construction to infinitely many factors in 1938 {cite:p}`vonNeumann1938Products`.

The text follows the books of Davidson (Section 10.8 of {cite}`Davidson2025`), Weidmann
(Sections 3.4 and 8.5 of {cite}`Weidmann1980`), and Blackadar
(Sections I.1.4, I.2.5, and I.5.1 of {cite}`Blackadar2006`). The formula for the norm is proved as in the book of
Davidson, by means of the operators $S\otimes I$. Weidmann treats the tensor products of unbounded
operators as well.

% formalisation-note

The algebraic part of this page is formalised in Mathlib, in the file
`Mathlib/Analysis/InnerProductSpace/TensorProduct.lean` (by Monica Omar), and the Kronecker
product in `Mathlib/LinearAlgebra/TensorProduct/Matrix.lean` (by Eric Wieser). Mathlib works with inner
product spaces that need not be complete and with their algebraic tensor product, with the inner
product of {prf:ref}`prop-tensor-product-inner-product`, and does not complete it: its
operator `TensorProduct.mapL` is a bounded operator between algebraic tensor products, for
which it proves the inequality $\|S\otimes T\|\leq\|S\|\,\|T\|$. When one of the factors is
finite-dimensional the algebraic tensor product of Hilbert spaces is complete
({prf:ref}`prop-tensor-hilbert-sum`(2)), and Mathlib's operators are those of this page. Tau
Ceti works with the completion of the algebraic tensor product, which is the Hilbert tensor
product of this page. For it, the orthonormal bases, the canonical unitary operators, and
the tensor product of bounded operators with its norm, products, and adjoints are linked to
Tau Ceti, to the files `Completion.lean` and `HilbertBasis.lean` of the directory
`TauCeti/Analysis/InnerProductSpace/TensorProduct`; `Equiv.lean` and `HilbertSum.lean` of
the directory `TauCeti/Analysis/InnerProductSpace/TensorProduct/Completion`; and
`TauCeti/Analysis/CStarAlgebra/SpatialNorm.lean`.
