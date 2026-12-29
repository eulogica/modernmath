(sec-segre-and-veronese-embeddings)=
# Segre and Veronese embeddings

The Segre embedding makes the product of two projective spaces a closed subset of a projective space, and the Veronese embedding of degree $d$ makes the
hypersurfaces of degree $d$ in a projective space hyperplane sections. The first one takes two points $[x]$ and $[y]$ to the class of the matrix with the entries $x_iy_j$. The
second one takes the point $[x]$ to the point whose coordinates are the values of all monomials of degree $d$ at $x$. For example, the points $[x_0y_0,x_0y_1,x_1y_0,x_1y_1]$ form the quadric surface in
$\mathbb{P}^3$ with the equation $Z_{00}Z_{11}=Z_{01}Z_{10}$, and the points $[s^3,s^2t,st^2,t^3]$ form the twisted cubic.

This page contains the Segre map ({prf:ref}`def-segre-map`), the theorem that it is a closed embedding ({prf:ref}`thm-segre-embedding`), products of projective varieties
({prf:ref}`cor-products-of-projective-varieties`), and the closed subsets of products ({prf:ref}`prop-closed-subsets-of-products-with-projective-spaces`); the Veronese
map ({prf:ref}`def-veronese-map`), its embedding theorem ({prf:ref}`thm-veronese-embedding`), and hyperplane sections
({prf:ref}`cor-hypersurface-sections-as-hyperplane-sections`); the homogeneous ideals of both kinds of varieties
({prf:ref}`prop-ideals-of-segre-and-veronese-varieties`); the quadric surface ({prf:ref}`ex-quadric-surface`); rational normal curves
({prf:ref}`def-rational-normal-curve` and {prf:ref}`thm-rational-normal-curves`), in particular the twisted cubic ({prf:ref}`ex-twisted-cubic`); the
Veronese surface and conics ({prf:ref}`ex-veronese-surface-and-conics`); and the dual projective space with the incidence variety
({prf:ref}`def-incidence-variety` and {prf:ref}`prop-incidence-variety`).

**Conventions.** On this page $k$ is an algebraically closed field. The notation for projective varieties is that of [](#sec-projective-varieties). Products are products of varieties
({prf:ref}`thm-products-of-prevarieties`). A morphism $\varphi\colon X\to Y$ of varieties is a *closed embedding* if $\varphi(X)$ is closed in $Y$ and $\varphi$ is an isomorphism from
$X$ to the closed subvariety $\varphi(X)$. The standard basis of $k^{n+1}$ is written $e_0,\dots,e_n$.

(sec-segre-embedding)=
## The Segre embedding

:::{prf:definition} Segre map
:label: def-segre-map

Let $m,n\geq0$ and $N=(m+1)(n+1)-1$. We write the points of $\mathbb{P}^N$ as the classes $[z]$ of matrices $z=(z_{ij})\neq0$ with $0\leq i\leq m$ and $0\leq j\leq n$, and
$Z_{ij}$ for the corresponding variables. The *Segre map* is the map
$$
\sigma\colon\mathbb{P}^m\times\mathbb{P}^n\to\mathbb{P}^N,\qquad([x],[y])\mapsto[(x_iy_j)_{i,j}].
$$
Its image $\Sigma_{m,n}$ is called a *Segre variety*.
:::

The map is well defined, because $x_iy_j\neq0$ for some $i$ and $j$, and other representatives of $[x]$ and $[y]$ change the matrix by a factor in $k^\times$.

:::{prf:theorem} Segre embedding
:label: thm-segre-embedding

1. The Segre variety $\Sigma_{m,n}$ consists of the classes of the matrices of rank $1$. It is the set of the common zeros of the $2\times2$ minors
   $Z_{ij}Z_{rs}-Z_{is}Z_{rj}$.
1. The Segre map is a closed embedding. For $0\leq i\leq m$ and $0\leq j\leq n$ we have $\sigma^{-1}(D_+(Z_{ij}))=D_+(X_i)\times D_+(Y_j)$, and on $\Sigma_{m,n}\cap D_+(Z_{ij})$ the
   inverse map takes $[z]$ to the pair of the points $[z_{0j},\dots,z_{mj}]$ and $[z_{i0},\dots,z_{in}]$ that are given by a column and a row of $z$.

:::

:::{prf:proof}
(1) The matrix $(x_iy_j)$ has rank $1$, because its rows are multiples of $y$ and it is not $0$. Conversely let $z$ have rank $1$, and let $y$ be a row of $z$ that is not $0$. Every row
of $z$ is $x_iy$ for some $x_i\in k$, and $x\neq0$. So $[z]=\sigma([x],[y])$. A matrix $z\neq0$ has rank $1$ if and only if all its $2\times2$ minors are $0$, by {prf:ref}`prop-rank-and-minors`.

(2) The equality for the preimage is clear. On the open set $D_+(X_i)\times D_+(Y_j)$ the map $\sigma$ is given by the functions $(x_a/x_i)(y_b/y_j)$. They are regular because the projections are morphisms, and one of them
is the constant $1$. By {prf:ref}`prop-morphisms-to-projective-spaces`(1) $\sigma$ is a morphism to $\mathbb{P}^N$, and hence also to $\Sigma_{m,n}$. On $\Sigma_{m,n}\cap D_+(Z_{ij})$ the
stated map $\tau$ is a morphism by the same proposition, since $z_{ij}\neq0$ is an entry of the column and of the row. For $z=(x_ay_b)$ with $x_iy_j\neq0$ the column is $y_jx$ and the row is $x_iy$. So
$\tau$ and the restriction of $\sigma$ are inverse to each other. The sets $D_+(Z_{ij})$ cover $\mathbb{P}^N$. By {prf:ref}`prop-induced-functions`(4) $\sigma$ is an isomorphism from
$\mathbb{P}^m\times\mathbb{P}^n$ to $\Sigma_{m,n}$, which is closed by (1).
:::

:::{prf:corollary} Products of projective varieties
:label: cor-products-of-projective-varieties

The product of two projective varieties is a projective variety. The product of two quasi-projective varieties is a quasi-projective variety.
:::

:::{prf:proof}
Let $X\subseteq\mathbb{P}^m$ and $Y\subseteq\mathbb{P}^n$ be closed, or locally closed. By {prf:ref}`thm-products-of-prevarieties`(2) the same is true for $X\times Y$ in $\mathbb{P}^m\times\mathbb{P}^n$, and
the product has the induced structure. So $\sigma$ gives an isomorphism from $X\times Y$ to a subset of $\mathbb{P}^N$ that is closed, or locally closed.
:::

A polynomial $F\in k[X_0,\dots,X_m,Y_0,\dots,Y_n]$ is *bihomogeneous* of bidegree $(d,e)$ if all its monomials have the degree $d$ in $X_0,\dots,X_m$ and the degree $e$ in $Y_0,\dots,Y_n$. The condition
$F(x,y)=0$ then depends only on the points $[x]$ and $[y]$. In the same way, let $Y$ be an affine variety and let $F=\sum_\alpha f_\alpha X^\alpha$ be a homogeneous polynomial in $X_0,\dots,X_m$ with coefficients
$f_\alpha\in k[Y]$. Then a point $([x],y)$ of $\mathbb{P}^m\times Y$ is a zero of $F$ if $\sum_\alpha f_\alpha(y)x^\alpha=0$.

:::{prf:proposition} Closed subsets of products with projective spaces
:label: prop-closed-subsets-of-products-with-projective-spaces

1. The closed subsets of $\mathbb{P}^m\times\mathbb{P}^n$ are the sets of the common zeros of finite sets of bihomogeneous polynomials in $k[X_0,\dots,X_m,Y_0,\dots,Y_n]$.
1. Let $Y$ be an affine variety. The closed subsets of $\mathbb{P}^m\times Y$ are the sets of the common zeros of finite sets of homogeneous polynomials in $k[Y][X_0,\dots,X_m]$.

:::

:::{prf:proof}
Let $F$ be bihomogeneous of bidegree $(d,e)$. On the open set $D_+(X_i)\times D_+(Y_j)$ the zeros of $F$ are the zeros of the function $F(x,y)/(x_i^dy_j^e)$. It is a polynomial in the regular functions $x_a/x_i$ and
$y_b/y_j$, so it is regular, and the set of its zeros is closed. Hence the set of the zeros of $F$ is closed. The argument for (2) is the same, with the functions $F(x,y)/x_i^d$ on $D_+(X_i)\times Y$.

(1) Let $Z\subseteq\mathbb{P}^m\times\mathbb{P}^n$ be closed. By {prf:ref}`thm-segre-embedding` $\sigma(Z)$ is closed in $\mathbb{P}^N$. By {prf:ref}`thm-hilbert-basis` it is the set of the
common zeros of finitely many homogeneous polynomials $G_1,\dots,G_r$ in the variables $Z_{ij}$. So $Z$ is the set of the common zeros of the bihomogeneous polynomials that arise from $G_1,\dots,G_r$ by the substitution $Z_{ij}=X_iY_j$.

(2) We can assume that $Y$ is a closed subset of $\mathbb{A}^n$, and we regard $\mathbb{A}^n$ as the open subset $D_+(Y_0)$ of $\mathbb{P}^n$. Let $Z$ be closed in $\mathbb{P}^m\times Y$, and let $\overline Z$ be its closure in
$\mathbb{P}^m\times\mathbb{P}^n$. Then $Z=\overline Z\cap(\mathbb{P}^m\times Y)$. By (1) $\overline Z$ is the set of the common zeros of bihomogeneous polynomials $F_1,\dots,F_r$. The polynomials
$F_l(X_0,\dots,X_m,1,Y_1,\dots,Y_n)$ are homogeneous in $X_0,\dots,X_m$, their coefficients define elements of $k[Y]$, and $Z$ is the set of their common zeros.
:::

(sec-veronese-embedding)=
## The Veronese embedding

For $\alpha=(\alpha_0,\dots,\alpha_n)$ with integers $\alpha_i\geq0$ let $|\alpha|=\alpha_0+\dots+\alpha_n$ and $T^\alpha=T_0^{\alpha_0}\cdots T_n^{\alpha_n}$. The number of the $\alpha$ with
$|\alpha|=d$ is $\binom{n+d}{n}$.

:::{prf:definition} Veronese map
:label: def-veronese-map

Let $n\geq0$, $d\geq1$, and $N=\binom{n+d}{n}-1$. We write the points of $\mathbb{P}^N$ as classes $[z]$ of families $z=(z_\alpha)_{|\alpha|=d}$, and $Z_\alpha$ for the corresponding
variables. The *Veronese map* of degree $d$ is the map
$$
\nu_d\colon\mathbb{P}^n\to\mathbb{P}^N,\qquad[x]\mapsto[(x^\alpha)_{|\alpha|=d}].
$$
Its image $V_{n,d}$ is called a *Veronese variety*. The *Veronese matrix* is the matrix $(Z_{\gamma+e_i})$ with the rows $i=0,\dots,n$ and with one column for every $\gamma$ with $|\gamma|=d-1$.
:::

The map is well defined, because one of the numbers $x_i^d$ is not $0$, and the factor $c$ in $[cx]=[x]$ changes the family by the factor $c^d$. The map $\nu_1$ is the identity map. For $n=1$, with the notation $Z_j$ for the
variable that belongs to $T_0^{d-j}T_1^j$, the Veronese matrix has the rows $(Z_0,\dots,Z_{d-1})$ and $(Z_1,\dots,Z_d)$.

:::{prf:theorem} Veronese embedding
:label: thm-veronese-embedding

1. The Veronese variety $V_{n,d}$ is the set of the common zeros of the $2\times2$ minors $Z_{\gamma+e_i}Z_{\delta+e_j}-Z_{\gamma+e_j}Z_{\delta+e_i}$ of the Veronese matrix, with
   $|\gamma|=|\delta|=d-1$. It is not contained in a hyperplane of $\mathbb{P}^N$.
1. The Veronese map is a closed embedding. For $0\leq i\leq n$ the inverse map takes $[z]\in V_{n,d}$ with $z_{de_i}\neq0$ to the point $[z_{(d-1)e_i+e_0},\dots,z_{(d-1)e_i+e_n}]$.

:::

:::{prf:proof}
(1) The points of $V_{n,d}$ are zeros of the minors, because $x^{\gamma+e_i}x^{\delta+e_j}=x_ix_jx^{\gamma+\delta}$ is symmetric in $i$ and $j$. Conversely let $[z]$ be a zero of the minors. Among all pairs $(\alpha,i)$
with $z_\alpha\neq0$ we choose one for which $\alpha_i$ is maximal. Then $\alpha_i\geq1$. Suppose that $\alpha_i<d$. There is an index $j\neq i$ with $\alpha_j\geq1$. The minor for $\gamma=\alpha-e_i$ and $\delta=\alpha-e_j$
gives $z_\alpha^2=z_{\alpha-e_i+e_j}z_{\alpha-e_j+e_i}$. So $z_{\alpha-e_j+e_i}\neq0$, which contradicts the choice of $(\alpha,i)$. Hence $\alpha=de_i$, and $z_{de_i}\neq0$.

We can assume that $z_{de_i}=1$. Let $x_j=z_{(d-1)e_i+e_j}$ for $0\leq j\leq n$, so that $x_i=1$. We show that $z_\alpha=x^\alpha$ for all $\alpha$, by induction on $d-\alpha_i$. This is clear for $\alpha=de_i$. If
$\alpha_i<d$, then we choose $j\neq i$ with $\alpha_j\geq1$. The minor for $\gamma=(d-1)e_i$ and $\delta=\alpha-e_j$ gives $z_{de_i}z_\alpha=z_{(d-1)e_i+e_j}z_{\alpha-e_j+e_i}$. By the induction hypothesis the right
side is $x_jx^{\alpha-e_j+e_i}=x^\alpha$. So $[z]=\nu_d([x])$.

If a hyperplane with the equation $\sum_\alpha a_\alpha Z_\alpha=0$ contains $V_{n,d}$, then the polynomial $\sum_\alpha a_\alpha T^\alpha$ has the value $0$ everywhere. As $k$ is infinite, it is $0$, and all $a_\alpha$ are $0$.

(2) The map $\nu_d$ is a morphism by {prf:ref}`prop-morphisms-to-projective-spaces`(2). As we have seen in (1), the open sets $D_+(Z_{de_i})$ cover $V_{n,d}$. The preimage of $D_+(Z_{de_i})$ is $D_+(T_i)$. The map
$[z]\mapsto[z_{(d-1)e_i+e_0},\dots,z_{(d-1)e_i+e_n}]$ is a morphism on $V_{n,d}\cap D_+(Z_{de_i})$. It takes $\nu_d([x])$ to $[x_i^{d-1}x]=[x]$. So it is inverse to the restriction of $\nu_d$, and $\nu_d$ is an
isomorphism from $\mathbb{P}^n$ to $V_{n,d}$ by {prf:ref}`prop-induced-functions`(4).
:::

:::{prf:corollary} Hypersurface sections as hyperplane sections
:label: cor-hypersurface-sections-as-hyperplane-sections

Let $d\geq1$. For a homogeneous polynomial $F=\sum_{|\alpha|=d}a_\alpha T^\alpha$ let $L_F=\sum_\alpha a_\alpha Z_\alpha$, and for $F\neq0$ let $H_F\subseteq\mathbb{P}^N$ be the hyperplane with the equation $L_F=0$. Let $X$ be a
closed subset of $\mathbb{P}^n$.

1. We have $\nu_d(X\cap\mathcal{V}_+(F))=\nu_d(X)\cap H_F$ for $F\neq0$. Every hyperplane of $\mathbb{P}^N$ is $H_F$ for some $F\neq0$, and $F$ is determined by it up to a factor in $k^\times$.
1. The affine variety $X\setminus\mathcal{V}_+(F)$ is isomorphic to the closed subset $\nu_d(X)\setminus H_F$ of the affine space $\mathbb{P}^N\setminus H_F\cong\mathbb{A}^N$.
1. Let $F_0,\dots,F_r$ be homogeneous polynomials of degree $d$ without common zeros in $X$. Then the morphism $X\to\mathbb{P}^r$, $x\mapsto[F_0(x),\dots,F_r(x)]$, is the composite of $\nu_d$ and of the map
   $z\mapsto[L_{F_0}(z),\dots,L_{F_r}(z)]$, which is given by linear forms.

:::

:::{prf:proof}
We have $L_F((x^\alpha)_\alpha)=F(x)$. This gives (1) and (3), and it shows that $\nu_d$ maps $X\setminus\mathcal{V}_+(F)$ onto $\nu_d(X)\setminus H_F$. By {prf:ref}`thm-veronese-embedding` this map is an
isomorphism, and $\nu_d(X)$ is closed in $\mathbb{P}^N$. A linear change of the coordinates takes $H_F$ to a hyperplane with the equation $Z_\alpha=0$ ({prf:ref}`prop-linear-subspaces-and-projections`(1)), whose complement is isomorphic to
$\mathbb{A}^N$ by {prf:ref}`prop-affine-charts`(1).
:::

This corollary gives another proof that the complements of hypersurfaces are affine ({prf:ref}`thm-principal-open-subsets-of-projective-varieties`).

:::{prf:proposition} Homogeneous ideals of Segre and Veronese varieties
:label: prop-ideals-of-segre-and-veronese-varieties

1. The kernel of the homomorphism of algebras
   $\theta\colon k[Z_{ij}:0\leq i\leq m,\ 0\leq j\leq n]\to k[X_0,\dots,X_m,Y_0,\dots,Y_n]$ with $\theta(Z_{ij})=X_iY_j$ is the homogeneous ideal $\mathcal{I}_+(\Sigma_{m,n})$. It is generated by the $2\times2$ minors of the
   matrix $(Z_{ij})$. So the homogeneous coordinate ring of $\Sigma_{m,n}$ is isomorphic to the subring of $k[X_0,\dots,X_m,Y_0,\dots,Y_n]$ that is spanned by the monomials whose degree in $X_0,\dots,X_m$ is equal to
   their degree in $Y_0,\dots,Y_n$.
1. The kernel of the homomorphism of algebras $\theta\colon k[Z_\alpha:|\alpha|=d]\to k[T_0,\dots,T_n]$ with $\theta(Z_\alpha)=T^\alpha$ is the homogeneous ideal $\mathcal{I}_+(V_{n,d})$. It is generated by the
   $2\times2$ minors of the Veronese matrix. So the homogeneous coordinate ring of $V_{n,d}$ is isomorphic to the Veronese subring $k[T_0,\dots,T_n]^{(d)}$.

:::

:::{prf:proof}
In both cases let $J$ be the ideal that is generated by the minors. It is contained in $\ker\theta$. We show that two monomials $u$ and $v$ in the variables of the domain with $\theta(u)=\theta(v)$ satisfy $u-v\in J$. Then
$\ker\theta=J$. Indeed, let $f\in\ker\theta$. We choose one monomial $u_w$ in every nonempty set $\{u:\theta(u)=w\}$, where $w$ is a monomial. Modulo $J$ the polynomial $f$ is congruent to a sum $\sum_wc_wu_w$ with $c_w\in k$. Its image is
$\sum_wc_ww=0$. So all $c_w$ are $0$, and $f\in J$.

(1) Let $u=Z_{i_1j_1}\cdots Z_{i_rj_r}$. Modulo $J$ the product $Z_{i_aj_a}Z_{i_bj_b}$ is congruent to $Z_{i_aj_b}Z_{i_bj_a}$. So the class of $u$ does not change if two of the second indices are exchanged, and hence it does not change
if the second indices are permuted in any way. If $\theta(u)=\theta(v)$, then $v$ also has degree $r$, and the first indices of $v$ are those of $u$ in some order, and the same is true for the second indices. We order the factors of $v$ such that the first indices are
$i_1,\dots,i_r$. Then $u$ and $v$ differ by a permutation of the second indices.

(2) We describe a variable $Z_\alpha$ by a list of $d$ indices, in which every $i$ occurs $\alpha_i$ times. The order in the list does not matter. A monomial $u$ of degree $r$ is given by $r$ such lists. The congruence
$Z_{\gamma+e_i}Z_{\delta+e_j}\equiv Z_{\gamma+e_j}Z_{\delta+e_i}$ modulo $J$ says that the class of $u$ does not change if an index in one list is exchanged with an index in another list. So the class depends only on the number of
times that every index occurs in all lists together. These numbers are the exponents of $\theta(u)$.

It remains to compare $\ker\theta$ with the homogeneous ideals. The ideal $\mathcal{I}_+(\Sigma_{m,n})$ is the ideal of the polynomials that vanish on the affine cone over $\Sigma_{m,n}$ ({prf:ref}`prop-affine-cones`(2)). This cone consists of the matrices
$(x_iy_j)$ with $x\in k^{m+1}$ and $y\in k^{n+1}$. So a polynomial $f$ is in the ideal if and only if $\theta(f)$ vanishes at all points $(x,y)$, that is, if $\theta(f)=0$. The cone over $V_{n,d}$ consists of the families
$(x^\alpha)_\alpha$ with $x\in k^{n+1}$, because every element of $k$ is a $d$-th power, and the same argument applies. The coordinate rings are therefore the images of the homomorphisms $\theta$.
:::

(sec-examples-of-segre-and-veronese-varieties)=
## Examples

:::{prf:example} The quadric surface
:label: ex-quadric-surface

Let $Q=\mathcal{V}_+(Z_{00}Z_{11}-Z_{01}Z_{10})\subseteq\mathbb{P}^3$.

1. The Segre map is an isomorphism from $\mathbb{P}^1\times\mathbb{P}^1$ to $Q$.
1. For $a,b\in\mathbb{P}^1$ let $L_a=\sigma(\{a\}\times\mathbb{P}^1)$ and $M_b=\sigma(\mathbb{P}^1\times\{b\})$. These sets are lines, and every line that is contained in $Q$ is one of them. We have
   $L_a\cap M_b=\{\sigma(a,b)\}$, and two different lines of the same family have no common point. So exactly two lines in $Q$ pass through every point of $Q$.
1. The image of the diagonal of $\mathbb{P}^1\times\mathbb{P}^1$ is the section of $Q$ by the plane $Z_{01}=Z_{10}$. It is a conic in this plane.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-segre-embedding` for $m=n=1$.

(2) For $a=[x]$ the set $L_a$ consists of the classes of the matrices $xy^{\mathsf{T}}$ with $y\in k^2$ and $y\neq0$. With $y=0$ they form a linear subspace of dimension $2$. So $L_a$ is a line, and in the same way $M_b$ is a line. As $\sigma$ is
injective, the statements on intersections follow from the corresponding statements in $\mathbb{P}^1\times\mathbb{P}^1$. Let $\mathbb{P}(W)$ be a line in $Q$. The space $W$ has a basis that consists of two matrices $xy^{\mathsf{T}}$ and $x'y'^{\mathsf{T}}$ of
rank $1$. If $x$ and $x'$ were linearly independent and also $y$ and $y'$, then the sum of the two matrices would have rank $2$. So $[x]=[x']$ or $[y]=[y']$. In the first case $\mathbb{P}(W)\subseteq L_{[x]}$, in the second case
$\mathbb{P}(W)\subseteq M_{[y]}$, and both sides are lines.

(3) If $x_0y_1=x_1y_0$, then $[x]=[y]$. In the plane $Z_{01}=Z_{10}$ with the coordinates $Z_{00}$, $Z_{01}$, $Z_{11}$ the equation is $Z_{00}Z_{11}=Z_{01}^2$, the equation of the conic in {prf:ref}`prop-irreducible-conics`.
:::

By (3) the Zariski topology of $Q$ is finer than the product topology of $\mathbb{P}^1\times\mathbb{P}^1$, in which the diagonal is not closed because $\mathbb{P}^1$ is not a Hausdorff space.

:::{prf:definition} Rational normal curve
:label: def-rational-normal-curve

Let $n\geq1$. The *standard rational normal curve* in $\mathbb{P}^n$ is the Veronese variety
$$
C_n=\nu_n(\mathbb{P}^1)=\{[s^n,s^{n-1}t,\dots,st^{n-1},t^n]:[s,t]\in\mathbb{P}^1\}.
$$
A *rational normal curve* in $\mathbb{P}^n$ is the image of $C_n$ under an element of $\operatorname{PGL}_{n+1}(k)$.
:::

The curve $C_1$ is $\mathbb{P}^1$, and $C_2$ is the conic $Z_0Z_2=Z_1^2$. By {prf:ref}`prop-irreducible-conics`(1) the rational normal curves in the plane are the irreducible conics. The curve $C_3$ is the twisted cubic.

:::{prf:theorem} Rational normal curves
:label: thm-rational-normal-curves

Let $n\geq1$.

1. A subset $C$ of $\mathbb{P}^n$ is a rational normal curve if and only if there is a basis $(H_0,\dots,H_n)$ of the space of the homogeneous polynomials of degree $n$ in $k[T_0,T_1]$ such that $C$ is the image of the map
   $h\colon\mathbb{P}^1\to\mathbb{P}^n$, $p\mapsto[H_0(p),\dots,H_n(p)]$. Then $h$ is an isomorphism from $\mathbb{P}^1$ to $C$.
1. The homogeneous ideal of $C_n$ is generated by the $2\times2$ minors $Z_iZ_{j+1}-Z_{i+1}Z_j$, $0\leq i<j\leq n-1$, of the matrix with the rows $(Z_0,\dots,Z_{n-1})$ and $(Z_1,\dots,Z_n)$.
1. Any $n+1$ different points of a rational normal curve in $\mathbb{P}^n$ are independent.
1. Let $p_1,\dots,p_{n+3}\in\mathbb{P}^n$ be points any $n+1$ of which are independent. Exactly one rational normal curve in $\mathbb{P}^n$ contains all of them.

:::

:::{prf:proof}
(1) The bases $(H_0,\dots,H_n)$ are the images of the basis $(T_0^n,T_0^{n-1}T_1,\dots,T_1^n)$ under the invertible matrices $g$ in $\operatorname{GL}_{n+1}(k)$, and the map $h$ is then the composite of $\nu_n$ and of the automorphism of $\mathbb{P}^n$ that belongs to $g$. So
the statement follows from {prf:ref}`thm-veronese-embedding`.

(2) This is {prf:ref}`prop-ideals-of-segre-and-veronese-varieties`(2).

(3) If the points are not independent, then they are contained in a hyperplane $\sum_ia_iz_i=0$ by {prf:ref}`prop-independent-points`(3). With $h$ as in (1), the polynomial $\sum_ia_iH_i$ is not $0$, it is homogeneous of degree $n$, and it has $n+1$
different zeros in $\mathbb{P}^1$. This is impossible.

(4) The points $p_1,\dots,p_{n+2}$ form a frame. By {prf:ref}`thm-projective-linear-group-on-frames`(3) we can assume that $p_1,\dots,p_{n+1}$ are the points $[e_0],\dots,[e_n]$ and that $p_{n+2}=[1,\dots,1]$. Let $p_{n+3}=[b_0,\dots,b_n]$. As $p_{n+3}$ and the points
$[e_i]$ with $i\neq l$ are independent, $b_l\neq0$. As $p_{n+2}$, $p_{n+3}$, and the points $[e_i]$ with $i\neq l,l'$ are independent, $b_l\neq b_{l'}$ for $l\neq l'$.

For different elements $c_0,\dots,c_n$ of $k^\times$ let $P_j=\prod_{i\neq j}(T_1-c_iT_0)$ for $0\leq j\leq n$. We have $P_j(1,c_l)=0$ for $j\neq l$ and $P_l(1,c_l)\neq0$. So these $n+1$ polynomials are linearly independent, and they are a basis of the space of the homogeneous
polynomials of degree $n$. Let $h$ be the corresponding map as in (1). Then
$$
h([1,c_l])=[e_l],\qquad h([0,1])=[1,\dots,1],\qquad h([1,0])=[c_0^{-1},\dots,c_n^{-1}],
$$
where the last equation holds because $P_j(1,0)=-c_j^{-1}\prod_{i=0}^n(-c_i)$. For $c_j=b_j^{-1}$ we get a rational normal curve that contains all points. We call it $C$.

Let $C'$ be another rational normal curve that contains all points, and let $h'\colon\mathbb{P}^1\to C'$ be an isomorphism as in (1), given by $H_0,\dots,H_n$. If we compose $h'$ with an element of $\operatorname{PGL}_2(k)$, then we get again a map as in (1). So we can assume that
$h'([0,1])=p_{n+2}$ and $h'([1,0])=p_{n+3}$. Let $c_l\in k^\times$ be the element with $h'([1,c_l])=[e_l]$. These elements are different from each other. The polynomial $H_j$ vanishes at the $n$ points $[1,c_l]$ with $l\neq j$, and so $H_j=\lambda_jP_j$ with
$\lambda_j\in k^\times$, where the $P_j$ belong to $c_0,\dots,c_n$ as above. From $h'([0,1])=[\lambda_0,\dots,\lambda_n]=[1,\dots,1]$ we see that all $\lambda_j$ are equal, and we can assume that they are $1$. From $h'([1,0])=[c_0^{-1},\dots,c_n^{-1}]=p_{n+3}$ we see that there
is $\mu\in k^\times$ with $c_j=\mu b_j^{-1}$ for all $j$. Then
$$
P_j(T_0,\mu T_1)=\prod_{i\neq j}(\mu T_1-\mu b_i^{-1}T_0)=\mu^n\prod_{i\neq j}(T_1-b_i^{-1}T_0).
$$
So $h'([s,\mu t])=h([s,t])$ for all $[s,t]$, where $h$ is the map that defines $C$, and $C'=C$.
:::

For $n=2$ item (4) says that five points of the plane, no three of which are collinear, lie on exactly one irreducible conic.

:::{prf:example} The twisted cubic
:label: ex-twisted-cubic

The homogeneous ideal of the twisted cubic $C_3\subseteq\mathbb{P}^3$ is generated by the polynomials
$$
F_1=Z_0Z_2-Z_1^2,\qquad F_2=Z_0Z_3-Z_1Z_2,\qquad F_3=Z_1Z_3-Z_2^2.
$$
It is not generated by two elements. The common zeros of $F_1$ and $F_2$ are the points of $C_3$ and the points of the line $Z_0=Z_1=0$. Six points of $\mathbb{P}^3$ no four of which are coplanar lie on exactly one image of $C_3$ under
$\operatorname{PGL}_4(k)$.
:::

:::{prf:proof}
The first and the last statement are items (2) and (4) of {prf:ref}`thm-rational-normal-curves`, with {prf:ref}`prop-independent-points`(4). The ideal $I=\mathcal{I}_+(C_3)$ contains no polynomial of degree $1$ except $0$, and its homogeneous part of degree $2$ is spanned by the linearly
independent polynomials $F_1$, $F_2$, $F_3$. If two elements generated $I$, then the space $I/(Z_0,\dots,Z_3)I$ would have dimension at most $2$. But the elements of $(Z_0,\dots,Z_3)I$ have no terms of degree $2$, and so the classes of
$F_1$, $F_2$, $F_3$ in this space are linearly independent.

Let $[z]$ be a common zero of $F_1$ and $F_2$. If $z_0=0$, then $z_1=0$, and all points with $z_0=z_1=0$ are zeros of $F_1$ and $F_2$. If $z_0=1$, then $z_2=z_1^2$ and $z_3=z_1z_2=z_1^3$, so $[z]=[1,z_1,z_1^2,z_1^3]\in C_3$.
:::

:::{prf:example} The Veronese surface and conics
:label: ex-veronese-surface-and-conics

Let $\nu_2\colon\mathbb{P}^2\to\mathbb{P}^5$ be the Veronese map for $n=d=2$. Its image is the *Veronese surface* $V_{2,2}$. We write the points of $\mathbb{P}^5$ as the classes of symmetric matrices $z\in M_3(k)$ with the entries
$z_{ij}=z_{e_i+e_j}$.

1. The Veronese surface consists of the classes of the symmetric matrices of rank $1$.
1. Let $S_2$ be the space of the homogeneous polynomials of degree $2$ in $k[T_0,T_1,T_2]$. The points $[F]$ of the projective space $\mathbb{P}(S_2)$, which has dimension $5$, correspond to the hyperplanes $H_F$ of $\mathbb{P}^5$, and $\nu_2$ gives an isomorphism from
   the conic $\mathcal{V}_+(F)$ to $V_{2,2}\cap H_F$.
1. For $p\in\mathbb{P}^2$ the points $[F]$ with $F(p)=0$ form a hyperplane of $\mathbb{P}(S_2)$. Any five different points of $\mathbb{P}^2$ are zeros of some
   $F\in S_2$ with $F\neq0$. If no four of them are contained in a line, then $F$ is determined up to a factor in $k^\times$.

:::

:::{prf:proof}
(1) For $d=2$ the Veronese matrix is the symmetric matrix $(Z_{e_i+e_j})$. So this is {prf:ref}`thm-veronese-embedding`(1) with {prf:ref}`prop-rank-and-minors`.

(2) This is {prf:ref}`cor-hypersurface-sections-as-hyperplane-sections`(1).

(3) Let $p=[x]$. The map $F\mapsto F(x)$ is a linear form on $S_2$, and it is not $0$. So the first statement holds. For five points $p_1,\dots,p_5$ we get five linear forms $\varepsilon_1,\dots,\varepsilon_5$ on the space $S_2$ of dimension $6$, which have a common zero $F\neq0$. If they are
linearly independent, then the space of their common zeros has dimension $1$. Suppose that no four points are collinear. We show that some $F\in S_2$ vanishes at $p_1,\dots,p_4$ and not at $p_5$. Then by symmetry
$\varepsilon_i$ is not a linear combination of the other forms for every $i$, and so they are linearly independent. Let $L_{ab}$ be a linear form that defines the line through $p_a$ and $p_b$. If $L_{12}L_{34}$ and $L_{13}L_{24}$ both vanish at $p_5$, then $p_5$ is on a line through
$p_a$ and $p_b$ and on a line through $p_a$ and $p_c$ with $b\neq c$ and $a,b,c\leq4$, because each of the sets $\{1,2\}$ and $\{3,4\}$ has exactly one element in common with each of the sets $\{1,3\}$ and $\{2,4\}$. Both lines are the line through $p_a$ and $p_5$. So $p_a$, $p_b$,
$p_c$, $p_5$ are collinear, a contradiction.
:::

If four of the five points are on a line $L$, then $F$ is not determined up to a factor, because every product of the equation of $L$ and the equation of a line through the fifth point is possible.

(sec-dual-projective-space-and-incidence)=
## Duality

:::{prf:definition} Dual projective space and incidence variety
:label: def-incidence-variety

Let $n\geq1$. The *dual projective space* $\check{\mathbb{P}}^n$ is the projective space $\mathbb{P}^n$ whose points $a=[a_0,\dots,a_n]$ are regarded as the hyperplanes $H_a=\{[x]\in\mathbb{P}^n:a_0x_0+\dots+a_nx_n=0\}$ of $\mathbb{P}^n$. The *incidence variety* is
the set
$$
I_n=\{(p,a)\in\mathbb{P}^n\times\check{\mathbb{P}}^n:p\in H_a\}.
$$
:::

By {prf:ref}`prop-orthogonality-and-vector-product`(1) the map $a\mapsto H_a$ is a bijection from $\check{\mathbb{P}}^n$ to the set of the hyperplanes. For a projective subspace $E$ of $\mathbb{P}^n$ of dimension $r$ the hyperplanes that contain $E$ form a
projective subspace of $\check{\mathbb{P}}^n$ of dimension $n-r-1$, and $E$ is their intersection. In particular the points of $\mathbb{P}^n$ correspond to the hyperplanes of $\check{\mathbb{P}}^n$.

:::{prf:proposition} Incidence variety
:label: prop-incidence-variety

1. The incidence variety $I_n$ is a closed subset of $\mathbb{P}^n\times\check{\mathbb{P}}^n$. The Segre map takes it to the section of $\Sigma_{n,n}$ by the hyperplane $Z_{00}+Z_{11}+\dots+Z_{nn}=0$. So $I_n$ is a projective variety.
1. Let $p\colon I_n\to\mathbb{P}^n$ be the projection. For $0\leq i\leq n$ there is an isomorphism $p^{-1}(D_+(T_i))\cong D_+(T_i)\times\mathbb{P}^{n-1}$ whose first component is $p$. The same is true for the projection to
   $\check{\mathbb{P}}^n$. In particular both projections are surjective and open, and $I_n$ is irreducible.
1. The set of the pairs $(p,a)$ with $p\notin H_a$ is an affine open subset of $\mathbb{P}^n\times\check{\mathbb{P}}^n$.

:::

:::{prf:proof}
(1) and (3) The set $I_n$ is given by the bihomogeneous polynomial $\sum_iX_iY_i$, and $\sigma([x],[a])$ is the class of the matrix $(x_ia_j)$. So $\sigma(I_n)$ is the set of the $[z]\in\Sigma_{n,n}$ with $\sum_iz_{ii}=0$. The complement of the hyperplane in the closed set $\Sigma_{n,n}$ is
affine by {prf:ref}`thm-principal-open-subsets-of-projective-varieties`, and by {prf:ref}`thm-segre-embedding` it is isomorphic to the set in (3).

(2) For $[x]$ with $x_i\neq0$ and $a\in\check{\mathbb{P}}^n$ we have $[x]\in H_a$ if and only if $a_i=-\sum_{j\neq i}a_jx_j/x_i$. Then the elements $a_j$ with $j\neq i$ are not all $0$. So $([x],a)\mapsto([x],[a_j]_{j\neq i})$ is a map from $p^{-1}(D_+(T_i))$ to
$D_+(T_i)\times\mathbb{P}^{n-1}$, and it has an inverse map. Both maps are morphisms by {prf:ref}`prop-morphisms-to-projective-spaces`(1). The projection from $D_+(T_i)\times\mathbb{P}^{n-1}$ to $D_+(T_i)$ is open and surjective, and the product is irreducible, by
{prf:ref}`thm-products-of-prevarieties`(3). The irreducible open sets $p^{-1}(D_+(T_i))$ cover $I_n$, and any two of them have a common point, because $D_+(T_i)\cap D_+(T_j)\neq\emptyset$ and $p$ is surjective. By
{prf:ref}`prop-irreducible-open-cover` $I_n$ is irreducible. The equation is symmetric in $x$ and $a$, so the same is true for the other projection.
:::

% history

The product of two projective varieties is embedded in a projective space in this way in the books
of Shafarevich (Chapter 1, Section 5.1, pp. 54–57 of {cite}`Shafarevich2013One`), where the
product is even defined by means of the Segre embedding, of Mumford (Chapter I, Section 6, Theorem
3, p. 36 of {cite}`Mumford1999`), and of Hartshorne (Exercises I.2.14 and I.3.16 of
{cite}`Hartshorne1977`). The description of the closed subsets of products by equations is Theorem
1.9 in Shafarevich's book. In the language of schemes the Segre embedding is treated by
Grothendieck and Dieudonné (§4.3 of {cite}`EGAII`) and by Vakil (Section 10.6 of
{cite}`Vakil2025`). Mumford states without proof that the $2\times2$ minors generate the
homogeneous ideal of the Segre variety (p. 37 of {cite}`Mumford1999`), and Vakil gives it as an
exercise (Exercise 10.6.B of {cite}`Vakil2025`).

The Veronese embedding is Example 1.28 of Shafarevich's book (pp. 52–53 of
{cite}`Shafarevich2013One`), with the remark that it reduces questions on hypersurfaces to
questions on hyperplanes, and it is Exercise I.2.12 of Hartshorne's book {cite:p}`Hartshorne1977`
and Exercise 1.30 of the book of Görtz and Wedhorn {cite:p}`GortzWedhorn2020`. Serre calls it
classical that this map is an isomorphism to a closed subvariety, the *variété de Veronese*, and he
deduces that the complement of a hypersurface in a projective space is affine (no. 52, Lemma 2, p.
245 of {cite}`Serre1955`). The lines on the quadric surface are in Remark 1.4 of
{cite:p}`Shafarevich2013One` and in Exercise I.2.15 of
{cite:p}`Hartshorne1977`.

The ideal of the rational normal curve, and the rational normal curve through $n+3$ points as an
exercise, are in Eisenbud's book on syzygies (Proposition 6.1, pp. 91–92, and Exercise 6.5, pp.
114–115 of {cite}`Eisenbud2005`). Hartshorne deduces the uniqueness of the conic through five
points, no three of which are collinear, from his study of the cubic surface, and he calls it a
classical result (Corollary V.4.2 and Remark V.4.2.1 of {cite}`Hartshorne1977`). The dual
projective space and the incidence variety are defined as here by Vakil (Definition 13.4.1, p. 283
of {cite}`Vakil2025`).

% formalisation-note

In Tau Ceti the Segre map is a closed immersion of schemes over every commutative ring, in `TauCeti/AlgebraicGeometry/ProjectiveSpectrum/Segre.lean` (by Axel Delaval, Jie Xu, and Shitan
Xu), and finite products of closed subschemes of projective spaces are in `TauCeti/AlgebraicGeometry/ProjectiveSpectrum/Products.lean` (by the Tau Ceti contributors). The Veronese map on points, its
injectivity, the equations of its image over the complex numbers, and the hyperplane sections are in `TauCeti/LinearAlgebra/Projectivization/Veronese.lean`, and the projective spectrum of a Veronese subring is in
`TauCeti/AlgebraicGeometry/ProjectiveSpectrum/Veronese.lean` (both by the Tau Ceti contributors). Mathlib defines the ideals that are generated by the minors of a matrix of variables in
`Mathlib/RingTheory/MvPolynomial/DeterminantalIdeal.lean` (by Jiabai Wang). In Tau Ceti the kernels of homomorphisms that take variables to monomials are studied in
`TauCeti/RingTheory/MvPolynomial/ToricIdeal/Basic.lean` (by the Tau Ceti contributors). The incidence relation of points and hyperplanes is in `Mathlib/LinearAlgebra/Projectivization/Constructions.lean` (by Thomas
Browning), and the determinant that shows that points of a rational normal curve are independent is in `Mathlib/LinearAlgebra/Vandermonde.lean` (by Anne Baanen and Peter Nelson). That the $2\times2$ minors generate the
ideals of the Segre and Veronese varieties was not found in either library, and the same holds for the lines on the quadric surface, for rational normal curves, and for the statement that the incidence variety is closed and
irreducible.
