(sec-volumes-in-finite-dimensional-spaces)=
# Volumes in finite-dimensional spaces

A linear map of $\mathbb{R}^n$ multiplies the Lebesgue measure of every set by the absolute value of its determinant. This rule gives the
volume of parallelepipeds and ellipsoids, it makes it possible to speak of volumes in every real vector space of finite dimension, and it
is the first step to the [change of variables in multiple integrals](#sec-change-of-variables).

This page contains, as its main results, the rule for linear images ({prf:ref}`thm-linear-images-of-lebesgue-measure`), Dirichlet's
formula for an integral over the set of the points with $\sum_ix_i^{p_i}<1$ ({prf:ref}`thm-dirichlet-integral-formula`), the
volumes of the balls for the Euclidean norm and for the norms $\|\cdot\|_p$ ({prf:ref}`cor-volumes-of-balls`), and the integration in
polar coordinates for an arbitrary norm ({prf:ref}`thm-integration-in-polar-coordinates`).

It also contains the Haar measures on a real vector space and the volume of a parallelepiped
({prf:ref}`prop-haar-measures-on-vector-spaces`); the volume in a Euclidean vector space
({prf:ref}`prop-volume-in-euclidean-vector-spaces`); null sets and linear maps ({prf:ref}`prop-null-sets-and-linear-maps`);
the theorem that the boundary of a convex set is a null set ({prf:ref}`prop-boundaries-of-convex-sets`); a formula for the measure of
the unit ball of a norm ({prf:ref}`prop-measure-of-unit-ball`); and the surface measure of the unit sphere
({prf:ref}`def-surface-measure-of-unit-sphere`).

**Conventions.** On this page $\lambda_n$ is Lebesgue measure on the Borel sets of $\mathbb{R}^n$. A real vector space $E$ of
finite dimension carries the topology of its norms, which is the same for all norms by {prf:ref}`thm-finite-dimensional-norms`. All
linear maps between such spaces are continuous, and $E$ is a locally compact abelian group with a countable base. A *Haar measure* on
$E$ is a Haar measure on this group ({prf:ref}`def-haar-measure`). For vectors $v_1,\dots,v_n\in E$ the *parallelepiped*
spanned by them is the compact set $P(v_1,\dots,v_n)=\{t_1v_1+\dots+t_nv_n:0\leq t_i\leq1\}$.

(sec-vol-linear-maps)=
## Linear maps and volume

:::{prf:theorem} Linear images of Lebesgue measure
:label: thm-linear-images-of-lebesgue-measure

Let $n\geq1$, and let $T\colon\mathbb{R}^n\to\mathbb{R}^n$ be a linear map.

1. If $T$ is invertible, then $T(A)$ is a Borel set and $\lambda_n(T(A))=|\det T|\,\lambda_n(A)$ for every Borel set
   $A\subseteq\mathbb{R}^n$. If $\det T=0$, then $T(\mathbb{R}^n)$ is a null set.
1. If $T$ is invertible and $f\colon\mathbb{R}^n\to[0,\infty]$ is measurable, then

   $$
   \int f(Tx)\,dx=\frac1{|\det T|}\int f(x)\,dx .
   $$

   The same holds for every integrable function $f\colon\mathbb{R}^n\to\mathbb{C}$, and $f$ is integrable if and only if $f\circ T$ is.
:::

:::{prf:proof}
(1) If $\det T=0$, then the image of $T$ is a subspace that is not equal to $\mathbb{R}^n$, and it is a null set by
{prf:ref}`prop-null-sets-in-euclidean-space`(2). Let $T$ be invertible. Then $T$ is a homeomorphism, and it maps Borel sets to
Borel sets. The measure $A\mapsto\lambda_n(T(A))$ is invariant under translations, because $T(A+x)=T(A)+T(x)$. It is finite at $[0,1)^n$,
because $T([0,1)^n)$ is bounded. By {prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2) there is a number $c(T)>0$ with

$$
\lambda_n(T(A))=c(T)\,\lambda_n(A)
$$

for every Borel set $A$; it is not $0$, because $T(\mathbb{R}^n)=\mathbb{R}^n$. Clearly $c(ST)=c(S)c(T)$ for invertible $S$ and $T$.

We have to show that $c(T)=|\det T|$. Both sides are multiplicative. If the matrix of $T$ is diagonal, the claim is
{prf:ref}`thm-lebesgue-measure-on-euclidean-space`(3). Let $i\neq j$, and for $a\in\mathbb{R}$ let $S_a$ be the map that adds $a$ times
the coordinate $x_j$ to the coordinate $x_i$ and does not change the other coordinates. Then $\det S_a=1$ and $S_aS_a=S_{2a}$. Let $D$ be
the map that multiplies the coordinate $x_i$ by $2$. Then $DS_aD^{-1}=S_{2a}$. Hence $c(S_a)=c(DS_aD^{-1})=c(S_{2a})=c(S_a)^2$, and so
$c(S_a)=1$. By elimination every invertible matrix is the product of matrices of maps $S_a$, for various $i$ and $j$, and of a diagonal
matrix. So the claim holds for every $T$.

(2) By (1), $\lambda_n(T^{-1}(A))=|\det T|^{-1}\lambda_n(A)$; that is, the image of $\lambda_n$ under $T$ is $|\det T|^{-1}\lambda_n$. So
the claim is {prf:ref}`prop-integrals-for-derived-measures`(1) for nonnegative functions, and
{prf:ref}`prop-integrable-for-derived-measures` for integrable functions.
:::

:::{prf:proposition} Haar measures on real vector spaces
:label: prop-haar-measures-on-vector-spaces

Let $E$ be a real vector space of finite dimension $n\geq1$, and let $\mu$ be a Haar measure on $E$.

1. For every basis $b=(b_1,\dots,b_n)$ of $E$ there is exactly one Haar measure $\lambda_b$ on $E$ with
   $\lambda_b(P(b_1,\dots,b_n))=1$. It is the image of $\lambda_n$ under the isomorphism $\mathbb{R}^n\to E$, $t\mapsto\sum_it_ib_i$, and
   $\mu=\mu(P(b_1,\dots,b_n))\,\lambda_b$.
1. If $T\colon E\to E$ is linear and bijective, then $\mu(T(A))=|\det T|\,\mu(A)$ for every Borel set $A\subseteq E$. In particular
   $\mu(x+rA)=|r|^n\mu(A)$ for $x\in E$ and $r\neq0$ in $\mathbb{R}$.
1. Let $v_1,\dots,v_n\in E$ have the coordinates $v_j=\sum_ia_{ij}b_i$ in the basis $b$. Then
   $\lambda_b(P(v_1,\dots,v_n))=|\det(a_{ij})|$.
1. Every affine subspace of $E$ that is not equal to $E$ is a null set.
1. Let $\|\cdot\|$ be a norm on $E$, let $x\in E$ and $r>0$, and let $B$ be the open unit ball. The open ball and the closed ball with
   centre $x$ and radius $r$ both have the measure $r^n\mu(B)$, and the sphere $\{y:\|y-x\|=r\}$ is a null set.
:::

:::{prf:proof}
Let $\varphi\colon\mathbb{R}^n\to E$ be the isomorphism $t\mapsto\sum_it_ib_i$. It is a homeomorphism.

(1) The measure $\lambda_n$ is a Haar measure on $\mathbb{R}^n$: it is invariant under translations, not zero, and regular by
{prf:ref}`thm-regularity-metrizable`(3), since it is finite on bounded sets. So $\lambda_b=\varphi_*\lambda_n$ is a Haar measure on
$E$, and its value at $P(b_1,\dots,b_n)=\varphi([0,1]^n)$ is $1$. The rest is the uniqueness of Haar measure
({prf:ref}`thm-uniqueness-of-haar-measure`).

(2) and (4) follow from {prf:ref}`thm-linear-images-of-lebesgue-measure` and {prf:ref}`prop-null-sets-in-euclidean-space`(2)
with the map $\varphi$. The determinant of $x\mapsto rx$ is $r^n$.

(3) Let $T\colon E\to E$ be the linear map with $T(b_j)=v_j$. Then $T(P(b_1,\dots,b_n))=P(v_1,\dots,v_n)$ and $\det T=\det(a_{ij})$. If
$T$ is bijective, the claim is (2). Otherwise $P(v_1,\dots,v_n)$ is contained in a proper subspace, and both sides are $0$.

(5) Let $\bar B$ be the closed unit ball. By (2) the open ball has the measure $r^n\mu(B)$ and the closed ball has the measure
$r^n\mu(\bar B)$. For $0<q<1$ we have $q\bar B\subseteq B$, and so $q^n\mu(\bar B)\leq\mu(B)\leq\mu(\bar B)$. With $q\to1$ we obtain
$\mu(\bar B)=\mu(B)$, which is finite because $\bar B$ is compact.
:::

:::{prf:proposition} Volume in Euclidean vector spaces
:label: prop-volume-in-euclidean-vector-spaces

Let $E$ and $F$ be real inner product spaces of the same finite dimension $n\geq1$.

1. The Haar measure $\lambda_b$ of {prf:ref}`prop-haar-measures-on-vector-spaces` is the same for all orthonormal bases $b$ of
   $E$. We denote it by $\lambda_E$.
1. If $U\colon E\to F$ is a linear isometry, then $\lambda_F(U(A))=\lambda_E(A)$ for every Borel set $A\subseteq E$.
1. If $v_1,\dots,v_n\in E$, then $\lambda_E(P(v_1,\dots,v_n))=\sqrt{\det(\langle v_i,v_j\rangle)_{i,j}}$.
:::

:::{prf:proof}
Let $b$ be an orthonormal basis of $E$, and let $v_j=\sum_ia_{ij}b_i$. For the matrix $A=(a_{ij})$ the matrix $(\langle v_i,v_j\rangle)$
is $A^{\mathsf{T}}A$, and its determinant is $(\det A)^2$. So $\lambda_b(P(v_1,\dots,v_n))=|\det A|$ is the number in (3). If the vectors
$v_j$ form an orthonormal basis $b'$, then this number is $1$, and so $\lambda_b=\lambda_{b'}$. This proves (1) and (3). A linear isometry
$U$ maps $b$ to an orthonormal basis of $F$ and $P(b_1,\dots,b_n)$ to the parallelepiped of this basis. So (2) follows from the uniqueness
in {prf:ref}`prop-haar-measures-on-vector-spaces`(1).
:::

:::{prf:proposition} Null sets and linear maps
:label: prop-null-sets-and-linear-maps

Let $E$ and $F$ be real vector spaces of finite dimension with Haar measures $\mu$ and $\nu$, and let $L\colon E\to F$ be a linear map.

1. If $L$ is surjective, then a Borel set $B\subseteq F$ is a null set of $\nu$ if and only if $L^{-1}(B)$ is a null set of $\mu$.
1. For arbitrary $L$, a Borel set $B\subseteq F$ is a null set of $\nu$ if and only if $\{x\in E:y+L(x)\in B\}$ is a null set of $\mu$
   for $\nu$-almost every $y\in F$.
:::

:::{prf:proof}
On the space $\{0\}$ the Haar measures are the positive multiples of the point mass.

(1) Let $N$ be the kernel of $L$, let $N'$ be a complement of $N$ in $E$, and let $\sigma\colon F\to N'$ be the inverse of $L|_{N'}$. The
linear map $\psi\colon N\times F\to E$, $(z,y)\mapsto z+\sigma(y)$, is an isomorphism, and $L(\psi(z,y))=y$. Let $\varrho$ be a Haar
measure on $N$. The product of $\varrho$ and $\nu$ is a Haar measure on $N\times F$, because in coordinates it is a multiple of Lebesgue
measure. So the image of $\varrho\otimes\nu$ under $\psi$ is a multiple of $\mu$, and $L^{-1}(B)=\psi(N\times B)$ is a null set if and
only if $(\varrho\otimes\nu)(N\times B)=\varrho(N)\nu(B)=0$. Since $\varrho(N)>0$, this means that $\nu(B)=0$.

(2) The linear map $M\colon F\times E\to F$, $(y,x)\mapsto y+L(x)$, is surjective, and $\nu\otimes\mu$ is a Haar measure on $F\times E$.
By (1) the set $B$ is a null set if and only if $M^{-1}(B)$ is a null set of $\nu\otimes\mu$. The section of $M^{-1}(B)$ at $y\in F$ is
the set in the statement. So the claim is {prf:ref}`prop-null-sets-in-products`(1).
:::

In particular, if for every $y\in F$ the set $\{t\in\mathbb{R}:y+tv\in B\}$ is a null set in $\mathbb{R}$, for a fixed vector $v\in F$,
then $B$ is a null set.

:::{prf:proposition} Boundaries of convex sets
:label: prop-boundaries-of-convex-sets

Let $E$ be a real vector space of finite dimension, let $\mu$ be a Haar measure on $E$, and let $X\subseteq E$ be a convex set.

1. The boundary of $X$ is a null set. So $X$ is measurable for the completion of $\mu$, and $X$, its interior, and its closure have the
   same measure.
1. If $\mu(X)>0$, then $X$ has an interior point.
:::

:::{prf:proof}
Let $n$ be the dimension of $E$, and let $\|\cdot\|$ be a norm on $E$. If $n=0$, then the boundary of $X$ is empty. Let $n\geq1$.

Suppose first that $X$ has no interior point. If $X$ contained points $x_0,\dots,x_n$ such that $x_1-x_0,\dots,x_n-x_0$ is a basis of $E$,
then $X$ would contain the points $x_0+\sum_it_i(x_i-x_0)$ with $t_i>0$ and $\sum_it_i<1$, which form a nonempty open set. So $X$ is
contained in an affine subspace that is not equal to $E$. This subspace is closed, and it is a null set by
{prf:ref}`prop-haar-measures-on-vector-spaces`(4). It contains the closure of $X$. This proves (1) in this case, and it proves (2).

Suppose now that $X$ has an interior point. After a translation we may assume that $0$ is an interior point of $X$. Let $X^\circ$ be the
interior of $X$, let $\bar X$ be the closure, and let $U\subseteq X$ be an open ball with centre $0$. We show that $\bar X\subseteq
rX^\circ$ for every $r>1$. Let $y\in\bar X$. There is a point $x\in X$ with $y-x\in(r-1)U$. So $\frac1ry$ belongs to the set
$\frac1rx+(1-\frac1r)U$, which is open and contained in $X$. Hence $\frac1ry\in X^\circ$. If $X$ is bounded, then $\mu(X^\circ)<\infty$, and
$\mu(\bar X)\leq r^n\mu(X^\circ)$ for every $r>1$. So $\mu(\bar X)\leq\mu(X^\circ)$, and the boundary $\bar X\setminus X^\circ$ is a null
set. In general let $B_k$ be the open ball with centre $0$ and radius $k$. The sets $X\cap B_k$ are convex, bounded, and contain a
neighbourhood of $0$. Every boundary point of $X$ in $B_k$ is a boundary point of $X\cap B_k$. So the boundary of $X$ is contained in a
union of countably many null sets.
:::

(sec-vol-balls)=
## Volumes of balls

:::{prf:proposition} Measure of the unit ball of a norm
:label: prop-measure-of-unit-ball

Let $E$ be a real normed space of finite dimension $n$, let $\mu$ be a Haar measure on $E$, and let $p>0$. The open unit ball $B$ of $E$
has the measure

$$
\mu(B)=\frac1{\Gamma(\frac np+1)}\int e^{-\|x\|^p}\,d\mu(x).
$$
:::

:::{prf:proof}
If $n=0$, both sides are $\mu(\{0\})$. Let $n\geq1$. Since $e^{-\|x\|^p}=\int_0^\infty1_{\{\|x\|^p<t\}}\,e^{-t}\,dt$, Tonelli's theorem
and {prf:ref}`prop-haar-measures-on-vector-spaces`(5) give

$$
\begin{gathered}
\int e^{-\|x\|^p}\,d\mu(x)=\int_0^\infty\mu(\{x:\|x\|<t^{1/p}\})\,e^{-t}\,dt\\
=\mu(B)\int_0^\infty t^{n/p}e^{-t}\,dt=\mu(B)\,\Gamma(\tfrac np+1).
\end{gathered}
$$
:::

:::{prf:theorem} Dirichlet's integral formula
:label: thm-dirichlet-integral-formula

Let $n\geq1$, let $a_1,\dots,a_n$ and $p_1,\dots,p_n$ be positive real numbers, and let $D$ be the set of the points $x\in\mathbb{R}^n$
with $x_i>0$ for every $i$ and $x_1^{p_1}+\cdots+x_n^{p_n}<1$. Then

$$
\int_Dx_1^{a_1-1}\cdots x_n^{a_n-1}\,dx=\frac{\Gamma(\frac{a_1}{p_1})\cdots\Gamma(\frac{a_n}{p_n})}
{p_1\cdots p_n\,\Gamma(1+\frac{a_1}{p_1}+\cdots+\frac{a_n}{p_n})} .
$$
:::

:::{prf:proof}
Let $Q=(0,\infty)^n$, let $w(x)=x_1^{a_1-1}\cdots x_n^{a_n-1}$ and $g(x)=x_1^{p_1}+\cdots+x_n^{p_n}$ for $x\in Q$, and let
$s=\frac{a_1}{p_1}+\cdots+\frac{a_n}{p_n}$. For $t>0$ let

$$
V(t)=\int_{\{x\in Q:g(x)<t\}}w(x)\,dx .
$$

The linear map $T(x)=(t^{1/p_1}x_1,\dots,t^{1/p_n}x_n)$ satisfies $g(Tx)=tg(x)$. Its determinant is the product of the numbers
$t^{1/p_i}$, and $w(Tx)\det T=t^sw(x)$. So {prf:ref}`thm-linear-images-of-lebesgue-measure`(2) gives $V(t)=t^sV(1)$. Since
$e^{-g(x)}=\int_0^\infty1_{\{g(x)<t\}}e^{-t}\,dt$, Tonelli's theorem gives

$$
\int_Qw(x)e^{-g(x)}\,dx=\int_0^\infty V(t)e^{-t}\,dt=V(1)\int_0^\infty t^se^{-t}\,dt=V(1)\,\Gamma(s+1).
$$

We apply this formula first to $n=1$. Then $V(1)=\int_0^1x^{a-1}\,dx=\frac1a$, and so

$$
\int_0^\infty x^{a-1}e^{-x^p}\,dx=\tfrac1a\,\Gamma(\tfrac ap+1)=\tfrac1p\,\Gamma(\tfrac ap).
$$

For general $n$ the left side of the formula is the product of the integrals $\int_0^\infty x^{a_i-1}e^{-x^{p_i}}\,dx$, and so it is
$\prod_i\frac1{p_i}\Gamma(\frac{a_i}{p_i})$. This gives the value of $V(1)$, which is the integral in the statement.
:::

:::{prf:corollary} Volumes of balls
:label: cor-volumes-of-balls

Let $n\geq1$ be an integer, and let $p>0$ be a real number.

1. The set of the points $x\in\mathbb{R}^n$ with $|x_1|^p+\cdots+|x_n|^p<1$ has the measure

   $$
   \frac{\big(2\,\Gamma(\frac1p+1)\big)^n}{\Gamma(\frac np+1)} .
   $$

1. The unit ball for the Euclidean norm on $\mathbb{R}^n$ has the measure

   $$
   \omega_n=\frac{\pi^{n/2}}{\Gamma(\frac n2+1)} .
   $$

   For $k\geq0$ this is $\omega_{2k}=\frac{\pi^k}{k!}$ if $n=2k$, and $\omega_{2k+1}=\frac{2^{2k+1}\,k!\,\pi^k}{(2k+1)!}$ if $n=2k+1$. In
   particular $\omega_1=2$, $\omega_2=\pi$, and $\omega_3=\frac43\pi$. A Euclidean ball of radius $r$ has the measure $\omega_nr^n$.
1. Identify $\mathbb{C}^n$ with $\mathbb{R}^{2n}$ by the real and imaginary parts of the coordinates. The set of the points
   $z\in\mathbb{C}^n$ with $|z_1|^p+\cdots+|z_n|^p<1$ has the measure

   $$
   \frac{\big(\pi\,\Gamma(\frac2p+1)\big)^n}{\Gamma(\frac{2n}p+1)} .
   $$

The same formulas hold with $\leq1$ in place of $<1$.
:::

:::{prf:proof}
(1) The coordinate hyperplanes are null sets, and the reflections $x_i\mapsto-x_i$ preserve the measure. So the measure is $2^n$ times the
integral in {prf:ref}`thm-dirichlet-integral-formula` with $a_i=1$ and $p_i=p$. By that theorem it is
$2^np^{-n}\Gamma(\frac1p)^n\Gamma(\frac np+1)^{-1}$, and $\frac1p\Gamma(\frac1p)=\Gamma(\frac1p+1)$.

(2) This is (1) with $p=2$, because $2\Gamma(\frac32)=\Gamma(\frac12)=\sqrt\pi$ by {prf:ref}`thm-gamma-reflection`. The functional
equation gives $\Gamma(k+1)=k!$ and

$$
\Gamma(k+\tfrac32)=\tfrac{1\cdot3\cdots(2k+1)}{2^{k+1}}\sqrt\pi=\tfrac{(2k+1)!}{2^{2k+1}\,k!}\sqrt\pi .
$$

The last claim is {prf:ref}`prop-haar-measures-on-vector-spaces`(5).

(3) By (2) and {prf:ref}`prop-measure-of-unit-ball`, with the absolute value on $\mathbb{C}$, we have
$\int_{\mathbb{C}}e^{-|z|^p}\,dz=\pi\,\Gamma(\frac2p+1)$. For $t>0$ let $V(t)$ be the measure of the set of the points $z\in\mathbb{C}^n$
with $\sum_i|z_i|^p<t$. The map $z\mapsto t^{1/p}z$ multiplies volumes by $t^{2n/p}$, and so $V(t)=t^{2n/p}V(1)$. As in the proof of
{prf:ref}`thm-dirichlet-integral-formula` we obtain

$$
\big(\pi\,\Gamma(\tfrac2p+1)\big)^n=\int_{\mathbb{C}^n}e^{-|z_1|^p-\cdots-|z_n|^p}\,dz=\int_0^\infty
V(t)e^{-t}\,dt=V(1)\,\Gamma(\tfrac{2n}p+1).
$$

*The sets with $\leq1$.* In (1) and (2) let $V(t)$ be the measure of the set where the sum is less than $t$. As in (3) we have
$V(t)=t^{n/p}V(1)$. The set where the sum is at most $1$ has at least the measure $V(1)$, and at most the measure $V(t)$ for every $t>1$.
Since $V(t)\to V(1)$ for $t\to1$, its measure is $V(1)$.
:::

For $p\geq1$ the sets in (1) and (3) are the unit balls of the norms $\|x\|_p=\big(\sum_i|x_i|^p\big)^{1/p}$. For fixed $r$ the volume
$\omega_nr^n$ of the Euclidean ball of radius $r$ tends to $0$ as $n\to\infty$.

(sec-vol-polar-coordinates)=
## Polar coordinates

:::{prf:definition} Surface measure of a unit sphere
:label: def-surface-measure-of-unit-sphere

Let $E$ be a real normed space of finite dimension $n\geq1$, let $S=\{x\in E:\|x\|=1\}$, and let $\mu$ be a Haar measure on $E$. The
*surface measure* of $S$ that belongs to $\mu$ is the function $\sigma$ on the Borel sets of $S$ with

$$
\sigma(A)=n\,\mu(\{rx:0<r<1,\ x\in A\}) .
$$
:::

:::{prf:theorem} Integration in polar coordinates
:label: thm-integration-in-polar-coordinates

Let $E$ be a real normed space of finite dimension $n\geq1$ with the unit sphere $S$ and the open unit ball $B$, let $\mu$ be a Haar measure
on $E$, let $\sigma$ be the surface measure of $S$ that belongs to $\mu$, and let $F$ be a Banach space.

1. The function $\sigma$ is a finite measure with $\sigma(S)=n\,\mu(B)$, and every nonempty relatively open subset of $S$ has positive
   measure.
1. Let $f\colon E\to[0,\infty]$ be a Borel function, or let $f\colon E\to F$ be integrable. Then

   $$
   \int_Ef\,d\mu=\int_0^\infty r^{n-1}\int_Sf(rx)\,d\sigma(x)\,dr=\int_S\int_0^\infty r^{n-1}f(rx)\,dr\,d\sigma(x) .
   $$

1. Let $g\colon(0,\infty)\to[0,\infty]$ be a Borel function. Then

   $$
   \int_Eg(\|x\|)\,d\mu(x)=n\,\mu(B)\int_0^\infty r^{n-1}g(r)\,dr .
   $$

   If $g\colon(0,\infty)\to F$ is strongly measurable, then $x\mapsto g(\|x\|)$ is integrable for $\mu$ if and only if $r\mapsto r^{n-1}g(r)$
   is integrable on $(0,\infty)$, and in this case the same formula holds.
:::

:::{prf:proof}
Let $E^*=E\setminus\{0\}$. The map $\Phi\colon(0,\infty)\times S\to E^*$, $(r,x)\mapsto rx$, is a
homeomorphism with the inverse $y\mapsto(\|y\|,y/\|y\|)$.

(1) The set $\{rx:0<r<1,\ x\in A\}$ is the preimage of $A$ under the continuous map $B\setminus\{0\}\to S$, $y\mapsto y/\|y\|$. So $\sigma$
is a finite measure, and $\sigma(S)=n\,\mu(B\setminus\{0\})=n\,\mu(B)$, since $\{0\}$ is a null set. If $A$ is relatively open and not
empty, then this preimage is a nonempty open set.

(2) Let $\nu$ be the measure $r^{n-1}\,dr$ on $(0,\infty)$. For $t>0$ and a Borel set $A\subseteq S$ the rule $\mu(tC)=t^n\mu(C)$ gives

$$
\mu(\Phi((0,t)\times A))=t^n\,\frac{\sigma(A)}n=\nu((0,t))\,\sigma(A) .
$$

The sets $(0,t)\times A$ generate the Borel $\sigma$-algebra of $(0,\infty)\times S$, the intersection of two of them is again such a set,
and the sets $(0,k)\times S$ with $k\in\mathbb{N}$ have finite measure and cover the space. So $\mu(\Phi(C))=(\nu\otimes\sigma)(C)$ for
every Borel set $C$ by {prf:ref}`thm-uniqueness-of-measures`. Hence the integral of $f$ over $E^*$ is the integral of $f\circ\Phi$ for
$\nu\otimes\sigma$, and the claim follows from {prf:ref}`thm-tonelli` and
{prf:ref}`thm-fubini`.

(3) The first formula is (2) for $f(x)=g(\|x\|)$. The rest follows from the first formula for $\|g\|$ and from (2).
:::

For the Euclidean norm on $\mathbb{R}^n$ and Lebesgue measure the number $\sigma(S)=n\,\omega_n$, where $\omega_n$ is the volume of the unit
ball, is the area of the unit sphere. By {prf:ref}`cor-volumes-of-balls` it is equal to $2\pi^{n/2}/\Gamma(\frac n2)$.

% history

Dirichlet published the formula of {prf:ref}`thm-dirichlet-integral-formula` in 1839, in a note on a new method for multiple integrals.
The method is to multiply the integrand by a factor that is $1$ in the domain of integration and $0$ outside of it, so that all variables
run over simple intervals. He applied it first to the attraction of ellipsoids, and gave the formula as the second example. He remarks
that it can be obtained in other ways, and that it contains many results on volumes, centres of gravity, and moments of inertia
(p. 168 of {cite}`Dirichlet1839`). The proof in the text uses an exponential function in place of Dirichlet's factor.

The rule for linear images is proved in most books on the subject by a decomposition into simple maps. Cohn and Billingsley compute the
image of a set under each of these maps (Proposition 6.1.3 of {cite}`Cohn2013`, Theorem 12.2 of {cite}`Billingsley1995`). The text needs
only the uniqueness of Lebesgue measure and the fact that the factor is multiplicative. Fremlin computes the volume of the Euclidean ball
by induction on the dimension (252Q of {cite}`Fremlin2003`).

In the *Geometrie der Zahlen* of 1896 Minkowski compared a body with the cubes of a net that lie in its interior and with the cubes of
the net that meet it. He proved that the total volumes of these two families converge to the same number when the edge of the cubes
converges to $0$ (Section 25, pp. 56–60 of {cite}`Minkowski1896`). This holds for all bodies that are star-shaped about a point and whose
boundary is given by a continuous function, and in particular for the compact convex sets with interior points. Evans and Gariepy obtain
the formula of {prf:ref}`thm-integration-in-polar-coordinates` for the Euclidean norm, with the Hausdorff measures of the spheres,
from the coarea formula (Theorem 3.12, p. 140 of {cite}`EvansGariepy2015`); see
{prf:ref}`cor-coarea-formula-for-distance-functions`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory/Measure`: the files
`Lebesgue/EqHaar.lean` (by Floris van Doorn and Sébastien Gouëzel), `Haar/OfBasis.lean`,
`Haar/InnerProductSpace.lean`, and `Haar/Disintegration.lean` (by Sébastien Gouëzel),
`Haar/NormedSpace.lean` (by Floris van Doorn and Sébastien Gouëzel), and `Lebesgue/VolumeOfBalls.lean` (by Xavier
Roblot). Mathlib states the formulas for the norms $\|\cdot\|_p$ with $p\geq1$.
In the same way the links on convex sets point to `Mathlib/Analysis/Convex/Measure.lean`, and those on polar coordinates to
`Mathlib/MeasureTheory/Constructions/HaarToSphere.lean` (both by Yury Kudryashov).
