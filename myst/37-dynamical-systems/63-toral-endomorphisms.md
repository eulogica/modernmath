(sec-toral-endomorphisms)=
# Toral endomorphisms

A toral endomorphism is a continuous homomorphism of a torus into itself, and it is given by a square matrix with integer entries, which
acts on the coordinates modulo $1$. If the determinant of the matrix is not $0$, the endomorphism preserves the Haar measure, and it is
ergodic if and only if no eigenvalue of the matrix is a root of unity.

For example, the matrix with the rows $(2,1)$ and $(1,1)$ sends a point $(x,y)$ of the two-dimensional torus $\mathbb{R}^2/\mathbb{Z}^2$ to
$(2x+y,x+y)$. This map, the cat map, is bijective and preserves the area. It stretches the torus in one direction and compresses it in
another, and it is ergodic: every measurable set that is equal to its preimage has area $0$ or $1$. The quarter turn $(x,y)\mapsto(-y,x)$
also preserves the area, but it is not ergodic. Its fourth power is the identity, and so a small disc and its three images form together an
invariant set whose area is neither $0$ nor $1$.

This page contains, as its main results, the theorem that the kernel of a toral endomorphism whose matrix $A$ has a nonzero determinant is
isomorphic to $\mathbb{Z}^d/A\mathbb{Z}^d$ and has $|\det A|$ elements ({prf:ref}`thm-kernel-of-a-toral-endomorphism`); the theorem that a
toral endomorphism preserves the Haar measure if and only if $\det A\neq0$ ({prf:ref}`thm-toral-endomorphisms-and-haar-measure`); the
theorem that the characters of the torus form an orthonormal basis ({prf:ref}`thm-fourier-series-on-the-torus`); the criterion for
ergodicity by the orbits of the characters ({prf:ref}`thm-ergodicity-and-orbits-of-characters`); the theorem that a toral endomorphism is
ergodic if and only if $\det A\neq0$ and no eigenvalue of $A$ is a root of unity ({prf:ref}`thm-ergodic-toral-endomorphisms`); and the
description of the ergodic affine maps of the torus ({prf:ref}`thm-ergodic-affine-maps-of-tori`).

It also contains the definition of the torus ({prf:ref}`def-torus`) and its basic properties ({prf:ref}`prop-properties-of-the-torus`); the
definition of toral endomorphisms and toral automorphisms ({prf:ref}`def-toral-endomorphism`), the rules for them
({prf:ref}`prop-rules-for-toral-endomorphisms`), and the theorem that every continuous homomorphism between tori is given by an integer
matrix ({prf:ref}`thm-continuous-homomorphisms-of-tori`); the number of points in the kernel ({prf:ref}`cor-number-of-points-in-the-kernel`)
and the criteria for surjective ({prf:ref}`prop-surjective-toral-endomorphisms`) and for bijective toral endomorphisms
({prf:ref}`prop-toral-automorphisms`); the characters and the Fourier coefficients ({prf:ref}`def-characters-of-the-torus`), with their
rules ({prf:ref}`prop-rules-for-the-characters-of-the-torus`), the behaviour of the characters under homomorphisms of tori
({prf:ref}`prop-characters-and-homomorphisms-of-tori`), and that of the Fourier coefficients under toral endomorphisms
({prf:ref}`prop-fourier-coefficients-and-toral-endomorphisms` and {prf:ref}`cor-fourier-coefficients-of-invariant-functions`); the fixed
vectors of the powers of an integer matrix ({prf:ref}`lem-fixed-vectors-of-powers-of-integer-matrices`) and its finite orbits
({prf:ref}`lem-finite-orbits-of-integer-matrices`); a criterion for ergodicity by determinants ({prf:ref}`cor-ergodicity-and-determinants`)
and the existence of an eigenvalue outside the unit disc ({prf:ref}`prop-eigenvalue-outside-the-unit-disc`); the ergodic automorphisms of
the two-dimensional torus ({prf:ref}`prop-automorphisms-of-the-two-dimensional-torus`); circles of any length
({prf:ref}`lem-circles-of-different-lengths`), their ergodic affine maps ({prf:ref}`cor-affine-maps-of-the-circle`), and their ergodic
rotations ({prf:ref}`cor-ergodic-rotations-of-circles`); sets that are almost invariant
({prf:ref}`thm-sets-almost-invariant-under-finite-rotations`) or invariant ({prf:ref}`cor-sets-invariant-under-finite-rotations`) under
rotations of finite order; and the cat map ({prf:ref}`def-cat-map` and {prf:ref}`ex-cat-map`) and further examples
({prf:ref}`ex-toral-endomorphisms` and {prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues`).

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$. The letters $d$, $l$, and $m$ stand for elements of $\mathbb{N}$, and $M_{m,d}(R)$ is the set
of the matrices with $m$ rows, $d$ columns, and entries in the ring $R$, with $M_d(R)=M_{d,d}(R)$. The transposed matrix of $A$ is
$A^{\mathsf T}$, and $1$ is also the identity matrix. For $x,y\in\mathbb{R}^d$ let $\langle x,y\rangle=\sum_jx_jy_j$ and
$\|x\|=\max_j|x_j|$, with $\|x\|=0$ for $d=0$. The eigenvalues of a matrix in $M_d(\mathbb{Z})$ in a field $K$ of characteristic $0$ are
those of the same matrix in $M_d(K)$; if no field is named, $K=\mathbb{C}$. The matrix with $0$ rows and columns has determinant $1$ and no
eigenvalues. The circle $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ and the circles $\mathbb{T}_p=\mathbb{R}/p\mathbb{Z}$ with $p>0$, their
projections $\pi_p$, and their metrics are those of [](#sec-circle-group). Invariant measures and ergodic maps are as on
[](#sec-measure-preserving-maps) and [](#sec-ergodic-maps). A root of unity in a field is an element $\mu$ with $\mu^p=1$ for some integer
$p\geq1$.

(sec-te-torus)=
## The torus and its endomorphisms

:::{prf:definition} Torus
:label: def-torus

The *torus* of dimension $d$ is the topological group $\mathbb{T}^d$, the product of $d$ copies of $\mathbb{T}=\mathbb{R}/\mathbb{Z}$. Let
$\pi\colon\mathbb{R}^d\to\mathbb{T}^d$ be the map $\pi(x)=(x_1+\mathbb{Z},\dots,x_d+\mathbb{Z})$. For $u\in\mathbb{T}^d$ let

$$
\|u\|=\min\{\|x\|:x\in\mathbb{R}^d,\ \pi(x)=u\},
$$

and let $\lambda$ be the Haar measure on $\mathbb{T}^d$ with $\lambda(\mathbb{T}^d)=1$.
:::

The minimum exists, because for each coordinate only finitely many of the numbers $x_j+k$ with $k\in\mathbb{Z}$ lie in a given bounded
interval. The torus of dimension $0$ has one point. In dimension $1$ the distance of $u$ and $v$ in the metric of $\mathbb{T}$ is $\|u-v\|$.
The Haar measure exists and is unique by {prf:ref}`prop-haar-measure-compact-abelian`(2), since $\mathbb{T}^d$ is compact.

:::{prf:proposition} Properties of the torus
:label: prop-properties-of-the-torus

1. The torus $\mathbb{T}^d$ is a compact abelian group with a countable base. The map $\pi$ is a continuous, open, and surjective
   homomorphism with the kernel $\mathbb{Z}^d$.
1. The map $(u,v)\mapsto\|u-v\|$ is a metric on $\mathbb{T}^d$ that is invariant under translations and induces the topology. For
   $x\in\mathbb{R}^d$ we have $\|\pi(x)\|\leq\|x\|$, with equality if $\|x\|\leq\frac12$. Every $u\in\mathbb{T}^d$ has the form $u=\pi(x)$
   with $\|x\|=\|u\|\leq\frac12$.
1. The measure $\lambda$ is the product of the Haar measures of the $d$ factors $\mathbb{T}$. For $s\in\mathbb{R}^d$ let
   $Q=\prod_j(s_j,s_j+1]$. The map $\pi$ restricts to a bijection of $Q$ onto $\mathbb{T}^d$, and $\lambda$ is the image under $\pi$ of the
   restriction of Lebesgue measure to $Q$.
:::

:::{prf:proof}
(1) The circle $\mathbb{T}$ is a compact metrizable group ({prf:ref}`thm-circle-topology`(2) and {prf:ref}`prop-circle-metric`(1)), and it
has a countable base, as a continuous open image of $\mathbb{R}$. So $\mathbb{T}^d$ is compact by {prf:ref}`thm-tychonoff`, and it has a
countable base. The map $\pi$ is a surjective homomorphism with the kernel $\mathbb{Z}^d$. It is continuous because its coordinates are. It
is open because it maps a product of open intervals to a product of open sets by {prf:ref}`thm-circle-topology`(1), and every open set in
$\mathbb{R}^d$ is a union of such products.

(2) We have $\|u\|=\max_j\|u_j\|$, where $\|u_j\|$ is the distance of $u_j$ and $0$ in $\mathbb{T}$. So $\|u-v\|$ is the maximum of the
distances of the coordinates. It is a metric that induces the product topology ({prf:ref}`prop-finite-product-metric`), and the other claims
follow from {prf:ref}`prop-circle-metric`.

(3) Let $\mu$ be the product measure. It is a measure on the Borel sets of $\mathbb{T}^d$ by {prf:ref}`prop-borel-sets-of-products`(2), and
$\mu(\mathbb{T}^d)=1$. A translation of $\mathbb{T}^d$ acts by a translation on each factor, and so it preserves $\mu$ by
{prf:ref}`prop-rules-for-finite-products`(3). By {prf:ref}`thm-regularity-metrizable` the measure $\mu$ is regular. So $\mu=\lambda$ by
{prf:ref}`prop-haar-measure-compact-abelian`(2). Every class in $\mathbb{R}/\mathbb{Z}$ has exactly one representative in $(s_j,s_j+1]$, and
the image of the restriction of Lebesgue measure to this interval is the Haar measure of $\mathbb{T}$ by
{prf:ref}`prop-integrals-of-periodic-functions`(3). The restriction of Lebesgue measure on $\mathbb{R}^d$ to $Q$ is the product of the
restrictions ({prf:ref}`prop-rules-for-finite-products`(4)), and by {prf:ref}`prop-rules-for-finite-products`(3) its image under $\pi$ is
$\mu$.
:::

:::{prf:definition} Toral endomorphism, toral automorphism
:label: def-toral-endomorphism

Let $A=(a_{ij})\in M_{m,d}(\mathbb{Z})$. The *homomorphism of tori* given by $A$ is the map

$$
T_A\colon\mathbb{T}^d\to\mathbb{T}^m,\qquad T_A(u)=\Bigl(\sum_{j=1}^da_{1j}u_j,\ \dots,\ \sum_{j=1}^da_{mj}u_j\Bigr).
$$

If $m=d$, then $T_A$ is the *toral endomorphism* of the matrix $A$. A *toral automorphism* is a bijective toral endomorphism.
:::

:::{prf:proposition} Rules for toral endomorphisms
:label: prop-rules-for-toral-endomorphisms

Let $A\in M_{m,d}(\mathbb{Z})$.

1. The map $T_A$ is a continuous homomorphism, and $T_A(\pi(x))=\pi(Ax)$ for every $x\in\mathbb{R}^d$.
1. We have $T_{AB}=T_A\circ T_B$ for every $B\in M_{d,l}(\mathbb{Z})$, and $T_1$ is the identity. If $m=d$, then $T_A^n=T_{A^n}$ for every
   $n\in\mathbb{N}$.
1. We have $T_{A+B}(u)=T_A(u)+T_B(u)$ for all $B\in M_{m,d}(\mathbb{Z})$ and $u\in\mathbb{T}^d$. If $m=d$, then $u-T_A(u)=T_{1-A}(u)$.
:::

:::{prf:proof}
(1) The coordinates of $T_A(u)$ are sums of integral multiples of the coordinates of $u$. So $T_A$ is a homomorphism and continuous. The
$i$th coordinate of $T_A(\pi(x))$ is $\sum_ja_{ij}(x_j+\mathbb{Z})=(Ax)_i+\mathbb{Z}$. (2) For $u=\pi(x)$ both sides of the first equation
are $\pi(ABx)$ by (1). The last claim follows by induction. (3) Both sides are $\pi(Ax+Bx)$ for $u=\pi(x)$.
:::

:::{prf:theorem} Continuous homomorphisms of tori
:label: thm-continuous-homomorphisms-of-tori

Every continuous homomorphism $\varphi\colon\mathbb{T}^d\to\mathbb{T}^m$ is equal to $T_A$ for exactly one matrix
$A\in M_{m,d}(\mathbb{Z})$. In particular the continuous endomorphisms of $\mathbb{T}^d$ are the toral endomorphisms.
:::

:::{prf:proof}
For $1\leq j\leq d$ let $\iota_j\colon\mathbb{T}\to\mathbb{T}^d$ be the inclusion of the $j$th factor, and let $p_i$ be the $i$th coordinate
function on $\mathbb{T}^m$. The map $p_i\circ\varphi\circ\iota_j$ is a continuous endomorphism of $\mathbb{T}$. So there is an integer
$a_{ij}$ with $p_i(\varphi(\iota_j(v)))=a_{ij}v$ for all $v\in\mathbb{T}$ ({prf:ref}`ex-dual-groups`). Since $u=\sum_j\iota_j(u_j)$ for
every $u\in\mathbb{T}^d$, we get $\varphi=T_A$ with $A=(a_{ij})$. If $T_A=T_B$, then $(a_{ij}-b_{ij})v=0$ for all $v\in\mathbb{T}$. This
holds for an element $v$ of infinite order ({prf:ref}`prop-circle-torsion`(1)), and so $a_{ij}=b_{ij}$.
:::

(sec-te-kernels)=
## Kernels, fibres, and inverses

:::{prf:theorem} Kernel of a toral endomorphism
:label: thm-kernel-of-a-toral-endomorphism

Let $A\in M_d(\mathbb{Z})$ with $\det A\neq0$. The map $v\mapsto\pi(A^{-1}v)$ is a homomorphism of $\mathbb{Z}^d$ onto the kernel of $T_A$,
and its kernel is $A\mathbb{Z}^d$. So it induces an isomorphism of $\mathbb{Z}^d/A\mathbb{Z}^d$ onto the kernel of $T_A$, and this group has
exactly $|\det A|$ elements.
:::

:::{prf:proof}
Let $x\in\mathbb{R}^d$. By {prf:ref}`prop-rules-for-toral-endomorphisms`(1) the point $\pi(x)$ is in the kernel of $T_A$ if and only if
$Ax\in\mathbb{Z}^d$, that is, if and only if $x=A^{-1}v$ for some $v\in\mathbb{Z}^d$. So the map is a homomorphism onto the kernel. We have
$\pi(A^{-1}v)=0$ if and only if $A^{-1}v\in\mathbb{Z}^d$, that is, $v\in A\mathbb{Z}^d$. The group $A\mathbb{Z}^d$ is generated by the
columns of $A$, and by {prf:ref}`thm-quotients-by-submodules-of-full-rank`(2) and (4) its index in $\mathbb{Z}^d$ is $|\det A|$.
:::

:::{prf:corollary} Number of points in the kernel
:label: cor-number-of-points-in-the-kernel

Let $A\in M_d(\mathbb{Z})$. The kernel of $T_A$ is finite if and only if $\det A\neq0$, and in this case it has $|\det A|$ elements.
:::

:::{prf:proof}
If $\det A\neq0$, this is {prf:ref}`thm-kernel-of-a-toral-endomorphism`. If $\det A=0$, there is $x\in\mathbb{Z}^d$ with $x\neq0$ and $Ax=0$
({prf:ref}`cor-invertible-matrices`(2)). The points $\pi(tx)$ with $t\in\mathbb{R}$ are in the kernel. For $0\leq t<\|x\|^{-1}$ they are
pairwise different, because the difference $(t-t')x$ of two different vectors $tx$ and $t'x$ is a nonzero vector with $\|(t-t')x\|<1$. So
the kernel is infinite.
:::

:::{prf:proposition} Surjective toral endomorphisms
:label: prop-surjective-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$. The map $T_A$ is surjective if and only if $\det A\neq0$.
:::

:::{prf:proof}
If $\det A\neq0$, then every $y\in\mathbb{R}^d$ has the form $y=Ax$ with $x\in\mathbb{R}^d$, and so $\pi(y)=T_A(\pi(x))$. Let $\det A=0$. By
{prf:ref}`cor-invertible-matrices`(2), applied to $A^{\mathsf T}$, there is $n\in\mathbb{Z}^d$ with $n\neq0$ and $A^{\mathsf T}n=0$. For
$u=\pi(x)$ we have $\sum_in_iT_A(u)_i=\langle n,Ax\rangle+\mathbb{Z}=\langle A^{\mathsf T}n,x\rangle+\mathbb{Z}=0$. But there is
$v\in\mathbb{T}^d$ with $\sum_in_iv_i\neq0$: if $n_i\neq0$, take $v_i=\frac1{2n_i}+\mathbb{Z}$ and $v_j=0$ for $j\neq i$. So $T_A$ is not
surjective.
:::

If $\det A\neq0$, then every point of $\mathbb{T}^d$ has exactly $|\det A|$ preimages under $T_A$, since they form a coset of the kernel.

:::{prf:proposition} Toral automorphisms
:label: prop-toral-automorphisms

Let $A\in M_d(\mathbb{Z})$. The map $T_A$ is bijective if and only if $\det A=1$ or $\det A=-1$. In this case $A^{-1}\in M_d(\mathbb{Z})$,
and $T_A$ is a homeomorphism with the inverse $T_{A^{-1}}$.
:::

:::{prf:proof}
By {prf:ref}`prop-surjective-toral-endomorphisms` and {prf:ref}`cor-number-of-points-in-the-kernel` the map $T_A$ is surjective and has the
kernel $\{0\}$ if and only if $|\det A|=1$. In this case $A^{-1}$ has integer entries by {prf:ref}`cor-invertible-matrices`(1), and $T_A$
and $T_{A^{-1}}$ are continuous and inverse to each other by {prf:ref}`prop-rules-for-toral-endomorphisms`(1) and (2).
:::

(sec-te-haar-measure)=
## The Haar measure

:::{prf:theorem} Toral endomorphisms and the Haar measure
:label: thm-toral-endomorphisms-and-haar-measure

Let $A\in M_d(\mathbb{Z})$. The toral endomorphism $T_A$ preserves the Haar measure $\lambda$ if and only if $\det A\neq0$.
:::

:::{prf:proof}
If $\det A\neq0$, then $T_A$ is a continuous surjective homomorphism ({prf:ref}`prop-rules-for-toral-endomorphisms`(1) and
{prf:ref}`prop-surjective-toral-endomorphisms`), and so it preserves $\lambda$ by {prf:ref}`prop-haar-measure-compact-abelian`(3).
Conversely, let $T_A$ preserve $\lambda$. The set $S=T_A(\mathbb{T}^d)$ is compact, and so it is closed. Its preimage is $\mathbb{T}^d$, and
so $\lambda(S)=1$. The complement of $S$ is an open null set. By {prf:ref}`prop-haar-measure-properties`(1) it is empty. So $T_A$ is
surjective, and $\det A\neq0$ by {prf:ref}`prop-surjective-toral-endomorphisms`.
:::

For example, a toral endomorphism of $\mathbb{T}^2$ whose matrix has determinant $2$ preserves the area, although every point has two
preimages. The preimage of a small disc consists of two pieces, and each of them has half the area of the disc.

(sec-te-fourier-series)=
## Fourier series

The characters of the torus are the products of the functions $x_j\mapsto e^{2\pi in_jx_j}$ with integers $n_j$. A character composed with a
toral endomorphism is again a character, whose index is the image of the old one under the transposed matrix. So the action of the
endomorphism on functions can be read off from Fourier series.

For $d=1$ these are the Fourier series of the page [](#sec-fourier-series), where the functions have the period $2\pi$.

:::{prf:definition} Characters and Fourier coefficients
:label: def-characters-of-the-torus

For $n\in\mathbb{Z}^d$ the *character* $e_n\colon\mathbb{T}^d\to\mathbb{C}$ is the function with $e_n(\pi(x))=e^{2\pi i\langle n,x\rangle}$
for $x\in\mathbb{R}^d$. The *Fourier coefficients* of an integrable function $f\colon\mathbb{T}^d\to\mathbb{C}$ are the numbers

$$
\widehat f(n)=\int f\,\overline{e_n}\,d\lambda\qquad(n\in\mathbb{Z}^d).
$$
:::

The function $e_n$ is well defined, because $\langle n,x\rangle$ is an integer for $x\in\mathbb{Z}^d$. By
{prf:ref}`thm-continuous-homomorphisms-of-tori` for $m=1$ the functions $e_n$ are all the continuous homomorphisms of $\mathbb{T}^d$ into
the group of the complex numbers of absolute value $1$, which is isomorphic to $\mathbb{T}$ ({prf:ref}`thm-circle-isomorphism`).

:::{prf:proposition} Rules for the characters
:label: prop-rules-for-the-characters-of-the-torus

Let $n,k\in\mathbb{Z}^d$ and $u,v\in\mathbb{T}^d$.

1. The function $e_n$ is continuous, $|e_n|=1$, $e_n(u+v)=e_n(u)\,e_n(v)$, $e_{n+k}=e_ne_k$, and $\overline{e_n}=e_{-n}$. The function $e_0$
   is the constant $1$.
1. We have $\int e_n\,d\lambda=0$ if $n\neq0$, and $\int e_0\,d\lambda=1$.
:::

:::{prf:proof}
(1) The function $e_n$ is continuous, because $e_n\circ\pi$ is continuous and $\pi$ is open and surjective
({prf:ref}`prop-properties-of-the-torus`(1)). The equations are those of the exponential function.

(2) Let $n\neq0$, say $n_j\neq0$, and let $w=\pi(x)$, where $x_j=\frac1{2n_j}$ and the other coordinates of $x$ are $0$. Then $e_n(w)=-1$.
Since $\lambda$ is invariant under translations, $\int e_n\,d\lambda=\int e_n(u+w)\,d\lambda(u)=e_n(w)\int e_n\,d\lambda$, and so the
integral is $0$.
:::

:::{prf:proposition} Characters and homomorphisms of tori
:label: prop-characters-and-homomorphisms-of-tori

Let $A\in M_{d,l}(\mathbb{Z})$ and $n\in\mathbb{Z}^d$. Then $e_n\circ T_A=e_{A^{\mathsf T}n}$.
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-toral-endomorphisms`(1) we have
$e_n(T_A(\pi(x)))=e^{2\pi i\langle n,Ax\rangle}=e^{2\pi i\langle A^{\mathsf T}n,x\rangle}=e_{A^{\mathsf T}n}(\pi(x))$ for every
$x\in\mathbb{R}^l$.
:::

:::{prf:theorem} Fourier series on the torus
:label: thm-fourier-series-on-the-torus

The functions $e_n$ with $n\in\mathbb{Z}^d$ form an orthonormal basis of the Hilbert space $L^2(\lambda)$ of the complex functions on
$\mathbb{T}^d$. So for every $f\in L^2(\lambda)$

$$
f=\sum_{n\in\mathbb{Z}^d}\widehat f(n)\,e_n\quad\text{in }L^2(\lambda),\qquad\text{and}\qquad
\int|f|^2\,d\lambda=\sum_{n\in\mathbb{Z}^d}|\widehat f(n)|^2 .
$$
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-the-characters-of-the-torus`(1) and (2) the integral of $e_n\overline{e_k}=e_{n-k}$ is $1$ if $n=k$ and $0$
otherwise. So the functions $e_n$ are orthonormal. Their linear combinations form a subalgebra of the continuous functions on $\mathbb{T}^d$
that contains the constants and the complex conjugates of its elements. It separates the points: if $\pi(x)\neq\pi(y)$, then $x_j-y_j$ is
not an integer for some $j$, and $e_n(\pi(x))\neq e_n(\pi(y))$ for the $j$th unit vector $n$. By {prf:ref}`thm-stone-weierstrass-complex` it
is dense in the space of the continuous functions for the supremum norm. The continuous functions are dense in $L^2(\lambda)$
({prf:ref}`thm-density-continuous-functions`(1) and (3)), and $\|g\|_2\leq\sup|g|$ for a continuous function $g$
({prf:ref}`prop-continuous-functions-lebesgue-spaces`(1)). So the linear combinations of the functions $e_n$ are dense in $L^2(\lambda)$.
The two formulas are those of {prf:ref}`thm-orthonormal-basis-characterisation`, since $\widehat f(n)$ is the inner product of $f$ and
$e_n$.
:::

:::{prf:proposition} Fourier coefficients and toral endomorphisms
:label: prop-fourier-coefficients-and-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$ with $\det A\neq0$, and let $f\colon\mathbb{T}^d\to\mathbb{C}$ be integrable. Then

$$
\widehat{f\circ T_A}(A^{\mathsf T}n)=\widehat f(n)\qquad\text{for every }n\in\mathbb{Z}^d .
$$
:::

:::{prf:proof}
By {prf:ref}`prop-characters-and-homomorphisms-of-tori` we have $(f\circ T_A)\,\overline{e_{A^{\mathsf T}n}}=(f\,\overline{e_n})\circ T_A$.
The map $T_A$ preserves $\lambda$ ({prf:ref}`thm-toral-endomorphisms-and-haar-measure`). So the integral of this function is the integral of
$f\,\overline{e_n}$ by {prf:ref}`prop-invariant-measures-and-integrals`(2).
:::

:::{prf:corollary} Fourier coefficients of invariant functions
:label: cor-fourier-coefficients-of-invariant-functions

Let $A\in M_d(\mathbb{Z})$ with $\det A\neq0$, and let $f\colon\mathbb{T}^d\to\mathbb{C}$ be an integrable function with $f\circ T_A=f$
almost everywhere. Then $\widehat f\bigl((A^{\mathsf T})^kn\bigr)=\widehat f(n)$ for all $n\in\mathbb{Z}^d$ and $k\in\mathbb{N}$.
:::

:::{prf:proof}
The functions $f$ and $f\circ T_A$ are equal almost everywhere, and so they have the same Fourier coefficients. Hence
$\widehat f(A^{\mathsf T}n)=\widehat{f\circ T_A}(A^{\mathsf T}n)=\widehat f(n)$ by
{prf:ref}`prop-fourier-coefficients-and-toral-endomorphisms`, and the claim follows by induction on $k$.
:::

(sec-te-ergodic)=
## Ergodic toral endomorphisms

The Fourier coefficients of an invariant function are constant along the orbits of the transposed matrix. If the function is square
integrable, they are zero on every infinite orbit, because the sum of the squares of their absolute values is finite.

:::{prf:theorem} Ergodicity and the orbits of the characters
:label: thm-ergodicity-and-orbits-of-characters

Let $A\in M_d(\mathbb{Z})$. The toral endomorphism $T_A$ is ergodic for the Haar measure $\lambda$ if and only if for every
$n\in\mathbb{Z}^d$ with $n\neq0$ the set $\{(A^{\mathsf T})^kn:k\in\mathbb{N}\}$ is infinite.
:::

:::{prf:proof}
Let $B=A^{\mathsf T}$. Let all these sets be infinite. Then $\det A\neq0$. Otherwise there is $n\in\mathbb{Z}^d$ with $n\neq0$ and $Bn=0$
({prf:ref}`cor-invertible-matrices`(2)), and the set that belongs to $n$ is $\{n,0\}$. So $T_A$ preserves $\lambda$
({prf:ref}`thm-toral-endomorphisms-and-haar-measure`). Let $f\in L^2(\lambda)$ with $f\circ T_A=f$ almost everywhere. The function $f$ is
integrable, because $\lambda$ is finite. For $n\neq0$ the function $|\widehat f|^2$ has the same value at the infinitely many elements
$B^kn$ ({prf:ref}`cor-fourier-coefficients-of-invariant-functions`), and the sum of its values on $\mathbb{Z}^d$ is finite
({prf:ref}`thm-fourier-series-on-the-torus`). So $\widehat f(n)=0$. Hence $f=\widehat f(0)$ is constant almost everywhere, and $T_A$ is
ergodic by {prf:ref}`thm-ergodicity-and-invariant-functions`(3) for $p=2$.

Conversely, let $T_A$ be ergodic. Then it preserves $\lambda$, and $\det B=\det A\neq0$. So $B$ is injective on $\mathbb{Z}^d$. Suppose that
the set $O=\{B^kn:k\in\mathbb{N}\}$ is finite for some $n\neq0$. The map $B$ sends $O$ into itself injectively, and so it permutes $O$. By
{prf:ref}`prop-characters-and-homomorphisms-of-tori` the function $g=\sum_{h\in O}e_h$ satisfies $g\circ T_A=\sum_{h\in O}e_{Bh}=g$. By
{prf:ref}`thm-ergodicity-and-invariant-functions`(3) it is constant almost everywhere, and so $\widehat g(n)=0$, because $n\neq0$
({prf:ref}`prop-rules-for-the-characters-of-the-torus`(2)). But $\widehat g(n)=1$, since the functions $e_h$ are orthonormal. This is a
contradiction.
:::

The condition can be read off from the eigenvalues of $A$, by the following two lemmas.

:::{prf:lemma} Fixed vectors of powers of integer matrices
:label: lem-fixed-vectors-of-powers-of-integer-matrices

Let $A\in M_d(\mathbb{Z})$, let $K$ be an algebraically closed field of characteristic $0$, and let $p\geq1$ be an integer. The following
are equivalent:

- (a) there is $n\in\mathbb{Z}^d$ with $n\neq0$ and $A^pn=n$;
- (b) $A$ has an eigenvalue $\mu\in K$ with $\mu^p=1$;
- (c) $\det(1-A^p)=0$.
:::

:::{prf:proof}
By {prf:ref}`cor-invertible-matrices`(2), applied to the matrix $1-A^p$, the conditions (a) and (c) are equivalent. By
{prf:ref}`thm-triangularisable-endomorphisms` there is an invertible matrix $P$ over $K$ such that $P^{-1}AP$ is upper triangular. The
entries $\mu_1,\dots,\mu_d$ on its diagonal are the eigenvalues of $A$ in $K$ ({prf:ref}`thm-eigenvalues-as-zeros`(1) and
{prf:ref}`prop-characteristic-polynomial`(3)). The matrix $P^{-1}(1-A^p)P$ is upper triangular with the entries $1-\mu_i^p$ on the diagonal,
and so $\det(1-A^p)=\prod_i(1-\mu_i^p)$. Hence (b) and (c) are equivalent.
:::

:::{prf:lemma} Finite orbits of integer matrices
:label: lem-finite-orbits-of-integer-matrices

Let $A\in M_d(\mathbb{Z})$ with $\det A\neq0$, and let $K$ be an algebraically closed field of characteristic $0$. There is
$n\in\mathbb{Z}^d$ with $n\neq0$ for which the set $\{A^kn:k\in\mathbb{N}\}$ is finite if and only if some eigenvalue of $A$ in $K$ is a
root of unity.
:::

:::{prf:proof}
Let $n\in\mathbb{Z}^d$. If $A^pn=n$ for some $p\geq1$, then the set is $\{A^kn:0\leq k<p\}$. If the set is finite, there are $0\leq i<j$
with $A^in=A^jn$. Since $\det A\neq0$, the map $x\mapsto Ax$ is injective on $\mathbb{Z}^d$ ({prf:ref}`cor-invertible-matrices`(2)), and so
$n=A^{j-i}n$. Hence the set is finite if and only if $A^pn=n$ for some $p\geq1$, and the claim follows from
{prf:ref}`lem-fixed-vectors-of-powers-of-integer-matrices`.
:::

The determinant must not be $0$ here. For $A=0$ and $d\geq1$ all these sets are finite, but the only eigenvalue is $0$.

:::{prf:theorem} Ergodic toral endomorphisms
:label: thm-ergodic-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$, and let $K$ be an algebraically closed field of characteristic $0$, for example $\mathbb{C}$. The toral
endomorphism $T_A$ is ergodic for the Haar measure $\lambda$ if and only if $\det A\neq0$ and no eigenvalue of $A$ in $K$ is a root of
unity.
:::

:::{prf:proof}
An ergodic map preserves the measure, and so $\det A\neq0$ if $T_A$ is ergodic ({prf:ref}`thm-toral-endomorphisms-and-haar-measure`). Let
$\det A\neq0$. Then $\det A^{\mathsf T}\neq0$ ({prf:ref}`prop-determinant-transpose`). By {prf:ref}`thm-ergodicity-and-orbits-of-characters`
and {prf:ref}`lem-finite-orbits-of-integer-matrices`, applied to $A^{\mathsf T}$, the map $T_A$ is not ergodic if and only if
$A^{\mathsf T}$ has an eigenvalue in $K$ that is a root of unity. The matrices $A$ and $A^{\mathsf T}$ have the same characteristic
polynomial ({prf:ref}`prop-characteristic-polynomial`(2)), and so they have the same eigenvalues ({prf:ref}`thm-eigenvalues-as-zeros`(1)).
:::

An ergodic toral endomorphism is mixing of every order ({prf:ref}`thm-ergodic-toral-endomorphisms-are-mixing-of-every-order`). The
eigenvalues may have absolute value $1$, as long as they are not roots of unity ({prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues`).
If $|\mu|>1$ for all eigenvalues $\mu$ of $A$, the ergodicity follows also from {prf:ref}`thm-endomorphisms-with-dense-iterated-kernels`:
the matrices $A^{-n}$ tend to $0$, and so the union of the kernels $\pi(A^{-n}\mathbb{Z}^d)$ of the maps $T_A^n$ is dense in the torus.

:::{prf:corollary} Ergodicity and determinants
:label: cor-ergodicity-and-determinants

Let $A\in M_d(\mathbb{Z})$. The toral endomorphism $T_A$ is ergodic for the Haar measure $\lambda$ if and only if $\det A\neq0$ and
$\det(1-A^p)\neq0$ for every integer $p\geq1$.
:::

:::{prf:proof}
Combine {prf:ref}`thm-ergodic-toral-endomorphisms` for $K=\mathbb{C}$ with {prf:ref}`lem-fixed-vectors-of-powers-of-integer-matrices`.
:::

The points $u\in\mathbb{T}^d$ with $T_A^p(u)=u$ form the kernel of $T_{1-A^p}$. By {prf:ref}`cor-number-of-points-in-the-kernel` their
number is $|\det(1-A^p)|$ if this is not $0$, and otherwise there are infinitely many of them. So a toral endomorphism that preserves
$\lambda$ is ergodic if and only if it has only finitely many periodic points of each period $p\geq1$ (see
[](#sec-periodic-points-of-toral-automorphisms)).

If $T_A$ is ergodic, then by {prf:ref}`cor-ergodicity-and-determinants` the toral endomorphism $T_{A^{\mathsf T}}$ and all powers
$T_A^k=T_{A^k}$ with $k\geq1$ are ergodic, too: the matrix $1-(A^{\mathsf T})^p$ is the transposed matrix of $1-A^p$, and we have
$\det A^k=(\det A)^k$ and $1-(A^k)^p=1-A^{kp}$. For ergodic maps in general the powers need not be ergodic ({prf:ref}`ex-ergodic-maps`(2)).

:::{prf:proposition} An eigenvalue outside the unit disc
:label: prop-eigenvalue-outside-the-unit-disc

Let $d\geq1$, let $A\in M_d(\mathbb{Z})$, and let $T_A$ be ergodic for the Haar measure $\lambda$. Then $A$ has an eigenvalue
$\mu\in\mathbb{C}$ with $|\mu|>1$.
:::

:::{prf:proof}
Suppose that all eigenvalues of $A$ in $\mathbb{C}$ have an absolute value of at most $1$. Since $d\geq1$, there is an eigenvalue $\mu$
({prf:ref}`thm-eigenvalues-as-zeros`(2)). The characteristic polynomial $\chi_A$ is monic with integer coefficients, and its zeros in
$\mathbb{C}$ are the eigenvalues ({prf:ref}`thm-eigenvalues-as-zeros`(1)). So $\mu$ is an algebraic integer, and the field $\mathbb{Q}(\mu)$
is a number field ({prf:ref}`thm-simple-algebraic-extension`(1)). For every homomorphism $\sigma\colon\mathbb{Q}(\mu)\to\mathbb{C}$ the
number $\sigma(\mu)$ is a zero of $\chi_A$, too, and so $|\sigma(\mu)|\leq1$. By {prf:ref}`thm-ergodic-toral-endomorphisms` we have
$\det A\neq0$, and $\chi_A(0)=(-1)^d\det A$ ({prf:ref}`prop-characteristic-polynomial`(1)). So $\mu\neq0$. By
{prf:ref}`thm-integers-bounded-conjugates`(2) the number $\mu$ is a root of unity. This contradicts
{prf:ref}`thm-ergodic-toral-endomorphisms`.
:::

In dimension $1$ the toral endomorphisms are the maps $u\mapsto nu$ of the circle, and by {prf:ref}`thm-ergodic-toral-endomorphisms` they
are ergodic for $|n|\geq2$ and not ergodic for $n\in\{-1,0,1\}$. In dimension $2$ the determinant and the trace decide.

:::{prf:proposition} Ergodic automorphisms of the two-dimensional torus
:label: prop-automorphisms-of-the-two-dimensional-torus

Let $A\in M_2(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$. The following are equivalent:

- (a) $T_A$ is ergodic for the Haar measure $\lambda$;
- (b) no eigenvalue of $A$ in $\mathbb{C}$ has absolute value $1$;
- (c) $|\operatorname{tr}A|\geq3$ if $\det A=1$, and $\operatorname{tr}A\neq0$ if $\det A=-1$.
:::

:::{prf:proof}
Let $\tau=\operatorname{tr}A$ and $\delta=\det A$. The eigenvalues $\mu$ and $\nu$ of $A$ are the zeros of $t^2-\tau t+\delta$
({prf:ref}`prop-characteristic-polynomial`(1)), and $\mu\nu=\delta$.

Let (c) hold. Then $\tau^2-4\delta>0$, and so $\mu$ and $\nu$ are real. If one of them had absolute value $1$, it would be $1$ or $-1$, and
$1+\delta=\tau$ or $1+\delta=-\tau$. This gives $|\tau|=2$ if $\delta=1$ and $\tau=0$ if $\delta=-1$, in contradiction to (c). So (b) holds.
By {prf:ref}`thm-ergodic-toral-endomorphisms` (b) implies (a), because roots of unity have absolute value $1$.

Suppose that (c) does not hold. If $\delta=-1$ and $\tau=0$, then $1$ is an eigenvalue. If $\delta=1$ and $\tau=\pm2$, then $\pm1$ is an
eigenvalue. If $\delta=1$ and $\tau=0$, then $\mu^2=-1$. If $\delta=1$ and $\tau=\pm1$, then $\mu^2\mp\mu+1=0$, and so
$\mu^3\pm1=(\mu\pm1)(\mu^2\mp\mu+1)=0$. In each case some eigenvalue is a root of unity, and $T_A$ is not ergodic by
{prf:ref}`thm-ergodic-toral-endomorphisms`.
:::

In dimension $4$ the conditions (a) and (b) are no longer equivalent ({prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues`).

(sec-te-affine)=
## Affine maps

An affine map of the torus is a toral endomorphism followed by a translation. The linear part of an ergodic affine map may have the
eigenvalue $1$, provided that the translation multiplies every nontrivial character that the linear part fixes by a number different from
$1$.

:::{prf:theorem} Ergodic affine maps of tori
:label: thm-ergodic-affine-maps-of-tori

Let $A\in M_d(\mathbb{Z})$ and $b\in\mathbb{T}^d$. The map $F\colon\mathbb{T}^d\to\mathbb{T}^d$, $F(u)=T_A(u)+b$, is ergodic for the Haar
measure $\lambda$ if and only if the following three conditions hold:

- (a) $\det A\neq0$;
- (b) every eigenvalue of $A$ in $\mathbb{C}$ that is a root of unity is equal to $1$;
- (c) $e_n(b)\neq1$ for every $n\in\mathbb{Z}^d$ with $n\neq0$ and $A^{\mathsf T}n=n$.
:::

:::{prf:proof}
The translation $u\mapsto u+b$ is bijective and preserves $\lambda$. So $F$ preserves $\lambda$ if and only if $T_A$ does
({prf:ref}`prop-rules-for-measure-preserving-maps`(4)), that is, if and only if $\det A\neq0$
({prf:ref}`thm-toral-endomorphisms-and-haar-measure`). Hence we may assume (a). Let $B=A^{\mathsf T}$. By
{prf:ref}`prop-determinant-transpose` we have $\det B\neq0$, and so $B$ is injective on $\mathbb{Z}^d$
({prf:ref}`cor-invertible-matrices`(2)). The matrices $B$ and $A$ have the same eigenvalues ({prf:ref}`prop-characteristic-polynomial`(2)
and {prf:ref}`thm-eigenvalues-as-zeros`(1)). By {prf:ref}`prop-rules-for-the-characters-of-the-torus`(1) and
{prf:ref}`prop-characters-and-homomorphisms-of-tori` we have

$$
e_n\circ F=e_n(b)\,e_{Bn}\qquad(n\in\mathbb{Z}^d).
$$

For $k\geq1$ let $q_k(t)=1+t+\dots+t^{k-1}$, so that $q_k(t)(t-1)=t^k-1$. The matrix $B$ is similar over $\mathbb{C}$ to an upper triangular
matrix ({prf:ref}`thm-triangularisable-endomorphisms`). If $\mu_1,\dots,\mu_d$ are the entries on its diagonal, then
$\det q_k(B)=\prod_iq_k(\mu_i)$ ({prf:ref}`prop-determinant-rules`(4)). Since $q_k(1)=k\neq0$, the zeros of $q_k$ are the numbers $\mu\neq1$
with $\mu^k=1$. So $\det q_k(B)=0$ if and only if $A$ has an eigenvalue $\mu\neq1$ with $\mu^k=1$.

Let (b) and (c) hold, and let $f\in L^2(\lambda)$ with $f\circ F=f$ almost everywhere. The map $f\mapsto f\circ F$ is linear and isometric
on $L^2(\lambda)$ ({prf:ref}`prop-invariant-measures-and-integrals`(2)), and so
$\sum_n\widehat f(n)\,e_n(b)\,e_{Bn}=\sum_n\widehat f(n)\,e_n$. The coefficients of $e_{Bn}$ ({prf:ref}`thm-fourier-series-on-the-torus`)
give $\widehat f(Bn)=e_n(b)\,\widehat f(n)$, because $B$ is injective. In particular $|\widehat f(B^kn)|=|\widehat f(n)|$ for all
$k\in\mathbb{N}$. Let $n\neq0$. If the elements $B^kn$ with $k\in\mathbb{N}$ form an infinite set, then $\widehat f(n)=0$, because the sum
of the values of $|\widehat f|^2$ is finite. Otherwise $B^in=B^jn$ for some $0\leq i<j$, and so $B^kn=n$ with $k=j-i$, because $B$ is
injective. Then $q_k(B)(Bn-n)=0$, and $\det q_k(B)\neq0$ by (b). So $Bn=n$, and $\widehat f(n)=e_n(b)\,\widehat f(n)$. By (c) we get
$\widehat f(n)=0$. Hence $f$ is constant almost everywhere, and $F$ is ergodic by {prf:ref}`thm-ergodicity-and-invariant-functions`(3).

Conversely, let $F$ be ergodic. If $n\neq0$, $Bn=n$, and $e_n(b)=1$, then $e_n\circ F=e_n$, but $e_n$ is not constant almost everywhere, a
contradiction. So (c) holds. Suppose that (b) does not hold. Then $\det q_k(B)=0$ for some $k\geq1$, and by
{prf:ref}`cor-invertible-matrices`(2) there is $n\in\mathbb{Z}^d$ with $n\neq0$ and $q_k(B)n=0$. So $B^kn=n$ and $\sum_{j<k}B^jn=0$. Let
$r\geq1$ be the least integer with $B^rn=n$. It divides $k$, and $\frac kr\sum_{j<r}B^jn=\sum_{j<k}B^jn=0$. So $\sum_{j<r}B^jn=0$. Let
$n_j=B^jn$ for $0\leq j\leq r$, let $c_0=1$, and let $c_{j+1}=c_j\,e_{n_j}(b)$ for $0\leq j<r$. Then $n_r=n_0$, and $c_r=e_s(b)$ with
$s=n_0+\dots+n_{r-1}=0$, so that $c_r=1=c_0$. The function $g=\sum_{j<r}c_je_{n_j}$ satisfies

$$
g\circ F=\sum_{j<r}c_j\,e_{n_j}(b)\,e_{n_{j+1}}=\sum_{j<r}c_{j+1}\,e_{n_{j+1}}=g .
$$

The elements $n_0,\dots,n_{r-1}$ are pairwise different, and so $\widehat g(n)=1$. As $n\neq0$, the function $g$ is not constant almost
everywhere, and this contradicts the ergodicity of $F$.
:::

For $b=0$ the conditions (b) and (c) together say that no eigenvalue of $A$ is a root of unity
({prf:ref}`lem-fixed-vectors-of-powers-of-integer-matrices` for $p=1$). For $A=1$ the theorem says that the translation by $b$ is ergodic if
and only if $e_n(b)\neq1$ for all $n\neq0$. By {prf:ref}`thm-ergodic-translations-of-compact-groups` this means that the multiples of $b$
are dense in $\mathbb{T}^d$. In dimension $1$ we get all affine maps of the circle. It is convenient to state this for circles of any
length.

:::{prf:lemma} Circles of different lengths
:label: lem-circles-of-different-lengths

Let $p>0$, let $\psi\colon\mathbb{T}_p\to\mathbb{T}$ be the map $\psi(\pi_p(x))=\pi(\frac xp)$, let $\mu$ be a Haar measure on
$\mathbb{T}_p$, and let $\lambda$ be the Haar measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$. Then $\psi$ is an isomorphism of
topological groups, and it takes $\mu$ to $\mu(\mathbb{T}_p)\,\lambda$. A measurable map $F\colon\mathbb{T}_p\to\mathbb{T}_p$ is ergodic for
$\mu$ if and only if the map $\psi\circ F\circ\psi^{-1}$ of $\mathbb{T}$ is ergodic for $\lambda$.
:::

:::{prf:proof}
The first claim is {prf:ref}`thm-circle-isomorphism`(2). The number $c=\mu(\mathbb{T}_p)$ is positive and finite
({prf:ref}`prop-haar-measure-properties`(1) and (2)), and $c^{-1}\mu$ is the Haar measure on $\mathbb{T}_p$ that has the value $1$ at
$\mathbb{T}_p$. By {prf:ref}`prop-haar-measure-compact-abelian`(3) its image under $\psi$ is $\lambda$. By
{prf:ref}`prop-rules-for-ergodic-maps`(1) a map is ergodic for $\mu$ if and only if it is ergodic for $c^{-1}\mu$, and the last claim
follows from {prf:ref}`prop-factors-of-ergodic-maps`(2).
:::

:::{prf:corollary} Affine maps of the circle
:label: cor-affine-maps-of-the-circle

Let $p>0$, let $n\in\mathbb{Z}$ with $|n|\geq2$, and let $b\in\mathbb{T}_p$. The map $u\mapsto nu+b$ of $\mathbb{T}_p$ is ergodic for the
Haar measure.
:::

:::{prf:proof}
The isomorphism $\psi\colon\mathbb{T}_p\to\mathbb{T}$ of {prf:ref}`lem-circles-of-different-lengths` carries this map to
$u\mapsto nu+\psi(b)$. So we may assume $p=1$. {prf:ref}`thm-ergodic-affine-maps-of-tori` applies to the matrix $A=(n)$: its only eigenvalue
$n$ is not a root of unity, and $nk=k$ holds only for $k=0$.
:::

:::{prf:corollary} Ergodic rotations of circles
:label: cor-ergodic-rotations-of-circles

Let $p>0$ and $a\in\mathbb{R}$. The rotation $u\mapsto u+\pi_p(a)$ of $\mathbb{T}_p$ is ergodic for the Haar measure if and only if
$\frac ap$ is irrational, that is, if and only if $\pi_p(a)$ has infinite order.
:::

:::{prf:proof}
The two conditions are equivalent by {prf:ref}`prop-circle-torsion`(1). The isomorphism of {prf:ref}`lem-circles-of-different-lengths`
carries the rotation to the rotation of $\mathbb{T}$ by the class of $\frac ap$. By {prf:ref}`thm-ergodic-affine-maps-of-tori` for the
matrix $A=(1)$ the latter is ergodic if and only if $e^{2\pi ina/p}\neq1$ for all integers $n\neq0$, that is, if and only if $\frac ap$ is
irrational.
:::

For the circle $\mathbb{T}$ see also {prf:ref}`ex-eigenvalues-on-the-circle`, which also determines the eigenvalues of the irrational
rotations and of the maps $u\mapsto nu$ with $|n|\geq2$. The rotations of infinite order are even uniquely ergodic
({prf:ref}`cor-irrational-rotations-are-uniquely-ergodic`).

The affine maps of $\mathbb{T}_p$ that are neither rotations nor covered by {prf:ref}`cor-affine-maps-of-the-circle` are not ergodic. The
map $u\mapsto b$ is constant and does not preserve the Haar measure. The map $u\mapsto b-u$ preserves it, but the eigenvalue $-1$ of its
linear part is a root of unity different from $1$. The ergodicity of the map $u\mapsto nu$ with $|n|\geq2$ can also be deduced from the
following theorem, in which no map occurs. A set that is equal to its preimage under this map is invariant under the rotations by all
elements $w$ with $n^jw=0$ for some $j\in\mathbb{N}$.

:::{prf:theorem} Sets that are almost invariant under rotations of finite order
:label: thm-sets-almost-invariant-under-finite-rotations

Let $p>0$, let $\mu$ be a Haar measure on $\mathbb{T}_p$, and let $C\subseteq\mathbb{T}_p$ be a set in the domain of the completion of
$\mu$. Let $(w_j)_{j\in\mathbb{N}}$ be a sequence in $\mathbb{T}_p$ such that $w_j$ has a finite order $n_j$ and $n_j\to\infty$ for
$j\to\infty$. If

$$
n_j\,\mu\bigl((w_j+C)\mathbin{\triangle}C\bigr)\to0\qquad\text{for }j\to\infty,
$$

then $\mu(C)=0$ or $\mu(\mathbb{T}_p\setminus C)=0$.
:::

:::{prf:proof}
The isomorphism of {prf:ref}`lem-circles-of-different-lengths` takes $\mu$ to a multiple of $\lambda$, preserves the orders of the elements,
and carries translations to translations. So we may assume that $p=1$ and $\mu=\lambda$. We may also replace $C$ by a Borel set that differs
from it by a null set. For $w\in\mathbb{T}$ let $N(w)=\lambda\bigl((w+C)\mathbin{\triangle}C\bigr)$. The set $(v+w+C)\mathbin{\triangle}C$
is contained in the union of $v+\bigl((w+C)\mathbin{\triangle}C\bigr)$ and $(v+C)\mathbin{\triangle}C$, and $\lambda$ is invariant under
translations. So $N(v+w)\leq N(v)+N(w)$ for $v,w\in\mathbb{T}$, and hence $N(mw)\leq mN(w)$ for $m\in\mathbb{N}$.

Let $f=1_C$. For $w\in\mathbb{T}$ the function $f_w(u)=f(u-w)$ is the indicator function of $w+C$, and by the invariance of $\lambda$

$$
\widehat{f_w}(k)=\int f(u-w)\,\overline{e_k(u)}\,d\lambda(u)=\overline{e_k(w)}\,\widehat f(k)\qquad(k\in\mathbb{Z}).
$$

So {prf:ref}`thm-fourier-series-on-the-torus` for $f_w-f$ gives

$$
N(w)=\int|f_w-f|^2\,d\lambda\geq|e_k(w)-1|^2\,|\widehat f(k)|^2 .
$$

Let $k\neq0$, and let $j$ be so large that $n_j\geq2|k|$. There is an integer $h$ with
$\bigl|\frac h{n_j}-\frac1{2k}\bigr|\leq\frac1{2n_j}$. The multiples of $w_j$ are the elements $\pi(\frac i{n_j})$ with $i\in\mathbb{Z}$
({prf:ref}`prop-circle-torsion`(2)). So there is an integer $m$ with $0\leq m<n_j$ and $mw_j=\pi(\frac h{n_j})$. The number
$t=\frac{kh}{n_j}$ satisfies $|t-\frac12|\leq\frac{|k|}{2n_j}\leq\frac14$, and so $|e_k(mw_j)-1|=|e^{2\pi it}-1|=2|\sin(\pi t)|\geq\sqrt2$.
Therefore

$$
2\,|\widehat f(k)|^2\leq N(mw_j)\leq m\,N(w_j)\leq n_j\,N(w_j)\to0 .
$$

Hence $\widehat f(k)=0$ for all $k\neq0$, and $f$ is constant almost everywhere.
:::

It is not enough that the numbers $n_j\,\mu\bigl((w_j+C)\mathbin{\triangle}C\bigr)$ are bounded. If $C$ is an arc of $\mathbb{T}$ that is
neither a null set nor the complement of one, and $w_j=\pi(\frac1j)$, then $n_j\,\lambda\bigl((w_j+C)\mathbin{\triangle}C\bigr)=2$ for all
large $j$.

:::{prf:corollary} Sets that are invariant under rotations of finite order
:label: cor-sets-invariant-under-finite-rotations

Let $p>0$, let $\mu$ be a Haar measure on $\mathbb{T}_p$, and let $C\subseteq\mathbb{T}_p$ be a set in the domain of the completion of
$\mu$. If there are elements $w\in\mathbb{T}_p$ of arbitrarily large finite order with $w+C=C$ almost everywhere, then $\mu(C)=0$ or
$\mu(\mathbb{T}_p\setminus C)=0$.
:::

:::{prf:proof}
There is a sequence of such elements $w_j$ whose orders tend to infinity, and {prf:ref}`thm-sets-almost-invariant-under-finite-rotations`
applies, because $\mu\bigl((w_j+C)\mathbin{\triangle}C\bigr)=0$.
:::

(sec-te-examples)=
## The cat map and other examples

:::{prf:definition} Cat map
:label: def-cat-map

The *cat map* is the toral endomorphism $T_P$ of $\mathbb{T}^2$ with

$$
P=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad\text{that is,}\qquad T_P(u,v)=(2u+v,\ u+v).
$$
:::

The exchange of the two coordinates turns $T_P$ into the toral endomorphism $(u,v)\mapsto(u+v,u+2v)$, which is also called the cat map.

:::{prf:example} The cat map
:label: ex-cat-map

The cat map $T_P$ is a toral automorphism with the inverse $(u,v)\mapsto(u-v,\,-u+2v)$. The eigenvalues of $P$ are $\frac{3+\sqrt5}2>1$ and
$\frac{3-\sqrt5}2<1$. So no eigenvalue has absolute value $1$, and $T_P$ is ergodic for the Haar measure on $\mathbb{T}^2$.
:::

:::{prf:proof}
We have $\det P=1$ and $\operatorname{tr}P=3$. The matrix with the rows $(1,-1)$ and $(-1,2)$ is the inverse of $P$, and
{prf:ref}`prop-toral-automorphisms` applies. The eigenvalues are the zeros of $t^2-3t+1$. The last claim is
{prf:ref}`prop-automorphisms-of-the-two-dimensional-torus`.
:::

The directions that the cat map stretches and compresses are described in {prf:ref}`ex-hyperbolic-sets`(1). The suspension of the cat map is
a flow on a compact manifold of dimension $3$ ({prf:ref}`ex-anosov-flows`(1)).

:::{prf:example} Toral endomorphisms
:label: ex-toral-endomorphisms

Let $\lambda$ be the Haar measure on $\mathbb{T}^2$.

1. The map $(u,v)\mapsto(2u,v)$ preserves $\lambda$. It is not injective, and it is not ergodic.
1. The map $(u,v)\mapsto(-v,u)$ is a toral automorphism whose fourth power is the identity. It is not ergodic. The exchange
   $(u,v)\mapsto(v,u)$ is not ergodic either.
1. The map $(u,v)\mapsto(u+v,u+v)$ does not preserve $\lambda$. Its image is the set of the points $(w,w)$ with $w\in\mathbb{T}$, and this
   is a null set.
1. Let $a\in\mathbb{T}$. The affine map $(u,v)\mapsto(u+a,u+v)$ is ergodic for $\lambda$ if and only if $a$ has infinite order. The toral
   endomorphism $(u,v)\mapsto(u,u+v)$ is not ergodic.
:::

:::{prf:proof}
(1) The matrix has determinant $2$ and the eigenvalues $2$ and $1$. So {prf:ref}`thm-toral-endomorphisms-and-haar-measure` and
{prf:ref}`thm-ergodic-toral-endomorphisms` apply. The points $(\frac12+\mathbb{Z},0)$ and $(0,0)$ have the same image.

(2) The matrix has the rows $(0,-1)$ and $(1,0)$, determinant $1$, and the eigenvalues $i$ and $-i$. The matrix of the exchange has the rows
$(0,1)$ and $(1,0)$ and the eigenvalues $1$ and $-1$. So {prf:ref}`thm-ergodic-toral-endomorphisms` applies to both.

(3) The determinant of the matrix is $0$, and {prf:ref}`thm-toral-endomorphisms-and-haar-measure` applies. The diagonal is a null set of the
product measure $\lambda$ ({prf:ref}`prop-null-sets-in-products`), since the points of $\mathbb{T}$ are null sets.

(4) The matrix $A$ has the rows $(1,0)$ and $(1,1)$, determinant $1$, and the only eigenvalue $1$. For $n=(n_1,n_2)$ we have
$A^{\mathsf T}n=(n_1+n_2,n_2)$. So $A^{\mathsf T}n=n$ if and only if $n_2=0$. For $b=(a,0)$ and $a=\pi(s)$ with $s\in\mathbb{R}$ we have
$e_n(b)=e^{2\pi in_1s}$ for these $n$. By {prf:ref}`thm-ergodic-affine-maps-of-tori` the map is ergodic if and only if $e^{2\pi in_1s}\neq1$
for all $n_1\neq0$, that is, if $a$ has infinite order. For $a=0$ we get the last claim.
:::

The affine map in (4) is even uniquely ergodic if $a$ has infinite order ({prf:ref}`thm-uniquely-ergodic-maps-of-the-torus`).

:::{prf:example} An ergodic automorphism with eigenvalues of absolute value one
:label: ex-ergodic-automorphism-with-unit-eigenvalues

The toral automorphism of $\mathbb{T}^4$ with the matrix

$$
A=\begin{pmatrix}0&0&0&-1\\1&0&0&1\\0&1&0&1\\0&0&1&1\end{pmatrix}
$$

is ergodic for the Haar measure, although two of the four eigenvalues of $A$ have absolute value $1$.
:::

:::{prf:proof}
Let $b_1,\dots,b_4$ be the unit vectors. Then $b_2=Ab_1$, $b_3=A^2b_1$, $b_4=A^3b_1$, and $A^4b_1=-b_1+b_2+b_3+b_4$. So $q(A)b_1=0$ for the
polynomial $q(t)=t^4-t^3-t^2-t+1$. For a polynomial $r\neq0$ of degree at most $3$ we have $r(A)b_1\neq0$. By the Cayley–Hamilton theorem
({prf:ref}`thm-cayley-hamilton`) $\chi_A(A)b_1=0$. The polynomial $\chi_A-q$ has degree at most $3$ and satisfies $(\chi_A-q)(A)b_1=0$. So
$\chi_A=q$, and $\det A=q(0)=1$.

For $t\neq0$ let $s=t+t^{-1}$. Then $q(t)=t^2(s^2-s-3)$. So the zeros of $q$ are the solutions $t$ of $t+t^{-1}=s_1$ and of $t+t^{-1}=s_2$
with $s_1=\frac{1+\sqrt{13}}2>2$ and $s_2=\frac{1-\sqrt{13}}2\in(-2,0)$. The first equation has two real solutions different from $\pm1$.
The solutions of the second one, that is, of $t^2-s_2t+1=0$, are two conjugate numbers $\mu$ and $\overline\mu$ that are not real, with
$|\mu|^2=\mu\overline\mu=1$.

Suppose that an eigenvalue is a root of unity. Then it is $\mu$ or $\overline\mu$. So there is $p\geq1$ such that the polynomials $q$ and
$t^p-1$ with rational coefficients have a common zero. Let $g$ be their monic greatest common divisor in $\mathbb{Q}[t]$. It is not
constant, all its zeros have absolute value $1$, and they are simple. Since the coefficients of $g$ are real, its zeros are $\mu$ and
$\overline\mu$, and $g=t^2-s_2t+1$. But $s_2$ is irrational, a contradiction. By {prf:ref}`thm-ergodic-toral-endomorphisms` the automorphism
is ergodic.
:::

% history

Halmos proved in 1943 that a continuous automorphism of a compact abelian group is ergodic for the Haar measure if and only if the induced
automorphism of the character group has no finite orbits besides that of the trivial character (Theorem 1, p. 620 of {cite}`Halmos1943`). By
the same theorem this is also the condition for the automorphism to be mixing in the sense of the paper: every measurable function $f$ whose
composition with the automorphism is almost everywhere equal to a constant multiple of $f$ is constant almost everywhere. The paper
describes the automorphisms of the torus of dimension $n$ by the integer matrices with determinant $1$ or $-1$ and deduces that such an
automorphism is ergodic if and only if no eigenvalue of its matrix is a root of unity (p. 623 of {cite}`Halmos1943`). Kaplansky extended the
criterion in 1949 to all compact groups: a continuous automorphism is ergodic if and only if the trivial representation is the only
irreducible representation that has a finite orbit (p. 111 of {cite}`Kaplansky1949Groups`).

Rokhlin's paper of 1949 treats the continuous endomorphisms of a compact commutative group onto itself. Such a map is ergodic if and only if
no character other than the trivial one has a finite orbit under the dual endomorphism (p. 333 of {cite}`Rokhlin1949`), and then it is
mixing of all orders (p. 334 of {cite}`Rokhlin1949`). The first example is the torus with a nonsingular integer matrix. According to it the
endomorphism is an automorphism if and only if the determinant is $1$ or $-1$, and it is ergodic if and only if no eigenvalue is a root of
unity. In dimension $2$ the automorphisms that are not ergodic are those with determinant $-1$ and trace $0$, and those with determinant $1$
and a trace of absolute value at most $2$ (pp. 339–340 of {cite}`Rokhlin1949`); this is the equivalence of (a) and (c) in
{prf:ref}`prop-automorphisms-of-the-two-dimensional-torus`. The introduction says that the contents of two sections, among them the one with
the criterion for ergodicity, had been reported at the University of Moscow in February 1941, and that Halmos had published their essential
part in 1943 (p. 329 of {cite}`Rokhlin1949`).

Halmos's lectures of 1956 treat the automorphisms of compact abelian groups by the same method, with the sum of the characters in a finite
orbit as the invariant function, and show that the ergodic ones are mixing (pp. 53–54 of {cite}`Halmos1956`). They work out the
two-dimensional torus (pp. 8 and 55 of {cite}`Halmos1956`). Walters's book determines all continuous endomorphisms of the torus and decides
which of them are surjective or bijective (Theorem 0.15, p. 15 of {cite}`Walters1982`). It contains the criterion by characters for
surjective endomorphisms of compact abelian groups, which it credits to Rokhlin and Halmos independently, and its consequence for the
eigenvalues in the case of the torus (Theorem 1.10 and Corollary 1.10.1, pp. 30–31 of {cite}`Walters1982`). The proofs on this page follow
this method.

For affine maps with a surjective linear part on compact, connected, metrizable abelian groups Walters's book has a criterion for
ergodicity. On the torus it says that no eigenvalue of the matrix $A$ is a root of unity different from $1$, and that the translation vector
and the image of $T_{A-1}$ together generate a dense subgroup (Theorem 1.11, pp. 31–32 of {cite}`Walters1982`). In
{prf:ref}`thm-ergodic-affine-maps-of-tori` the condition (c) stands in place of the second one. The book adds that Hahn, Hoare, and Parry
investigated the equivalence (p. 31 of {cite}`Walters1982`). A paper of Hahn of 1963 on the affine transformations of compact abelian
groups, which we have not seen {cite:p}`Hahn1963`, is the one that Hoare and Parry say they supplement (p. 88 of {cite}`HoareParry1966`).

The cat map is an example in the book of Arnold and Avez on classical mechanics. A figure shows the head of a cat, drawn in the unit square,
and its images under the map and under its square (Example 1.16 and Figure 1.17, pp. 5–6 of {cite}`ArnoldAvez1968`). The book also shows for
this map that the trivial character is the only one with a finite orbit (Example 10.1, p. 28 of {cite}`ArnoldAvez1968`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the ergodicity of the affine maps of the circle with a
factor of absolute value at least $2$ is in `Mathlib/Dynamics/Ergodic/AddCircle.lean` (by Oliver Nash). It is deduced there from the theorem
on sets that are almost invariant under rotations of finite order, which has the factor $n_j^2$ in place of $n_j$, and whose proof uses
Lebesgue's density theorem in place of Fourier series. The ergodic rotations are in `Mathlib/Dynamics/Ergodic/AddCircleAdd.lean` (by Yury
Kudryashov), and the characters of the torus and their orthonormal basis are in `Mathlib/Analysis/Fourier/AddCircleMulti.lean` (by David
Loeffler). The other results are in Tau Ceti (by the Tau Ceti contributors). The toral endomorphisms, their iterates, kernels, and inverses,
and the invariance of the Haar measure for $\det A\neq0$ are in `TauCeti/Dynamics/Ergodic/ToralEndomorphism.lean`. In the directory of the
same name `Ergodic.lean` has the converse of this invariance, the Fourier coefficients, and the criterion by the orbits of the characters,
and `RootOfUnity.lean` has the two criteria by eigenvalues and by determinants. The homomorphisms of tori given by rectangular matrices are
defined in `TauCeti/Topology/Algebra/Module/Matrix.lean`, and the isomorphism of {prf:ref}`thm-kernel-of-a-toral-endomorphism` is in
`TauCeti/Topology/Instances/AddCircle/Torus.lean`, for a power of a circle of any length. The composition of a character with such a
homomorphism is in `TauCeti/Analysis/Fourier/Monomial.lean`. The file `TauCeti/Analysis/Fourier/Pontryagin/Torus.lean` determines the
characters of the torus, which is the case $m=1$ of {prf:ref}`thm-continuous-homomorphisms-of-tori`. The projection of $\mathbb{R}^d$ onto
the torus and the function $\|u\|$ are in `TauCeti/Topology/Instances/AddCircle/UnitAddTorus.lean` and in
`TauCeti/Analysis/Normed/Group/AddCircle/Basic.lean`, and the criterion for ergodic rotations by the irrationality of $\frac ap$ is in
`TauCeti/Dynamics/Ergodic/AddCircleAdd.lean`. The lemmas on fixed vectors and on finite orbits are in
`TauCeti/LinearAlgebra/Matrix/FiniteOrbit.lean`, for matrices over an integral domain, and the matrix of the cat map with its determinant
and its characteristic polynomial is in `TauCeti/Dynamics/CatMap.lean`; that the cat map is ergodic, and that the exchange of the two
coordinates is not, is in the files `CatMapErgodic.lean` and `ToralSwap.lean` of the directory `TauCeti/Examples/Dynamics/Ergodic`. These
files do not contain the ergodic affine maps of the torus in general, the statement on the eigenvalues outside the unit disc, the
classification of the ergodic automorphisms in dimension $2$, and the examples in dimensions $2$ and $4$ other than the first one, the
exchange of the coordinates, and the cat map.
