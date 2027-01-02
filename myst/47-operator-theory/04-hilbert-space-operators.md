(sec-hilbert-space-operators)=
# Operators on Hilbert spaces

This page treats bounded operators on Hilbert spaces through their adjoints. Every
operator $T$ from a Hilbert space $H$ to a Hilbert space $K$ has an adjoint $T^*$,
characterised by $\langle Tx,y\rangle=\langle x,T^*y\rangle$
({prf:ref}`lem-hilbert-adjoint-existence` and {prf:ref}`def-hilbert-adjoint`).
The adjoint is the Banach space adjoint transported by the Riesz–Fréchet theorem
({prf:ref}`prop-banach-hilbert-adjoint`); its algebra and its relation with
kernels and ranges are in {prf:ref}`prop-hilbert-adjoint`, and it makes $B(H)$ a
C\*-algebra when $H$ is complex ({prf:ref}`prop-bh-cstar-algebra`). Norms of
operators are computed through the inner product ({prf:ref}`lem-operator-norm-inner`),
least squares problems are solved through the adjoint
({prf:ref}`prop-least-squares`), the rank-one operators are the simplest
operators ({prf:ref}`def-rank-one-operator` and
{prf:ref}`prop-rank-one-operators`), and in finite dimension the adjoint is the
conjugate transpose ({prf:ref}`prop-adjoint-finite-dimensional`). The page then
sets out symmetric, self-adjoint, normal, and unitary operators and isometries
({prf:ref}`def-self-adjoint-operator` and
{prf:ref}`prop-self-adjoint-symmetric`, {prf:ref}`prop-quadratic-form`,
{prf:ref}`prop-normal-operators`, {prf:ref}`prop-invariant-subspaces`,
{prf:ref}`prop-isometries-unitaries`, and {prf:ref}`prop-unitary-conjugation`), with the
Hellinger–Toeplitz theorem, by which a symmetric linear map defined on the whole of a
Hilbert space is bounded ({prf:ref}`thm-hellinger-toeplitz`); positive operators and
their order ({prf:ref}`def-positive-operator`,
{prf:ref}`prop-hilbert-positive-operators` and {prf:ref}`prop-positive-spectrum`, and
{prf:ref}`lem-coercive-invertible`), projections ({prf:ref}`prop-projections`),
and the absolute value $|T|=(T^*T)^{1/2}$ ({prf:ref}`def-operator-absolute-value`
and {prf:ref}`prop-operator-absolute-value`). The eigenvalues of a symmetric map
are real and its eigenspaces orthogonal ({prf:ref}`prop-self-adjoint-eigenvalues`),
its norm is the supremum of its Rayleigh quotient ({prf:ref}`prop-rayleigh-norm`),
and the extreme values of the Rayleigh quotient are eigenvalues
({prf:ref}`thm-rayleigh-quotient`). In finite dimension this gives the spectral
theorem ({prf:ref}`thm-finite-dimensional-spectral-theorem` and
{prf:ref}`cor-spectral-invariants`), the simultaneous diagonalisation of commuting
families ({prf:ref}`thm-simultaneous-diagonalisation`), and the singular values of a
linear map ({prf:ref}`def-finite-dimensional-singular-values` and
{prf:ref}`prop-singular-values`). Finally, the adjoint is continuous for the weak
operator topology ({prf:ref}`prop-adjoint-wot-continuous`), and the averages of
the powers of a contraction converge to the projection onto its fixed points, the mean
ergodic theorem ({prf:ref}`lem-mean-ergodic-normed` and
{prf:ref}`thm-mean-ergodic-hilbert`).

The scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$. The inner product
$\langle\cdot,\cdot\rangle$ of an inner product space is linear in the first variable and
conjugate linear in the second, and $\langle x,x\rangle=\|x\|^2$
({prf:ref}`def-hilbert-space`). As in the whole area, an *operator* is a
bounded linear map, $B(X,Y)$ is the space of operators from $X$ to $Y$ with the operator
norm, and $B(X)=B(X,X)$ ({prf:ref}`def-operator-norm`); an operator $T\in B(X,Y)$ is
*invertible* if it is bijective and its inverse is bounded. $I$ is the identity map,
$\ker T$ and $\operatorname{ran}T$ are the kernel and the range of a linear map $T$, and
$\overline{S}$ is the closure of a set $S$. Orthogonality $x\perp y$ and orthogonal
complements $S^\perp$ are as in {prf:ref}`def-orthonormal-basis`. For a linear map
$T$ of a vector space $E$ into itself and $\lambda\in\mathbb{F}$,
$E_\lambda(T)=\ker(T-\lambda I)$ is the *eigenspace* of $\lambda$; $\lambda$ is an
*eigenvalue* of $T$ if $E_\lambda(T)\neq0$, and the nonzero elements of
$E_\lambda(T)$ are its *eigenvectors*. For a linear map $T$ of a finite-dimensional
vector space into itself, the trace $\operatorname{tr}T$, the determinant $\det T$, and the
characteristic polynomial $\det(XI-T)$ are those of the matrix of $T$ in any basis. For a
complex number $z$, $z\geq0$ means that $z$ is real and nonnegative.

(sec-hso-adjoint)=
## The adjoint of an operator

:::{prf:lemma} Norms through the inner product
:label: lem-operator-norm-inner

Let $E$ and $F$ be inner product spaces, $T\colon E\to F$ a bounded linear map, and
$C\geq0$. If $\operatorname{Re}\langle Tx,y\rangle\leq C$ for all $x\in E$ and $y\in F$
with $\|x\|=\|y\|=1$, then $\|T\|\leq C$.
:::

:::{prf:proof}
Let $\|x\|=1$. If $Tx=0$, then $\|Tx\|\leq C$. Otherwise $y=Tx/\|Tx\|$ is a unit vector
and $\operatorname{Re}\langle Tx,y\rangle=\langle Tx,Tx\rangle/\|Tx\|=\|Tx\|$, so
$\|Tx\|\leq C$. Hence $\|Tx\|\leq C\|x\|$ for every $x$, by homogeneity, and
$\|T\|\leq C$.
:::

:::{prf:lemma} Existence of the adjoint
:label: lem-hilbert-adjoint-existence

Let $H$ and $K$ be Hilbert spaces and $T\in B(H,K)$. There is a unique map
$T^*\colon K\to H$ with $\langle Tx,y\rangle=\langle x,T^*y\rangle$ for all $x\in H$ and
$y\in K$. It is linear and bounded, with $\|T^*y\|\leq\|T\|\,\|y\|$ for $y\in K$. In
particular an operator $S\in B(K,H)$ equals $T^*$ if and only if
$\langle Tx,y\rangle=\langle x,Sy\rangle$ for all $x\in H$ and $y\in K$.
:::

:::{prf:proof}
Fix $y\in K$. The map $f_y(x)=\langle Tx,y\rangle$ is linear in $x$, and
$|f_y(x)|\leq\|Tx\|\,\|y\|\leq\|T\|\,\|x\|\,\|y\|$ by the Cauchy–Schwarz inequality
({prf:ref}`prop-cauchy-schwarz`), so $f_y\in H^*$ with
$\|f_y\|\leq\|T\|\,\|y\|$. By {prf:ref}`thm-riesz-frechet` there is a unique
$T^*y\in H$ with $f_y(x)=\langle x,T^*y\rangle$ for all $x$, and
$\|T^*y\|=\|f_y\|\leq\|T\|\,\|y\|$. A vector $z$ with $\langle x,z\rangle=0$ for all $x$
is $0$ (take $x=z$), so the value $T^*y$ is determined by the identity, and $T^*$ is
unique. For $y,z\in K$ and $a,b\in\mathbb{F}$,
$$
\langle x,T^*(ay+bz)\rangle=\bar a\langle Tx,y\rangle+\bar b\langle Tx,z\rangle=
\langle x,aT^*y+bT^*z\rangle
$$
for every $x\in H$, so $T^*(ay+bz)=aT^*y+bT^*z$. Thus $T^*$ is linear, and bounded by
the estimate. The last assertion is the uniqueness.
:::

:::{prf:definition} Adjoint of an operator
:label: def-hilbert-adjoint

Let $H$ and $K$ be Hilbert spaces and $T\in B(H,K)$. The *adjoint* of $T$ is the
operator $T^*\in B(K,H)$ of {prf:ref}`lem-hilbert-adjoint-existence`, the unique map
with
$$
\langle Tx,y\rangle=\langle x,T^*y\rangle\quad\text{for all }x\in H\text{ and }y\in K,
$$
equivalently $\langle T^*y,x\rangle=\langle y,Tx\rangle$. On $B(H)$, the map
$T\mapsto T^*$ is the *involution* of $B(H)$.
:::

:::{prf:proposition} Properties of the adjoint
:label: prop-hilbert-adjoint

Let $H$, $K$, and $L$ be Hilbert spaces, $S,T\in B(H,K)$, $R\in B(K,L)$, and
$\lambda\in\mathbb{F}$.

1. $(S+T)^*=S^*+T^*$, $(\lambda T)^*=\bar\lambda T^*$, $(RT)^*=T^*R^*$, $I^*=I$, and
   $T^{**}=T$.
1. $\|T^*\|=\|T\|$, and $T\mapsto T^*$ is a conjugate linear isometry of $B(H,K)$
   onto $B(K,H)$.
1. $\|T^*T\|=\|T\|^2$, and $T^*T=0$ only if $T=0$.
1. $\ker T^*=(\operatorname{ran}T)^\perp$ and $(\ker T)^\perp=\overline{\operatorname{ran}T^*}$;
   likewise $\ker T=(\operatorname{ran}T^*)^\perp$ and
   $(\ker T^*)^\perp=\overline{\operatorname{ran}T}$.
1. $\ker(T^*T)=\ker T$.
:::

:::{prf:proof}
(1) For $x\in H$ and $y\in K$,
$\langle(S+T)x,y\rangle=\langle x,S^*y\rangle+\langle x,T^*y\rangle=\langle x,(S^*+T^*)y\rangle$
and $\langle\lambda Tx,y\rangle=\lambda\langle x,T^*y\rangle=\langle x,\bar\lambda T^*y\rangle$;
for $z\in L$, $\langle RTx,z\rangle=\langle Tx,R^*z\rangle=\langle x,T^*R^*z\rangle$;
$\langle Ix,y\rangle=\langle x,Iy\rangle$; and
$\langle T^*y,x\rangle=\overline{\langle x,T^*y\rangle}=\overline{\langle Tx,y\rangle}=
\langle y,Tx\rangle$.
By the uniqueness in {prf:ref}`lem-hilbert-adjoint-existence`, these identities give the
five formulas.

(2) {prf:ref}`lem-hilbert-adjoint-existence` gives $\|T^*\|\leq\|T\|$; applied to $T^*$,
with $T^{**}=T$, it gives $\|T\|\leq\|T^*\|$. By (1) the map $T\mapsto T^*$ is conjugate
linear, and it is onto, since $T=(T^*)^*$.

(3) $\|T^*T\|\leq\|T^*\|\,\|T\|=\|T\|^2$. Conversely, for $x\in H$, by the
Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`),
$$
\|Tx\|^2=\langle Tx,Tx\rangle=\langle T^*Tx,x\rangle\leq\|T^*Tx\|\,\|x\|
\leq\|T^*T\|\,\|x\|^2,
$$
so $\|T\|^2\leq\|T^*T\|$. If $T^*T=0$, then $\|T\|^2=0$.

(4) $y\in\ker T^*$ if and only if $\langle x,T^*y\rangle=0$ for all $x\in H$, that is,
$\langle Tx,y\rangle=0$ for all $x$, that is, $y\in(\operatorname{ran}T)^\perp$. Applied
to $T^*$, with $T^{**}=T$, this gives $\ker T=(\operatorname{ran}T^*)^\perp$. Taking
orthogonal complements and using $S^{\perp\perp}=\overline{S}$ for a subspace $S$
({prf:ref}`prop-orthogonal-complement`) gives
$(\ker T)^\perp=\overline{\operatorname{ran}T^*}$ and
$(\ker T^*)^\perp=\overline{\operatorname{ran}T}$.

(5) Clearly $\ker T\subseteq\ker(T^*T)$; if $T^*Tx=0$, then
$\|Tx\|^2=\langle T^*Tx,x\rangle=0$.
:::

:::{prf:proposition} Hilbert and Banach space adjoints
:label: prop-banach-hilbert-adjoint

Let $H$ and $K$ be Hilbert spaces, $T\in B(H,K)$, and $T'\in B(K^*,H^*)$, $T'g=g\circ T$,
the Banach space adjoint of $T$ ({prf:ref}`def-adjoint`). For $y\in K$ let
$R_Ky\in K^*$ be the functional $x\mapsto\langle x,y\rangle$, and define $R_H$ in the same
way; by {prf:ref}`thm-riesz-frechet`, $R_H$ and $R_K$ are conjugate linear isometries
of $H$ onto $H^*$ and of $K$ onto $K^*$. Then $T'(R_Ky)=R_H(T^*y)$ for every $y\in K$,
that is, $T'R_K=R_HT^*$ and $T^*=R_H^{-1}T'R_K$.
:::

:::{prf:proof}
For $y\in K$ and $x\in H$,
$(T'(R_Ky))(x)=(R_Ky)(Tx)=\langle Tx,y\rangle=\langle x,T^*y\rangle=(R_H(T^*y))(x)$.
Since $R_H$ is bijective ({prf:ref}`thm-riesz-frechet`), $T^*=R_H^{-1}T'R_K$.
:::

:::{prf:proposition} Least squares
:label: prop-least-squares

Let $H$ and $K$ be Hilbert spaces, $A\in B(H,K)$, $y\in K$, and $x\in H$. The following
are equivalent:

1. $\|y-Ax\|\leq\|y-Az\|$ for every $z\in H$;
1. $\|y-Ax\|=\inf\{\|y-w\|:w\in\operatorname{ran}A\}$;
1. $A^*(y-Ax)=0$.
:::

:::{prf:proof}
Since $Ax\in\operatorname{ran}A=\{Az:z\in H\}$, (1) and (2) both say that
$\|y-Ax\|\leq\|y-w\|$ for every $w\in\operatorname{ran}A$. By
{prf:ref}`prop-hilbert-adjoint`, (3) says that
$y-Ax\in\ker A^*=(\operatorname{ran}A)^\perp$. So it suffices to show, for a subspace $M$
of $K$ and $u\in M$, that $\|y-u\|\leq\|y-w\|$ for all $w\in M$ if and only if
$y-u\perp M$. Put $a=y-u$, and recall
$\|a+b\|^2=\|a\|^2+2\operatorname{Re}\langle a,b\rangle+\|b\|^2$. If $a\perp M$ and
$w\in M$, then $u-w\in M$ and $\|y-w\|^2=\|a+(u-w)\|^2=\|a\|^2+\|u-w\|^2\geq\|a\|^2$.
Conversely, suppose that $u$ is a nearest point, and let $v\in M$ and $s>0$. With
$t=s\langle a,v\rangle$, the point $u+tv$ lies in $M$, and
$$
0\leq\|a-tv\|^2-\|a\|^2=|t|^2\|v\|^2-2\operatorname{Re}\big(\bar t\langle a,v\rangle\big)=
s^2|\langle a,v\rangle|^2\|v\|^2-2s|\langle a,v\rangle|^2.
$$
Dividing by $s$ and letting $s\to0$ gives $\langle a,v\rangle=0$, so $a\perp M$.
:::

:::{prf:proposition} The C\*-algebra $B(H)$
:label: prop-bh-cstar-algebra

Let $H$ be a Hilbert space. With the operator norm, composition as product, and the
adjoint as involution, $B(H)$ is a complete normed algebra with unit $I$, with
$\|ST\|\leq\|S\|\,\|T\|$ for $S,T\in B(H)$, and its involution $T\mapsto T^*$ is
conjugate linear and isometric, with $(ST)^*=T^*S^*$, $T^{**}=T$, $I^*=I$, and
$\|T^*T\|=\|T\|^2$ for all $S,T\in B(H)$. In particular, if $H$ is a complex Hilbert
space, then $B(H)$ is a C\*-algebra ({prf:ref}`def-cstar-algebra`).
:::

:::{prf:proof}
$B(H)$ is complete by {prf:ref}`prop-operator-space-complete`. Composition is
bilinear and associative with unit $I$, and $\|STx\|\leq\|S\|\,\|Tx\|\leq\|S\|\,\|T\|\,\|x\|$
gives $\|ST\|\leq\|S\|\,\|T\|$. The properties of the involution are
{prf:ref}`prop-hilbert-adjoint`. For complex $H$, these are the conditions of
{prf:ref}`def-banach-algebra` and {prf:ref}`def-cstar-algebra`.
:::

:::{prf:definition} Rank-one operators
:label: def-rank-one-operator

Let $H$ and $K$ be Hilbert spaces, $x\in K$, and $y\in H$. The *rank-one operator*
$\theta_{x,y}\colon H\to K$, also written $xy^*$, is
$$
\theta_{x,y}z=\langle z,y\rangle x\quad(z\in H).
$$
It is linear, and $\|\theta_{x,y}z\|\leq\|x\|\,\|y\|\,\|z\|$ by the Cauchy–Schwarz
inequality ({prf:ref}`prop-cauchy-schwarz`), so $\theta_{x,y}\in B(H,K)$.
:::

:::{prf:proposition} Rank-one operators
:label: prop-rank-one-operators

Let $H$, $K$, and $L$ be Hilbert spaces, $x\in K$, and $y\in H$.

1. $\|\theta_{x,y}\|=\|x\|\,\|y\|$, and $\theta_{x,y}=0$ if and only if $x=0$ or
   $y=0$.
1. $\theta_{x,y}^*=\theta_{y,x}$.
1. $S\theta_{x,y}=\theta_{Sx,y}$ for $S\in B(K,L)$, and
   $\theta_{x,y}R=\theta_{x,R^*y}$ for $R\in B(L,H)$.
1. $\theta_{x,y}\theta_{u,v}=\langle u,y\rangle\theta_{x,v}$ for $u\in H$ and $v\in L$.
1. For $w\in H$, $\theta_{w,w}^*=\theta_{w,w}$ and
   $\langle\theta_{w,w}z,z\rangle=|\langle z,w\rangle|^2$ for $z\in H$; if $w\neq0$, then
   $\theta_{w,w}^2=\theta_{w,w}$ if and only if $\|w\|=1$.
:::

:::{prf:proof}
(1) $\|\theta_{x,y}\|\leq\|x\|\,\|y\|$ by {prf:ref}`def-rank-one-operator`, and
$\|\theta_{x,y}y\|=\|y\|^2\|x\|$, so equality holds. Hence $\theta_{x,y}=0$ if and only
if $\|x\|\,\|y\|=0$.

(2) For $z\in H$ and $w\in K$,
$\langle\theta_{x,y}z,w\rangle=\langle z,y\rangle\langle x,w\rangle=
\langle z,\langle w,x\rangle y\rangle=\langle z,\theta_{y,x}w\rangle$, and
{prf:ref}`def-hilbert-adjoint` gives $\theta_{x,y}^*=\theta_{y,x}$.

(3) $S\theta_{x,y}z=\langle z,y\rangle Sx=\theta_{Sx,y}z$, and
$\theta_{x,y}Rz=\langle Rz,y\rangle x=\langle z,R^*y\rangle x=\theta_{x,R^*y}z$.

(4) $\theta_{x,y}\theta_{u,v}z=\langle z,v\rangle\theta_{x,y}u=
\langle z,v\rangle\langle u,y\rangle x=\langle u,y\rangle\theta_{x,v}z$.

(5) The first identity is (2), and
$\langle\theta_{w,w}z,z\rangle=\langle z,w\rangle\langle w,z\rangle=|\langle z,w\rangle|^2$.
By (4), $\theta_{w,w}^2=\|w\|^2\theta_{w,w}$, and $\theta_{w,w}\neq0$ for $w\neq0$ by (1),
so $\theta_{w,w}^2=\theta_{w,w}$ if and only if $\|w\|^2=1$.
:::

:::{prf:proposition} Adjoints in finite dimension
:label: prop-adjoint-finite-dimensional

Let $E$ and $F$ be finite-dimensional inner product spaces and $T\colon E\to F$ a linear
map.

1. $E$ and $F$ are Hilbert spaces and $T$ is bounded, so $T$ has an adjoint
   $T^*\colon F\to E$ ({prf:ref}`def-hilbert-adjoint`).
1. Let $e_1,\dots,e_n$ and $f_1,\dots,f_m$ be orthonormal bases of $E$ and $F$, and
   $a_{ij}=\langle Te_j,f_i\rangle$ the entries of the matrix of $T$ in these bases. The
   matrix of $T^*$ is the conjugate transpose: $\langle T^*f_i,e_j\rangle=\bar a_{ij}$. In
   particular, for $E=F$ and $e_i=f_i$, the map $T\mapsto(\langle Te_j,e_i\rangle)_{i,j}$
   is a bijective linear map of the linear maps of $E$ into itself onto the
   $n\times n$ matrices, which preserves products and takes $T^*$ to the conjugate
   transpose of the matrix of $T$.
1. $\operatorname{ran}T^*=(\ker T)^\perp$, $\ker T^*=(\operatorname{ran}T)^\perp$,
   $\operatorname{ran}(T^*T)=\operatorname{ran}T^*$, $\operatorname{ran}(TT^*)=\operatorname{ran}T$,
   and $\dim\operatorname{ran}T^*=\dim\operatorname{ran}T$.
:::

:::{prf:proof}
(1) $E$ and $F$ are complete by {prf:ref}`thm-finite-dimensional-norms`. The norm
$\|x\|'=\|x\|+\|Tx\|$ on $E$ is equivalent to $\|\cdot\|$ by the same theorem, so
$\|Tx\|\leq\|x\|'\leq C\|x\|$ for some $C$, and $T$ is bounded; its adjoint exists by
{prf:ref}`lem-hilbert-adjoint-existence`.

(2) Every $u\in F$ is $u=\sum_i\langle u,f_i\rangle f_i$
({prf:ref}`thm-orthonormal-basis-characterisation`(4)), so $Te_j=\sum_ia_{ij}f_i$
and $a_{ij}$ is the $(i,j)$ entry of the matrix of $T$. The $(j,i)$ entry of the matrix
of $T^*$ is
$\langle T^*f_i,e_j\rangle=\overline{\langle e_j,T^*f_i\rangle}=\overline{\langle Te_j,f_i\rangle}=
\bar a_{ij}$.
For $E=F$, the map to matrices in a basis is a bijective linear map that preserves
products, and by the computation it takes $T^*$ to the conjugate transpose.

(3) $\ker T^*=(\operatorname{ran}T)^\perp$ and $(\ker T)^\perp=\overline{\operatorname{ran}T^*}$
by {prf:ref}`prop-hilbert-adjoint`, and $\operatorname{ran}T^*$ is closed, being
finite-dimensional ({prf:ref}`thm-finite-dimensional-norms`). By
{prf:ref}`prop-orthogonal-complement`, $E=\ker T\oplus(\ker T)^\perp$, so
$\dim\operatorname{ran}T^*=\dim E-\dim\ker T=\dim\operatorname{ran}T$. Since
$\ker(T^*T)=\ker T$ ({prf:ref}`prop-hilbert-adjoint`),
$\dim\operatorname{ran}(T^*T)=\dim E-\dim\ker T=\dim\operatorname{ran}T^*$, and
$\operatorname{ran}(T^*T)\subseteq\operatorname{ran}T^*$ gives equality. Applied to $T^*$,
with $T^{**}=T$, this gives $\operatorname{ran}(TT^*)=\operatorname{ran}T$.
:::

(sec-hso-self-adjoint)=
## Self-adjoint, normal, and unitary operators

:::{prf:definition} Self-adjoint, normal, and unitary operators
:label: def-self-adjoint-operator

Let $E$ be an inner product space and $H$ a Hilbert space.

1. A linear map $T\colon E\to E$ is *symmetric* if
   $\langle Tx,y\rangle=\langle x,Ty\rangle$ for all $x,y\in E$.
1. An operator $T\in B(H)$ is *self-adjoint* if $T^*=T$, *normal* if
   $T^*T=TT^*$, and *unitary* if $T^*T=TT^*=I$; for complex $H$ these are the notions
   of {prf:ref}`def-cstar-algebra` in the C\*-algebra $B(H)$
   ({prf:ref}`prop-bh-cstar-algebra`). An operator $P\in B(H)$ is a
   *projection* if $P^2=P=P^*$.
1. A linear map $V$ from an inner product space $E$ to an inner product space $F$ is
   an *isometry* if $\|Vx\|=\|x\|$ for all $x\in E$
   ({prf:ref}`def-equivalent-norms`), and a surjective linear isometry of a Hilbert
   space $H$ onto a Hilbert space $K$ is a *unitary operator* of $H$ onto $K$.
:::

:::{prf:proposition} Self-adjoint and symmetric operators
:label: prop-self-adjoint-symmetric

Let $H$ and $K$ be Hilbert spaces.

1. An operator $T\in B(H)$ is self-adjoint if and only if it is symmetric.
1. If $T\in B(H)$ is self-adjoint, then $STS^*\in B(K)$ is self-adjoint for every
   $S\in B(H,K)$, and $S^*TS\in B(K)$ is self-adjoint for every $S\in B(K,H)$. In
   particular $S^*S$ and $SS^*$ are self-adjoint for every $S\in B(H,K)$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-hilbert-adjoint-existence`, $T=T^*$ if and only if
$\langle Tx,y\rangle=\langle x,Ty\rangle$ for all $x,y\in H$. (2) By
{prf:ref}`prop-hilbert-adjoint`, $(STS^*)^*=S^{**}T^*S^*=STS^*$ and
$(S^*TS)^*=S^*T^*S^{**}=S^*TS$. The case $T=I$ gives the last assertion.
:::

:::{prf:theorem} Hellinger–Toeplitz theorem
:label: thm-hellinger-toeplitz

Let $H$ be a Hilbert space and $T\colon H\to H$ a symmetric linear map. Then $T$ is
bounded, and so it is a self-adjoint operator.
:::

:::{prf:proof}
By the closed graph theorem ({prf:ref}`thm-closed-graph`) it suffices to show that
$x_n\to0$ and $Tx_n\to y$ imply $y=0$. The inner product is continuous, by the
Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`), so for every $z\in H$,
$\langle y,z\rangle=\lim_n\langle Tx_n,z\rangle=\lim_n\langle x_n,Tz\rangle=0$. With
$z=y$ this gives $y=0$. A bounded symmetric operator is self-adjoint by
{prf:ref}`prop-self-adjoint-symmetric`.
:::

:::{prf:proposition} Polarization for operators
:label: prop-quadratic-form

Let $E$ be an inner product space and $T\colon E\to E$ a linear map.

1. If $\mathbb{F}=\mathbb{C}$, then for all $x,y\in E$
   $$
   4\langle Tx,y\rangle=\sum_{k=0}^{3}i^k\langle T(x+i^ky),x+i^ky\rangle.
   $$
1. If $\mathbb{F}=\mathbb{R}$ and $T$ is symmetric, then
   $4\langle Tx,y\rangle=\langle T(x+y),x+y\rangle-\langle T(x-y),x-y\rangle$ for all
   $x,y\in E$.
1. If $\mathbb{F}=\mathbb{C}$, or if $T$ is symmetric, then $T=0$ if and only if
   $\langle Tx,x\rangle=0$ for every $x\in E$. If $\mathbb{F}=\mathbb{C}$, two linear maps
   $S,T\colon E\to E$ are equal if and only if $\langle Sx,x\rangle=\langle Tx,x\rangle$
   for every $x\in E$.
1. If $\mathbb{F}=\mathbb{C}$, then $T$ is symmetric if and only if
   $\langle Tx,x\rangle$ is real for every $x\in E$.
:::

:::{prf:proof}
(1) For $|\varepsilon|=1$,
$\langle T(x+\varepsilon y),x+\varepsilon y\rangle=\langle Tx,x\rangle+
\bar\varepsilon\langle Tx,y\rangle+\varepsilon\langle Ty,x\rangle+\langle Ty,y\rangle$.
Multiply by $\varepsilon=i^k$ and sum over $k=0,1,2,3$: since $\sum_ki^k=\sum_ki^{2k}=0$
and $i^k\overline{i^k}=1$, only $4\langle Tx,y\rangle$ remains.

(2) Here
$\langle T(x\pm y),x\pm y\rangle=\langle Tx,x\rangle\pm(\langle Tx,y\rangle+\langle Ty,x\rangle)+
\langle Ty,y\rangle$, and $\langle Ty,x\rangle=\langle y,Tx\rangle=\langle Tx,y\rangle$
since $T$ is symmetric and the scalars are real; the difference is $4\langle Tx,y\rangle$.

(3) If $\langle Tx,x\rangle=0$ for all $x$, then $\langle Tx,y\rangle=0$ for all $x,y$:
by (1) if $\mathbb{F}=\mathbb{C}$, and by (2) if $\mathbb{F}=\mathbb{R}$ and $T$ is
symmetric. With $y=Tx$ this gives $T=0$. The second assertion follows by applying the
first to $S-T$.

(4) If $T$ is symmetric, $\langle Tx,x\rangle=\langle x,Tx\rangle=\overline{\langle Tx,x\rangle}$.
Conversely, suppose that every $\langle Tz,z\rangle$ is real. For $x,y\in E$, (1) with
$x$ and $y$ exchanged, the identity $y+i^kx=i^k(x+i^{-k}y)$, and
$\langle T(i^kw),i^kw\rangle=\langle Tw,w\rangle$ give
$$
\begin{aligned}
4\langle x,Ty\rangle=\overline{4\langle Ty,x\rangle}
&=\sum_{k=0}^{3}i^{-k}\langle T(x+i^{-k}y),x+i^{-k}y\rangle\\
&=\sum_{j=0}^{3}i^{j}\langle T(x+i^{j}y),x+i^{j}y\rangle=4\langle Tx,y\rangle,
\end{aligned}
$$
where the last two steps substitute $j\equiv-k$ modulo $4$ and use (1).
:::

:::{prf:proposition} Normal operators
:label: prop-normal-operators

Let $H$ be a Hilbert space and $T\in B(H)$.

1. $T$ is normal if and only if $\|Tx\|=\|T^*x\|$ for every $x\in H$.
1. If $T$ is normal, then $\ker T^*=\ker T$ and $(\operatorname{ran}T)^\perp=\ker T$.
:::

:::{prf:proof}
(1) For $x\in H$,
$\|Tx\|^2-\|T^*x\|^2=\langle T^*Tx,x\rangle-\langle TT^*x,x\rangle=\langle Dx,x\rangle$
with $D=T^*T-TT^*$. $D$ is self-adjoint ({prf:ref}`prop-hilbert-adjoint`), so
symmetric ({prf:ref}`prop-self-adjoint-symmetric`), and by
{prf:ref}`prop-quadratic-form`, $D=0$ if and only if $\langle Dx,x\rangle=0$ for
every $x$. (2) By (1), $T^*x=0$ if and only if $Tx=0$, and
$(\operatorname{ran}T)^\perp=\ker T^*$ by {prf:ref}`prop-hilbert-adjoint`.
:::

:::{prf:proposition} Invariant subspaces
:label: prop-invariant-subspaces

Let $H$ be a Hilbert space, $T\in B(H)$, and $U$ a subspace of $H$.

1. If $T^*U\subseteq U$, then $T(U^\perp)\subseteq U^\perp$.
1. If $U$ is closed, then $T^*U\subseteq U$ if and only if $T(U^\perp)\subseteq U^\perp$.
1. Let $E$ be an inner product space, $S\colon E\to E$ a symmetric linear map, and $U$
   a subspace of $E$ with $SU\subseteq U$. Then $S(U^\perp)\subseteq U^\perp$. If moreover
   $U\subseteq V$ for a finite-dimensional subspace $V$ with $SV\subseteq V$, then
   $W=U^\perp\cap V$ satisfies $SW\subseteq W$ and $V=U\oplus W$.
:::

:::{prf:proof}
(1) For $x\in U^\perp$ and $u\in U$, $\langle Tx,u\rangle=\langle x,T^*u\rangle=0$, since
$T^*u\in U$. (2) One implication is (1). If $T(U^\perp)\subseteq U^\perp$, apply (1) to
$T^*$ and the subspace $U^\perp$: since $T^{**}=T$ ({prf:ref}`prop-hilbert-adjoint`),
it gives $T^*(U^{\perp\perp})\subseteq U^{\perp\perp}$, and $U^{\perp\perp}=U$ for closed $U$
({prf:ref}`prop-orthogonal-complement`). (3) For $x\in U^\perp$ and $u\in U$,
$\langle Sx,u\rangle=\langle x,Su\rangle=0$. Both $U^\perp$ and $V$ are invariant under
$S$, so $W$ is. The finite-dimensional space $V$ is a Hilbert space and $U$ is closed in
it ({prf:ref}`thm-finite-dimensional-norms`), and the orthogonal complement of $U$ in
$V$ is $W$, so $V=U\oplus W$ by {prf:ref}`prop-orthogonal-complement`.
:::

:::{prf:proposition} Isometries and unitary operators
:label: prop-isometries-unitaries

Let $E$ and $F$ be inner product spaces and $H$ and $K$ Hilbert spaces.

1. A linear map $V\colon E\to F$ is an isometry if and only if
   $\langle Vx,Vy\rangle=\langle x,y\rangle$ for all $x,y\in E$.
1. An operator $V\in B(H,K)$ is an isometry if and only if $V^*V=I$.
1. A unitary operator $U$ of $H$ onto $K$ is bijective, $U\in B(H,K)$, and
   $U^*=U^{-1}$.
1. An operator $U\in B(H)$ is unitary if and only if it is a unitary operator of $H$
   onto $H$, that is, a surjective isometry.
:::

:::{prf:proof}
(1) If $V$ preserves inner products, take $y=x$. Conversely, for $\varepsilon\in\mathbb{F}$
with $|\varepsilon|=1$,
$\|x+\varepsilon y\|^2=\|x\|^2+2\operatorname{Re}(\bar\varepsilon\langle x,y\rangle)+\|y\|^2$,
and similarly for $Vx+\varepsilon Vy=V(x+\varepsilon y)$. If $V$ is an isometry, comparing
the two expansions gives
$\operatorname{Re}(\bar\varepsilon\langle Vx,Vy\rangle)=
\operatorname{Re}(\bar\varepsilon\langle x,y\rangle)$;
$\varepsilon=1$ gives the real parts, and, for $\mathbb{F}=\mathbb{C}$, $\varepsilon=i$
gives the imaginary parts, since $\operatorname{Re}(-iz)=\operatorname{Im}z$.

(2) Two operators $A,B\in B(H)$ are equal if and only if
$\langle Ax,y\rangle=\langle Bx,y\rangle$ for all $x,y$ (take $y=Ax-Bx$). Since
$\langle V^*Vx,y\rangle=\overline{\langle y,V^*Vx\rangle}=\overline{\langle Vy,Vx\rangle}=
\langle Vx,Vy\rangle$, $V^*V=I$ if and only if $V$ preserves inner products, that is,
by (1), if and only if $V$ is an isometry.

(3) An isometry is injective and bounded, so $U$ is bijective and $U\in B(H,K)$. By (2),
$U^*U=I$, and so $U^*=U^*UU^{-1}=U^{-1}$.

(4) If $U^*U=UU^*=I$, then $U$ is an isometry by (2) and surjective since $UU^*=I$.
Conversely, if $U$ is a surjective isometry, then $U^*=U^{-1}$ by (3), so
$U^*U=UU^*=I$.
:::

:::{prf:proposition} Conjugation by unitary operators
:label: prop-unitary-conjugation

Let $H$ and $K$ be Hilbert spaces and $U$ a unitary operator of $H$ onto $K$. The map
$\alpha_U\colon B(H)\to B(K)$, $\alpha_U(T)=UTU^*$, is a bijective linear map with
$\alpha_U(ST)=\alpha_U(S)\alpha_U(T)$, $\alpha_U(T^*)=\alpha_U(T)^*$, and $\alpha_U(I)=I$,
whose inverse is $S\mapsto U^*SU$. If $W$ is another unitary operator of $H$ onto $K$,
then $\alpha_U=\alpha_W$ if and only if $U=cW$ for some $c\in\mathbb{F}$ with $|c|=1$.
:::

:::{prf:proof}
By {prf:ref}`prop-isometries-unitaries`, $U^*=U^{-1}$, so $U^*U=I$ and $UU^*=I$.
Hence $\alpha_U(S)\alpha_U(T)=USU^*UTU^*=\alpha_U(ST)$, $\alpha_U(I)=I$, $\alpha_U$ is
linear, $\alpha_U(T)^*=UT^*U^*$ by {prf:ref}`prop-hilbert-adjoint`, and
$S\mapsto U^*SU$ is inverse to $\alpha_U$. If $U=cW$ with $|c|=1$, then
$U^*=\bar cW^*$ and $\alpha_U(T)=c\bar cWTW^*=\alpha_W(T)$. Conversely, suppose
$\alpha_U=\alpha_W$, and let $C=W^*U\in B(H)$. Multiplying $UTU^*=WTW^*$ by $W^*$ on the
left and by $U$ on the right gives $CT=TC$ for every $T\in B(H)$. If $H=0$, then $U=W$
and $c=1$ will do.
Otherwise fix $y\in H$ with $y\neq0$. For $x\in H$, {prf:ref}`prop-rank-one-operators`
gives $\theta_{Cx,y}=C\theta_{x,y}=\theta_{x,y}C=\theta_{x,C^*y}$, and evaluating at $y$
gives $\|y\|^2Cx=\langle y,C^*y\rangle x$. So $C=cI$ with $c=\langle Cy,y\rangle/\|y\|^2$,
and $U=WW^*U=WC=cW$. Since $U$ and $W$ are isometries and $H\neq0$, $|c|=1$.
:::

(sec-hso-positive)=
## Positive operators and projections

:::{prf:definition} Positive operators
:label: def-positive-operator

Let $E$ be an inner product space. A linear map $T\colon E\to E$ is *positive*,
$T\geq0$, if it is symmetric and $\langle Tx,x\rangle\geq0$ for every $x\in E$; the
number $\langle Tx,x\rangle=\langle x,Tx\rangle=\overline{\langle Tx,x\rangle}$ is real
for symmetric $T$. For linear maps $S,T\colon E\to E$, $S\leq T$ means that $T-S$ is
positive. For a Hilbert space $H$, an operator $T\in B(H)$ is positive if and only if
$T^*=T$ and $\langle Tx,x\rangle\geq0$ for every $x\in H$
({prf:ref}`prop-self-adjoint-symmetric`).
:::

:::{prf:proposition} Positive operators
:label: prop-hilbert-positive-operators

Let $E$ be an inner product space and $H$, $K$, and $L$ Hilbert spaces.

1. If $\mathbb{F}=\mathbb{C}$, a linear map $T\colon E\to E$ is positive if and only
   if $\langle Tx,x\rangle\geq0$ for every $x\in E$.
1. $0$ and $I$ are positive; if $S$ and $T$ are positive and $\lambda\geq0$, then
   $S+T$ and $\lambda T$ are positive; and if $T\neq0$ is positive and
   $\lambda\in\mathbb{F}$, then $\lambda T$ is positive if and only if $\lambda\geq0$.
1. The relation $\leq$ is a partial order on the linear maps of $E$ into itself, and
   $S\leq T$ implies $S+R\leq T+R$ and $\lambda S\leq\lambda T$ for every linear map $R$
   and every $\lambda\geq0$.
1. If $T\in B(H)$ is positive, then $STS^*\geq0$ for every $S\in B(H,K)$ and
   $S^*TS\geq0$ for every $S\in B(K,H)$. In particular $S^*S\geq0$ and $SS^*\geq0$ for
   every $S\in B(H,K)$.
1. For $P\in B(H,K)$ and $Q\in B(H,L)$, $\|Px\|\leq\|Qx\|$ for every $x\in H$ if and
   only if $P^*P\leq Q^*Q$. In particular $\|P\|\leq1$ if and only if $P^*P\leq I$.
1. If $T\colon E\to E$ is a bijective positive linear map, then $T^{-1}$ is positive.
1. $\theta_{w,w}\geq0$ for every $w\in H$ ({prf:ref}`def-rank-one-operator`).
:::

:::{prf:proof}
(1) A positive map has $\langle Tx,x\rangle\geq0$. Conversely, if every
$\langle Tx,x\rangle$ is real, $T$ is symmetric by {prf:ref}`prop-quadratic-form`.

(2) $\langle Ix,x\rangle=\|x\|^2$. Sums of symmetric maps are symmetric, and so is
$\lambda T$ for real $\lambda$, since
$\langle\lambda Tx,y\rangle=\lambda\langle x,Ty\rangle=\langle x,\lambda Ty\rangle$; and
$\langle(S+T)x,x\rangle=\langle Sx,x\rangle+\langle Tx,x\rangle$,
$\langle\lambda Tx,x\rangle=\lambda\langle Tx,x\rangle$. If $T\neq0$ is positive, there is
$x$ with $\langle Tx,x\rangle\neq0$ ({prf:ref}`prop-quadratic-form`), so
$\langle Tx,x\rangle>0$; if $\lambda T$ is positive, then
$\lambda=\langle\lambda Tx,x\rangle/\langle Tx,x\rangle\geq0$.

(3) $T\leq T$ since $0$ is positive, and $S\leq T\leq R$ gives $S\leq R$ since
$R-S=(R-T)+(T-S)$. If $S\leq T$ and $T\leq S$, then $D=T-S$ is symmetric with
$\langle Dx,x\rangle\geq0$ and $\langle Dx,x\rangle\leq0$ for all $x$, so $D=0$ by
{prf:ref}`prop-quadratic-form`. Finally $(T+R)-(S+R)=T-S$ and
$\lambda T-\lambda S=\lambda(T-S)$, which is positive by (2).

(4) $STS^*$ is self-adjoint by {prf:ref}`prop-self-adjoint-symmetric`, and
$\langle STS^*y,y\rangle=\langle TS^*y,S^*y\rangle\geq0$; similarly for $S^*TS$. The
case $T=I$ gives the last assertion.

(5) $Q^*Q-P^*P$ is self-adjoint ({prf:ref}`prop-hilbert-adjoint`
and {prf:ref}`prop-self-adjoint-symmetric`) and
$\langle(Q^*Q-P^*P)x,x\rangle=\|Qx\|^2-\|Px\|^2$, so it is positive if and only if
$\|Px\|\leq\|Qx\|$ for all $x$. The case $Q=I$ gives the second assertion, since
$\|P\|\leq1$ means $\|Px\|\leq\|x\|$ for all $x$.

(6) For $x,y\in E$,
$\langle T^{-1}x,y\rangle=\langle T^{-1}x,TT^{-1}y\rangle=\langle TT^{-1}x,T^{-1}y\rangle=
\langle x,T^{-1}y\rangle$, and with $u=T^{-1}x$,
$\langle T^{-1}x,x\rangle=\langle u,Tu\rangle=\langle Tu,u\rangle\geq0$.

(7) By {prf:ref}`prop-rank-one-operators`, $\theta_{w,w}^*=\theta_{w,w}$ and
$\langle\theta_{w,w}z,z\rangle=|\langle z,w\rangle|^2\geq0$.
:::

:::{prf:lemma} Coercive operators are invertible
:label: lem-coercive-invertible

Let $H$ be a Hilbert space, $T\in B(H)$, and $c>0$ with $c\|x\|^2\leq|\langle Tx,x\rangle|$
for every $x\in H$. Then $\|x\|\leq c^{-1}\|Tx\|$ for every $x\in H$, and $T$ is
invertible, with $\|T^{-1}\|\leq c^{-1}$. Compare the Lax–Milgram theorem
({prf:ref}`thm-lax-milgram`).
:::

:::{prf:proof}
By the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`),
$c\|x\|^2\leq|\langle Tx,x\rangle|\leq\|Tx\|\,\|x\|$, so $c\|x\|\leq\|Tx\|$. Hence $T$ is
injective, and $\operatorname{ran}T$ is closed: if $Tx_n\to y$, then $(x_n)$ is a Cauchy
sequence, since $\|x_n-x_m\|\leq c^{-1}\|Tx_n-Tx_m\|$, and its limit $x$ satisfies $Tx=y$. If
$y\perp\operatorname{ran}T$, then $c\|y\|^2\leq|\langle Ty,y\rangle|=0$, so
$(\operatorname{ran}T)^\perp=0$ and $\operatorname{ran}T=(\operatorname{ran}T)^{\perp\perp}=H$
by {prf:ref}`prop-orthogonal-complement`. So $T$ is bijective, and the inequality
applied to $x=T^{-1}y$ gives $\|T^{-1}y\|\leq c^{-1}\|y\|$.
:::

:::{prf:proposition} Positive operators and the spectrum
:label: prop-positive-spectrum

Let $H$ be a Hilbert space.

1. If $T\in B(H)$ is positive, then $T-\lambda I$ is invertible for every real
   $\lambda<0$.
1. If $H$ is a complex Hilbert space, the following are equivalent for $T\in B(H)$:
   (a) $T$ is positive ({prf:ref}`def-positive-operator`); (b) $T$ is a positive
   element of the C\*-algebra $B(H)$ ({prf:ref}`def-cstar-algebra` and
   {prf:ref}`prop-bh-cstar-algebra`), that is, $T^*=T$ and
   $\sigma(T)\subseteq[0,\infty)$; (c) $T=A^*A$ for some $A\in B(H)$. So the order of
   {prf:ref}`def-positive-operator` on the self-adjoint operators is the order of
   the C\*-algebra $B(H)$.
:::

:::{prf:proof}
(1) For $\lambda<0$,
$\langle(T-\lambda I)x,x\rangle=\langle Tx,x\rangle-\lambda\|x\|^2\geq|\lambda|\,\|x\|^2$,
and {prf:ref}`lem-coercive-invertible` applies with $c=|\lambda|$.

(2) (a) implies (b): $T^*=T$, so $\sigma(T)\subseteq\mathbb{R}$ by
{prf:ref}`cor-spectrum-special`, and for real $\lambda<0$ the operator
$\lambda I-T=-(T-\lambda I)$ is invertible by (1), so $\lambda\notin\sigma(T)$
({prf:ref}`def-spectrum`). (b) implies (c): by {prf:ref}`cor-square-root`, $T$
has a positive square root $S$ in $B(H)$; $S$ is self-adjoint, so $T=S^2=S^*S$. (c)
implies (a) by {prf:ref}`prop-hilbert-positive-operators`. Both orders are defined by
$S\leq T$ if and only if $T-S$ is positive, so they agree on the self-adjoint operators.
:::

:::{prf:proposition} Projections
:label: prop-projections

Let $H$ be a Hilbert space.

1. For $P\in B(H)$ with $P^2=P$, the following are equivalent:
   (a) $(\operatorname{ran}P)^\perp=\ker P$; (b) $P$ is normal; (c) $P$ is self-adjoint,
   that is, $P$ is a projection; (d) $P$ is positive.
1. For a closed subspace $M$ of $H$, the orthogonal projection $P_M$ onto $M$
   ({prf:ref}`thm-closed-convex-projection`) is a projection with range $M$. Every
   projection $P$ has closed range and is the orthogonal projection onto it. So
   $M\mapsto P_M$ is a bijection of the closed subspaces of $H$ onto the projections in
   $B(H)$, and two projections are equal if and only if their ranges are.
1. For closed subspaces $M$ and $N$ of $H$, $P_M\leq P_N$ if and only if
   $M\subseteq N$, and then $P_N-P_M$ is a projection.
1. For $w\in H$ with $\|w\|=1$, the rank-one operator $\theta_{w,w}$ is a projection.
1. Let $E$ be an inner product space with $E=U\oplus V$ for subspaces $U$ and $V$, and
   let $Q(u+v)=u$ for $u\in U$ and $v\in V$. Then $Q$ is symmetric if and only if
   $U\perp V$.
:::

:::{prf:proof}
(1) A self-adjoint operator commutes with its adjoint, so (c) implies (b); (b) implies (a) by
{prf:ref}`prop-normal-operators`. Suppose (a). For $x,y\in H$, $x-Px\in\ker P$,
since $P(x-Px)=Px-P^2x=0$, and $Py\in\operatorname{ran}P$, so $\langle x-Px,Py\rangle=0$;
likewise $\langle Px,y-Py\rangle=0$. Hence
$\langle Px,y\rangle=\langle Px,Py\rangle=\langle x,Py\rangle$, $P$ is symmetric, and
self-adjoint by {prf:ref}`prop-self-adjoint-symmetric`. If $P$ is self-adjoint,
then $\langle Px,x\rangle=\langle P^2x,x\rangle=\langle Px,Px\rangle\geq0$, so (c)
implies (d); and a positive operator is symmetric, hence self-adjoint.

(2) By {prf:ref}`thm-closed-convex-projection`, $P_Mx$ is the point $u\in M$ with
$x-u\perp M$; so $P_Mx=x$ for $x\in M$, and $\operatorname{ran}P_M=M$. By
{prf:ref}`prop-orthogonal-projection`, $P_M^2=P_M$ and
$\langle P_Mx,y\rangle=\langle x,P_My\rangle$, so $P_M$ is self-adjoint
({prf:ref}`prop-self-adjoint-symmetric`). Let $P$ be a projection and
$M=\operatorname{ran}P$. If $x=Py$, then $Px=P^2y=x$; so $M=\ker(I-P)$, which is closed.
For $x\in H$, $Px\in M$ and $x-Px\in\ker P=M^\perp$ by (1), so $Px=P_Mx$. Hence
$M\mapsto P_M$ is onto the projections, and it is injective since
$\operatorname{ran}P_M=M$.

(3) If $M\subseteq N$, then $P_NP_M=P_M$, since $P_N$ fixes $N\supseteq\operatorname{ran}P_M$,
and taking adjoints $P_MP_N=P_M$. So
$(P_N-P_M)^2=P_N-P_M-P_M+P_M=P_N-P_M$, and $P_N-P_M$ is a self-adjoint idempotent, a
projection, hence positive by (1): $P_M\leq P_N$. Conversely, suppose $P_M\leq P_N$ and
let $x\in M$. Then $\langle P_Nx,x\rangle\geq\langle P_Mx,x\rangle=\|x\|^2$, while
$\langle P_Nx,x\rangle=\|P_Nx\|^2$ as in (1), and
$\|x\|^2=\|P_Nx\|^2+\|x-P_Nx\|^2$ since $x-P_Nx\perp P_Nx$. So $x=P_Nx\in N$.

(4) By {prf:ref}`prop-rank-one-operators`, $\theta_{w,w}$ is self-adjoint and
idempotent.

(5) If $U\perp V$, then for $u,u'\in U$ and $v,v'\in V$,
$\langle Q(u+v),u'+v'\rangle=\langle u,u'\rangle=\langle u+v,Q(u'+v')\rangle$.
Conversely, if $Q$ is symmetric, then
$\langle u,v\rangle=\langle Qu,v\rangle=\langle u,Qv\rangle=0$ for $u\in U$ and $v\in V$.
:::

:::{prf:definition} Absolute value of an operator
:label: def-operator-absolute-value

Let $H$ and $K$ be complex Hilbert spaces and $T\in B(H,K)$. The operator $T^*T\in B(H)$
is positive ({prf:ref}`prop-hilbert-positive-operators`), so it is a positive element of
the C\*-algebra $B(H)$ ({prf:ref}`prop-positive-spectrum`). The
*absolute value* of $T$ is its unique positive square root
$|T|=(T^*T)^{1/2}$ ({prf:ref}`cor-square-root`): the unique positive operator
$S\in B(H)$ with $S^2=T^*T$.
:::

:::{prf:proposition} Properties of the absolute value
:label: prop-operator-absolute-value

Let $H$, $K$, and $L$ be complex Hilbert spaces and $T\in B(H,K)$.

1. $|T|$ is positive, hence self-adjoint, and $|T|^2=T^*T$.
1. $\||T|x\|=\|Tx\|$ for every $x\in H$, $\ker|T|=\ker T$, $\||T|\|=\|T\|$, and
   $|T|=0$ if and only if $T=0$.
1. For $S\in B(H)$, $|S|=S$ if and only if $S$ is positive, and $|S|=-S$ if and only
   if $-S$ is positive. In particular $||T||=|T|$, $|T^*T|=T^*T$, $|TT^*|=TT^*$, and
   $|I|=I$.
1. $|{-T}|=|T|$, $|\lambda T|=|\lambda|\,|T|$ for $\lambda\in\mathbb{C}$, and
   $|VT|=|T|$ for every isometry $V\in B(K,L)$.
:::

:::{prf:proof}
By {prf:ref}`prop-positive-spectrum`, the positive operators on a complex Hilbert
space are the positive elements of the C\*-algebra $B(H)$, so by
{prf:ref}`cor-square-root` a positive operator $S$ with $S^2=T^*T$ is $|T|$.

(1) holds by definition. (2) $\||T|x\|^2=\langle|T|^2x,x\rangle=\langle T^*Tx,x\rangle=\|Tx\|^2$;
the other assertions follow, since the norm is the supremum of $\|Tx\|$ over
$\|x\|\leq1$.

(3) If $S$ is positive, then $S$ is a positive square root of $S^2=S^*S$, so $|S|=S$;
conversely $|S|$ is positive by (1). If $-S$ is positive, then $S$ is self-adjoint and
$-S$ is a positive square root of $S^*S$, so $|S|=-S$; conversely $-S=|S|$ is positive.
The operators $|T|$, $T^*T$, $TT^*$, and $I$ are positive
({prf:ref}`prop-hilbert-positive-operators`), which gives the rest.

(4) $(-T)^*(-T)=T^*T$, and $(\lambda T)^*(\lambda T)=|\lambda|^2T^*T$
({prf:ref}`prop-hilbert-adjoint`), of which $|\lambda|\,|T|$ is a positive square
root. For an isometry $V$, $V^*V=I$ ({prf:ref}`prop-isometries-unitaries`), so
$(VT)^*(VT)=T^*V^*VT=T^*T$.
:::

(sec-hso-eigenvalues)=
## Eigenvalues and the spectral theorem in finite dimension

:::{prf:proposition} Eigenvalues of symmetric maps
:label: prop-self-adjoint-eigenvalues

Let $E$ be an inner product space and $T\colon E\to E$ a symmetric linear map.

1. Every eigenvalue of $T$ is real.
1. Eigenspaces of distinct eigenvalues are orthogonal: $E_\lambda(T)\perp E_\mu(T)$ for
   $\lambda\neq\mu$.
1. $T$ maps $E_\mu(T)^\perp$ into itself for every $\mu\in\mathbb{F}$. The orthogonal
   complement $W$ of the sum of all eigenspaces of $T$ satisfies $TW\subseteq W$, and the
   restriction of $T$ to $W$ has no eigenvalue.
1. If $T$ is positive, its eigenvalues are $\geq0$; if $\langle Tx,x\rangle>0$ for
   every $x\neq0$, they are $>0$.
:::

:::{prf:proof}
(1) If $Tx=\lambda x$ with $x\neq0$, then
$\lambda\|x\|^2=\langle Tx,x\rangle=\langle x,Tx\rangle=\bar\lambda\|x\|^2$.
(2) For $x\in E_\lambda(T)$ and $y\in E_\mu(T)$ with $y\neq0$,
$\lambda\langle x,y\rangle=\langle Tx,y\rangle=\langle x,Ty\rangle=\bar\mu\langle x,y\rangle=
\mu\langle x,y\rangle$ by (1), so $\langle x,y\rangle=0$.
(3) For $x\perp E_\mu(T)$ and $w\in E_\mu(T)$,
$\langle Tx,w\rangle=\langle x,Tw\rangle=\bar\mu\langle x,w\rangle=0$. The space $W$ is the
intersection of the spaces $E_\mu(T)^\perp$, so $TW\subseteq W$. If $x\in W$ and
$Tx=\lambda x$, then $x\in E_\lambda(T)$ and $x\perp x$, so $x=0$.
(4) If $Tx=\lambda x$ with $x\neq0$, then $\lambda\|x\|^2=\langle Tx,x\rangle$.
:::

:::{prf:proposition} Rayleigh quotient and norm
:label: prop-rayleigh-norm

Let $E$ be an inner product space and $T\in B(E)$, and let
$R_T(x)=\operatorname{Re}\langle Tx,x\rangle/\|x\|^2$ for $x\neq0$ and $R_T(0)=0$, the
*Rayleigh quotient* of $T$.

1. $|R_T(x)|\leq\|T\|$ for every $x\in E$.
1. If $T$ is symmetric, then $\|T\|=\sup_{x\in E}|R_T(x)|$.
1. Let $E=H\neq0$ be a Hilbert space and $T$ self-adjoint. Then $T-\lambda I$ is
   invertible for every $\lambda\in\mathbb{F}$ with $|\lambda|>\|T\|$, while $T-\|T\|I$
   or $T+\|T\|I$ is not invertible. So
   $\|T\|=\max\{|\lambda|:\lambda\in\mathbb{F},\ T-\lambda I\text{ is not invertible}\}$;
   for $\mathbb{F}=\mathbb{C}$ this says that the spectral radius of $T$ in $B(H)$
   ({prf:ref}`def-spectrum`) is $\|T\|$.
:::

:::{prf:proof}
(1) $|\operatorname{Re}\langle Tx,x\rangle|\leq\|Tx\|\,\|x\|\leq\|T\|\,\|x\|^2$ by the
Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`).

(2) Let $M=\sup_x|R_T(x)|$, so $M\leq\|T\|$ by (1). Since $T$ is symmetric,
$\langle Tz,z\rangle$ is real and $|\langle Tz,z\rangle|\leq M\|z\|^2$ for every $z$. For
unit vectors $x$ and $y$,
$\langle T(x\pm y),x\pm y\rangle=\langle Tx,x\rangle\pm2\operatorname{Re}\langle Tx,y\rangle+
\langle Ty,y\rangle$,
because $\langle Ty,x\rangle=\langle y,Tx\rangle=\overline{\langle Tx,y\rangle}$, and so
$$
\begin{aligned}
4\operatorname{Re}\langle Tx,y\rangle&=\langle T(x+y),x+y\rangle-\langle T(x-y),x-y\rangle\\
&\leq M(\|x+y\|^2+\|x-y\|^2)=M(2\|x\|^2+2\|y\|^2)=4M.
\end{aligned}
$$
{prf:ref}`lem-operator-norm-inner` gives $\|T\|\leq M$.

(3) For $|\lambda|>\|T\|$,
$|\langle(T-\lambda I)x,x\rangle|\geq|\lambda|\,\|x\|^2-|\langle Tx,x\rangle|
\geq(|\lambda|-\|T\|)\|x\|^2$, so $T-\lambda I$ is invertible by
{prf:ref}`lem-coercive-invertible`. Since $R_T(tx)=R_T(x)$ for $t\neq0$, (2) and
{prf:ref}`prop-self-adjoint-symmetric` give unit vectors $x_n$ with
$|\langle Tx_n,x_n\rangle|\to\|T\|$, where $\langle Tx_n,x_n\rangle$ is real; passing to
a subsequence, $\langle Tx_n,x_n\rangle\to\mu$ with $\mu=\|T\|$ or $\mu=-\|T\|$. Then
$$
\|(T-\mu I)x_n\|^2=\|Tx_n\|^2-2\mu\langle Tx_n,x_n\rangle+\mu^2
\leq2\|T\|^2-2\mu\langle Tx_n,x_n\rangle\to0.
$$
If $T-\mu I$ had a bounded inverse $A$, then
$1=\|x_n\|\leq\|A\|\,\|(T-\mu I)x_n\|\to0$, which is absurd.
:::

:::{prf:theorem} Extreme values of the Rayleigh quotient
:label: thm-rayleigh-quotient

Let $H$ be a Hilbert space, $T\in B(H)$ self-adjoint, and $x_0\in H$ with $x_0\neq0$.

1. If the real function $x\mapsto\langle Tx,x\rangle$ attains its maximum on the
   sphere $\{x:\|x\|=\|x_0\|\}$ at $x_0$, then $Tx_0=Mx_0$ with
   $M=\sup_{x\neq0}R_T(x)$; if it attains its minimum there at $x_0$, then $Tx_0=mx_0$
   with $m=\inf_{x\neq0}R_T(x)$.
1. If $E\neq0$ is a finite-dimensional inner product space and $S\colon E\to E$ a
   symmetric linear map, then $\sup_{x\neq0}R_S(x)$ and $\inf_{x\neq0}R_S(x)$ are
   eigenvalues of $S$.
:::

:::{prf:proof}
(1) $T$ is symmetric ({prf:ref}`prop-self-adjoint-symmetric`), so
$\langle Tx,x\rangle$ is real. For $x\neq0$ let $t=\|x_0\|/\|x\|$; then $\|tx\|=\|x_0\|$ and
$R_T(x)=R_T(tx)=\langle T(tx),tx\rangle/\|x_0\|^2\leq\langle Tx_0,x_0\rangle/\|x_0\|^2=R_T(x_0)$.
So $M=R_T(x_0)$, and $A=MI-T$ is symmetric with
$\langle Ax,x\rangle=\|x\|^2(M-R_T(x))\geq0$ for all $x$ and $\langle Ax_0,x_0\rangle=0$.
For $y\in H$ and real $t$,
$$
0\leq\langle A(x_0+ty),x_0+ty\rangle=
2t\operatorname{Re}\langle Ax_0,y\rangle+t^2\langle Ay,y\rangle,
$$
since $\langle Ay,x_0\rangle=\langle y,Ax_0\rangle=\overline{\langle Ax_0,y\rangle}$. Dividing
by $t$ and letting $t\to0$ from above and from below gives
$\operatorname{Re}\langle Ax_0,y\rangle=0$; with $y=Ax_0$, $\|Ax_0\|^2=0$, that is,
$Tx_0=Mx_0$. The case of a minimum follows by applying this to $-T$, since
$R_{-T}=-R_T$.

(2) $E$ is a Hilbert space ({prf:ref}`thm-finite-dimensional-norms`), so $S$ is a
self-adjoint operator by {prf:ref}`thm-hellinger-toeplitz`. The unit sphere of $E$ is
a closed subset of the closed unit ball, which is compact by
{prf:ref}`thm-riesz-compact-ball`, and it is nonempty since $E\neq0$. The function
$x\mapsto\langle Sx,x\rangle$ is continuous, by the Cauchy–Schwarz inequality
({prf:ref}`prop-cauchy-schwarz`), so it attains its maximum and its minimum on the
unit sphere, and (1) applies.
:::

:::{prf:theorem} Spectral theorem in finite dimension
:label: thm-finite-dimensional-spectral-theorem

Let $E$ be an inner product space of finite dimension $n$ and $T\colon E\to E$ a
symmetric linear map.

1. $T$ has finitely many eigenvalues, all real, and $E$ is the orthogonal direct sum
   of the eigenspaces $E_\mu(T)$, $\mu$ an eigenvalue of $T$.
1. There are an orthonormal basis $e_1,\dots,e_n$ of $E$ and real numbers
   $\lambda_1\geq\lambda_2\geq\dots\geq\lambda_n$ with $Te_i=\lambda_ie_i$. Every
   $\lambda_i$ is an eigenvalue of $T$, every eigenvalue $\mu$ occurs exactly
   $\dim E_\mu(T)$ times among the $\lambda_i$, the matrix of $T$ in this basis is the
   diagonal matrix with entries $\lambda_1,\dots,\lambda_n$, and
   $Tx=\sum_{i=1}^n\lambda_i\langle x,e_i\rangle e_i$ for every $x\in E$.
:::

:::{prf:proof}
(1) The eigenvalues are real and the eigenspaces pairwise orthogonal
({prf:ref}`prop-self-adjoint-eigenvalues`). Orthogonal subspaces are independent:
if $\sum_\mu x_\mu=0$ with $x_\mu\in E_\mu(T)$, the inner product with $x_\nu$ gives
$\|x_\nu\|^2=0$. So there are at most $n$ eigenvalues, and their eigenspaces span a
subspace $V$ that is their direct sum. Let $W=V^\perp$. By
{prf:ref}`prop-self-adjoint-eigenvalues`, $TW\subseteq W$ and the restriction of
$T$ to $W$, a symmetric map of a finite-dimensional inner product space, has no
eigenvalue; by {prf:ref}`thm-rayleigh-quotient`, $W=0$. Now $E$ is a Hilbert space
and $V$ is closed ({prf:ref}`thm-finite-dimensional-norms`), so
$E=V\oplus V^\perp=V$ by {prf:ref}`prop-orthogonal-complement`.

(2) Each $E_\mu(T)$ is a finite-dimensional inner product space, so it has a finite
orthonormal basis, which is a basis of the vector space $E_\mu(T)$
({prf:ref}`thm-orthonormal-basis-existence`(3)); it has $\dim E_\mu(T)$ elements, all
eigenvectors of eigenvalue $\mu$. By (1) the union of these bases is an orthonormal basis
of $E$; ordering it by decreasing eigenvalues gives $e_1,\dots,e_n$ and
$\lambda_1\geq\dots\geq\lambda_n$ with the stated properties. Finally
$x=\sum_i\langle x,e_i\rangle e_i$
({prf:ref}`thm-orthonormal-basis-characterisation`(4)), so
$Tx=\sum_i\lambda_i\langle x,e_i\rangle e_i$, and the matrix of $T$ is diagonal.
:::

:::{prf:corollary} Trace, determinant, and positivity
:label: cor-spectral-invariants

Let $E$ be an inner product space of finite dimension $n$, $T\colon E\to E$ a symmetric
linear map, and $\lambda_1\geq\dots\geq\lambda_n$ as in
{prf:ref}`thm-finite-dimensional-spectral-theorem`. The space $E$ is a Hilbert space
({prf:ref}`thm-finite-dimensional-norms`), so the rank-one operators $\theta_{x,y}$ of
$E$ are defined ({prf:ref}`def-rank-one-operator`).

1. $\det(XI-T)=\prod_{i=1}^n(X-\lambda_i)$, $\det T=\prod_{i=1}^n\lambda_i$, and
   $\operatorname{tr}T=\sum_{i=1}^n\lambda_i$.
1. For every linear map $S\colon E\to E$ and every orthonormal basis $b_1,\dots,b_n$ of
   $E$, $\operatorname{tr}S=\sum_{i=1}^n\langle Sb_i,b_i\rangle$; in particular
   $\operatorname{tr}\theta_{x,y}=\langle x,y\rangle$ for $x,y\in E$.
1. If $T$ is positive, then $\lambda_i\geq0$ for every $i$ and $\operatorname{tr}T\geq0$.
   A linear map $S\colon E\to E$ is positive if and only if
   $S=\sum_{k=1}^m\theta_{u_k,u_k}$ for some vectors $u_1,\dots,u_m$ of $E$.
:::

:::{prf:proof}
(1) The matrix of $T$ in the basis $e_1,\dots,e_n$ is diagonal with entries
$\lambda_1,\dots,\lambda_n$ ({prf:ref}`thm-finite-dimensional-spectral-theorem`).

(2) The diagonal entries of the matrix of $S$ in the basis $(b_i)$ are
$\langle Sb_i,b_i\rangle$ ({prf:ref}`prop-adjoint-finite-dimensional`). For
$S=\theta_{x,y}$ this gives, with $y=\sum_i\langle y,b_i\rangle b_i$
({prf:ref}`thm-orthonormal-basis-characterisation`(4)),
$\sum_i\langle b_i,y\rangle\langle x,b_i\rangle=
\big\langle x,\sum_i\langle y,b_i\rangle b_i\big\rangle=\langle x,y\rangle$.

(3) The $\lambda_i$ are eigenvalues, so $\lambda_i\geq0$ if $T$ is positive
({prf:ref}`prop-self-adjoint-eigenvalues`), and then
$\operatorname{tr}T=\sum_i\lambda_i\geq0$ by (1). A sum of operators $\theta_{u,u}$ is
positive by {prf:ref}`prop-hilbert-positive-operators`. Conversely, if $S$ is positive, let
$e_i$ and $\lambda_i\geq0$ be as in
{prf:ref}`thm-finite-dimensional-spectral-theorem` for $S$, and
$u_i=\lambda_i^{1/2}e_i$; then
$\sum_i\theta_{u_i,u_i}x=\sum_i\lambda_i\langle x,e_i\rangle e_i=Sx$.
:::

:::{prf:theorem} Simultaneous diagonalisation
:label: thm-simultaneous-diagonalisation

Let $E$ be a finite-dimensional inner product space and $(T_j)_{j\in J}$ a family of
symmetric linear maps of $E$ into itself with $T_jT_k=T_kT_j$ for all $j,k\in J$. For
$\chi\colon J\to\mathbb{F}$ let $E_\chi=\bigcap_{j\in J}E_{\chi(j)}(T_j)$, the joint
eigenspace of $\chi$. Then $E_\chi\perp E_{\chi'}$ for $\chi\neq\chi'$, and the sum of
the subspaces $E_\chi$ is $E$, so that $E$ is their orthogonal direct sum.
:::

:::{prf:proof}
If $\chi\neq\chi'$, then $\chi(j)\neq\chi'(j)$ for some $j$, and
$E_\chi\subseteq E_{\chi(j)}(T_j)\perp E_{\chi'(j)}(T_j)\supseteq E_{\chi'}$ by
{prf:ref}`prop-self-adjoint-eigenvalues`. We show by induction on $\dim E$ that
the $E_\chi$ span $E$, for all families as in the statement. If every $T_j$ is a scalar
multiple $c_jI$ of the identity, which holds in particular when $E=0$, then $E=E_\chi$
for $\chi(j)=c_j$. Otherwise some $T_k$ is not a scalar multiple of $I$, and by
{prf:ref}`thm-finite-dimensional-spectral-theorem`, $E$ is the sum of the eigenspaces
$E_\mu(T_k)$, each of dimension less than $\dim E$. Each $E_\mu(T_k)$ is invariant under
every $T_j$: if $T_kx=\mu x$, then $T_kT_jx=T_jT_kx=\mu T_jx$. The restrictions of the
$T_j$ to $E_\mu(T_k)$ are symmetric and commute, so by induction $E_\mu(T_k)$ is spanned
by their joint eigenspaces, each of which lies in some $E_\chi$. Hence the $E_\chi$ span
$E$.
:::

:::{prf:definition} Singular values
:label: def-finite-dimensional-singular-values

Let $E$ and $F$ be finite-dimensional inner product spaces, $n=\dim E$, and
$T\colon E\to F$ a linear map. The map $T^*T\colon E\to E$
({prf:ref}`prop-adjoint-finite-dimensional`) is positive
({prf:ref}`prop-hilbert-positive-operators`), so its eigenvalues, listed as in
{prf:ref}`thm-finite-dimensional-spectral-theorem`, are
$\mu_1\geq\mu_2\geq\dots\geq\mu_n\geq0$ ({prf:ref}`cor-spectral-invariants`). The
*singular values* of $T$ are $s_k(T)=\mu_k^{1/2}$ for $1\leq k\leq n$, and
$s_k(T)=0$ for $k>n$.
:::

For an operator $T$ between arbitrary Hilbert spaces, $s_k(T)$ is defined as the distance from $T$ to
the operators of rank less than $k$ ({prf:ref}`def-approximation-numbers`). In finite
dimension the two definitions agree ({prf:ref}`cor-singular-values-eigenvalues`(1)).

:::{prf:proposition} Singular values
:label: prop-singular-values

Let $E$ and $F$ be finite-dimensional inner product spaces, $n=\dim E$, and
$T\colon E\to F$ a linear map, with singular values $s_1(T),s_2(T),\dots$.

1. $s_k(T)\geq0$ for every $k\geq1$, the sequence $(s_k(T))$ is decreasing, and
   $s_k(T)^2$ is an eigenvalue of $T^*T$ for $k\leq n$.
1. $s_k(T)>0$ if and only if $k\leq\dim\operatorname{ran}T$; so the number of
   nonzero singular values is the rank of $T$.
1. $T$ is injective if and only if $s_k(T)>0$ for every $k\leq n$.
1. $T=0$ if and only if $s_k(T)=0$ for every $k$.
:::

:::{prf:proof}
(1) follows from {prf:ref}`def-finite-dimensional-singular-values`. (2) By
{prf:ref}`thm-finite-dimensional-spectral-theorem`, the eigenvalue $0$ occurs
$\dim\ker(T^*T)$ times among $\mu_1,\dots,\mu_n$ (no times if $T^*T$ is injective), and
$\ker(T^*T)=\ker T$ ({prf:ref}`prop-hilbert-adjoint`). So exactly
$n-\dim\ker T=\dim\operatorname{ran}T$ of the $\mu_k$ are positive, and since the
sequence is decreasing these are $\mu_1,\dots,\mu_r$ with $r=\dim\operatorname{ran}T$.
(3) and (4) follow, since $T$ is injective if and only if $r=n$, and $T=0$ if and only
if $r=0$.
:::

(sec-hso-ergodic)=
## The weak operator topology and the mean ergodic theorem

:::{prf:proposition} Continuity of the adjoint
:label: prop-adjoint-wot-continuous

Let $H$ be a Hilbert space. The map $T\mapsto T^*$ of $B(H)$ into itself is continuous
for the weak operator topology ({prf:ref}`def-operator-topologies`).
:::

:::{prf:proof}
The weak operator topology is the weakest topology for which the functions
$\varphi_{u,v}(T)=\langle Tu,v\rangle$, $u,v\in H$, are continuous, so the sets
$\varphi_{u,v}^{-1}(G)$, $G\subseteq\mathbb{F}$ open, form a subbasis of it. Hence a map
$g$ of $B(H)$ into itself is continuous for this topology as soon as every
$\varphi_{u,v}\circ g$ is, since $g^{-1}(\varphi_{u,v}^{-1}(G))=(\varphi_{u,v}\circ g)^{-1}(G)$.
For $g(T)=T^*$,
$\varphi_{u,v}(T^*)=\langle T^*u,v\rangle=\overline{\langle v,T^*u\rangle}=
\overline{\langle Tv,u\rangle}=\overline{\varphi_{v,u}(T)}$, which is continuous.
:::

:::{prf:lemma} Mean ergodic theorem in normed spaces
:label: lem-mean-ergodic-normed

Let $X$ be a normed space, $T\colon X\to X$ a linear map with $\|Tx\|\leq\|x\|$ for
every $x$, $F=\{x\in X:Tx=x\}$, and $P\colon X\to X$ a bounded linear map with
$Px\in F$ for every $x\in X$, $Px=x$ for every $x\in F$, and
$\ker P\subseteq\overline{\operatorname{ran}(T-I)}$. For $N\geq1$ let
$A_N=\frac1N\sum_{n=0}^{N-1}T^n$. Then $A_Nx\to Px$ as $N\to\infty$, for every $x\in X$.
:::

:::{prf:proof}
Every $T^n$ has $\|T^nz\|\leq\|z\|$, so $\|A_Nz\|\leq\|z\|$ for all $z$ and $N$. Let $C$
be the set of $z\in X$ with $A_Nz\to0$; it is a subspace. It is closed: if $z$ is in the
closure of $C$ and $\varepsilon>0$, choose $z'\in C$ with $\|z-z'\|<\varepsilon$; then
$\|A_Nz\|\leq\|z-z'\|+\|A_Nz'\|$, so $\limsup_N\|A_Nz\|\leq\varepsilon$. It contains
$\operatorname{ran}(T-I)$, since the sum telescopes:
$A_N(Tz-z)=\frac1N(T^Nz-z)$, of norm at most $2\|z\|/N$. Hence
$\ker P\subseteq\overline{\operatorname{ran}(T-I)}\subseteq C$. For $x\in X$, $Px\in F$,
so $P(x-Px)=Px-Px=0$ and $A_N(x-Px)\to0$; and $A_NPx=Px$, since $T^nPx=Px$. So
$A_Nx\to Px$.
:::

:::{prf:theorem} Mean ergodic theorem
:label: thm-mean-ergodic-hilbert

Let $H$ be a Hilbert space and $T\in B(H)$ with $\|T\|\leq1$, let $F=\ker(T-I)$ be the
closed subspace of fixed points of $T$ and $P$ the orthogonal projection onto $F$
({prf:ref}`thm-closed-convex-projection`). Then for every $x\in H$
$$
\frac1N\sum_{n=0}^{N-1}T^nx\to Px\quad\text{as }N\to\infty.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-closed-convex-projection`, $Px$ is the point $u\in F$ with
$x-u\perp F$. So $Px\in F$, $Px=x$ for $x\in F$, and $\ker P=F^\perp$: if $x\perp F$,
then $u=0$, and if $Px=0$, then $x=x-Px\perp F$. By {prf:ref}`lem-mean-ergodic-normed`
it suffices to show $F^\perp\subseteq\overline{\operatorname{ran}(T-I)}$. Let
$x\perp\operatorname{ran}(T-I)$. Then $\langle Ty,x\rangle=\langle y,x\rangle$ for every
$y$, in particular $\langle Tx,x\rangle=\|x\|^2$, and
$$
\|Tx-x\|^2=\|Tx\|^2-2\operatorname{Re}\langle Tx,x\rangle+\|x\|^2
\leq\|x\|^2-2\|x\|^2+\|x\|^2=0,
$$
so $x\in F$. Thus $(\operatorname{ran}(T-I))^\perp\subseteq F$, and taking orthogonal
complements, $F^\perp\subseteq(\operatorname{ran}(T-I))^{\perp\perp}=
\overline{\operatorname{ran}(T-I)}$ by {prf:ref}`prop-orthogonal-complement`.
:::

% history

Hilbert treated bounded forms in infinitely many variables in 1906 {cite:p}`Hilbert1906`. F.
Riesz made the operators themselves the object of study, on the space of square-summable
sequences, in a book of 1913 {cite:p}`Riesz1913`. Hellinger and Toeplitz proved in 1910 that a
bilinear form in infinitely many variables that converges for all square-summable sequences is
bounded (§10 of {cite}`HellingerToeplitz1910`). For symmetric operators defined on the whole of
a Hilbert space von Neumann stated the result in 1929 as the known theorem of Toeplitz (Satz 48
of {cite}`vonNeumann1929Operators`); it is {prf:ref}`thm-hellinger-toeplitz`, whose proof by the
closed graph theorem is in the books of Davidson (Example 2.4.13 of {cite}`Davidson2025`) and of
Reed and Simon (Section III.5, p. 84 of {cite}`ReedSimon1980`).

In the same paper von Neumann developed the theory of operators on an abstract Hilbert space. It
has the correspondence between projections and closed subspaces, and the conditions under which
the product, the sum, or the difference of two projections is a projection (Sätze 15 and 17 of
{cite}`vonNeumann1929Operators`); the adjoint $R^*$ of a bounded operator $R$ is in its
appendix, with the remark that for matrices it is the conjugate transpose. Normal operators were
treated by von Neumann in another paper of 1929, on algebras of operators and their weak
topologies {cite:p}`vonNeumann1929Algebra`. The adjoint of an operator between arbitrary Banach
spaces was introduced by Banach in the same year {cite:p}`Banach1929II`. The absolute value is
one of the factors in the decomposition of a closed, densely defined operator that von Neumann
gave in 1932 {cite:p}`vonNeumann1932Adjungierte`.

Schmidt studied in 1907 integral equations whose kernel need not be symmetric, by means of pairs
of functions $\varphi$ and $\psi$ such that the operator with the given kernel maps $\psi$ to a
multiple of $\varphi$ and the operator with the transposed kernel maps $\varphi$ to the same
multiple of $\psi$ (§14 of {cite}`Schmidt1907`). The positive factors that occur in this way are
the nonzero singular values of the operator.

Von Neumann proved in 1932 that the means of a one-parameter group of unitary operators converge
to the projection onto the fixed vectors, and applied this to the flows of mechanics (pp. 72–74
of {cite}`vonNeumann1932Ergodic`). The analogue for the powers of one unitary operator $U$ is
deduced from the spectral theorem in Rudin's book (Theorem 12.44 of {cite}`Rudin1991`). Reed and
Simon prove it without that theorem, by an argument that they credit to F. Riesz: the space is the
sum of the fixed vectors and of the closure of the range of $I-U$ (Theorem II.11, pp. 57–58, and p.
62 of {cite}`ReedSimon1980`). The proof given here is of the same kind.
{prf:ref}`thm-mean-ergodic-hilbert`, for contractions, is an exercise in the book of Brezis,
which connects it with the names of Kakutani and Yosida (Exercise 5.21 of {cite}`Brezis2011`).

The text follows the books of Davidson {cite:p}`Davidson2025`, Rudin {cite:p}`Rudin1991`, and
Brezis {cite:p}`Brezis2011`, and in finite dimension the textbook of Axler {cite:p}`Axler2015`.
Many of the results are also in the books of Weidmann {cite:p}`Weidmann1980`, Bourbaki (Chapter
V, §4 of {cite}`Bourbaki1987TVS`), and Reed and Simon (Sections VI.2 and VI.4 of
{cite}`ReedSimon1980`). A self-adjoint operator is also called Hermitian, and Weidmann calls
non-negative the operators called positive here (Section 4.6 of {cite}`Weidmann1980`). Reed and
Simon define positive operators on a Hilbert space by the inequality $\langle Tx,x\rangle\geq0$
alone, which is the same notion for complex scalars, but not for real ones (p. 195 of
{cite}`ReedSimon1980`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/Analysis/InnerProductSpace/LinearMap.lean` (by Zhouhang Zhou, Sébastien
Gouëzel, and Frédéric Dupuis), `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`
(by Frédéric Dupuis and Heather Macbeth),
`Mathlib/Analysis/InnerProductSpace/Symmetric.lean` (by Moritz Doll, Frédéric
Dupuis, and Heather Macbeth), `Mathlib/Analysis/InnerProductSpace/Positive.lean`
(by Anatole Dedecker), `Mathlib/Analysis/InnerProductSpace/StarOrder.lean` and
`Mathlib/Analysis/CStarAlgebra/ContinuousLinearMap.lean` (by Jireh Loreaux),
`Mathlib/Analysis/InnerProductSpace/Spectrum.lean` (by Heather Macbeth),
`Mathlib/Analysis/InnerProductSpace/Rayleigh.lean` (by Heather Macbeth and
Frédéric Dupuis), `Mathlib/Analysis/InnerProductSpace/Abs.lean` (by Tjeerd Jan
Heeringa), `Mathlib/Analysis/InnerProductSpace/JointEigenspace.lean` (by Jon
Bannon, Jack Cheverton, and Samyak Dhar Tuladhar),
`Mathlib/Analysis/InnerProductSpace/Semisimple.lean` (by Oliver Nash),
`Mathlib/Analysis/InnerProductSpace/SingularValues.lean` (by Niels Voss and Arnav
Mehta), `Mathlib/Analysis/InnerProductSpace/WeakOperatorTopology.lean` (by
Frédéric Dupuis), `Mathlib/Analysis/InnerProductSpace/MeanErgodic.lean` (by Yury
Kudryashov), and `Mathlib/Analysis/InnerProductSpace/Trace.lean` (by Iván
Renison), with the general theorems on C\*-algebras that give
{prf:ref}`prop-positive-spectrum` in
`Mathlib/Analysis/CStarAlgebra/ContinuousFunctionalCalculus/Unital.lean` and
`Mathlib/Analysis/CStarAlgebra/Spectrum.lean` (by Jireh Loreaux) and
`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Basic.lean`
(by Frédéric Dupuis). Mathlib's inner product is linear in the second variable, so
that its $\langle x,y\rangle$ is the $\langle y,x\rangle$ of this page, and many of
its statements hold for inner product spaces that need not be complete.
