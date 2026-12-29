(sec-holomorphic-functional-calculus)=
# Holomorphic functional calculus

Let $a$ be an element of a complex Banach algebra with a unit. The holomorphic functional calculus gives a meaning to $f(a)$ for every
function $f$ that is holomorphic near the spectrum of $a$: one integrates $f$ times the resolvent of $a$ along a contour around the
spectrum. For a polynomial $f$ this is the usual $f(a)$. If $f$ is $1$ near one part of the spectrum and $0$ near the rest, then $f(a)$ is an
idempotent. For a matrix it is the projection onto a sum of generalised eigenspaces.

This page contains the following statements.

* {prf:ref}`def-dyadic-contour`: the contour of dyadic squares around a compact set.
* {prf:ref}`lem-dyadic-contour`: Cauchy's theorem and Cauchy's formula for these contours.
* {prf:ref}`def-holomorphic-functional-calculus`: the element $f(a)$.
* {prf:ref}`thm-holomorphic-functional-calculus`: the map $f\mapsto f(a)$ is a continuous homomorphism.
* {prf:ref}`def-holomorphic-germs`: germs of holomorphic functions at a compact set.
* {prf:ref}`thm-holomorphic-calculus-uniqueness`: the map $f\mapsto f(a)$ is the only continuous homomorphism that maps $1$ to $1$ and the function $z$ to $a$.
* {prf:ref}`prop-holomorphic-calculus-contours`: circles and other contours.
* {prf:ref}`thm-holomorphic-spectral-mapping`: the spectral mapping theorem, also for the parts of the spectrum of an operator.
* {prf:ref}`thm-holomorphic-calculus-composition`: composition of functions.
* {prf:ref}`prop-holomorphic-calculus-power-series`: power series.
* {prf:ref}`prop-holomorphic-calculus-homomorphisms`: commuting elements, homomorphisms, adjoints, and normal elements.
* {prf:ref}`cor-holomorphic-logarithms`: logarithms and roots.
* {prf:ref}`thm-riesz-idempotents`: the idempotents that belong to the parts of a disconnected spectrum.
* {prf:ref}`thm-decomposition-along-the-spectrum`: the decomposition of an operator along its spectrum.
* {prf:ref}`prop-isolated-spectral-points`: isolated points of the spectrum and poles of the resolvent.
* {prf:ref}`ex-holomorphic-calculus-matrices`: functions of matrices.

Throughout, $A$ is a complex Banach algebra with unit $1\neq0$, and $a\in A$. The spectrum $\sigma(a)$ is a non-empty compact set
({prf:ref}`thm-spectrum-compact`), and the resolvent $R_a(\lambda)=(\lambda1-a)^{-1}$ is a holomorphic function on
$\rho(a)=\mathbb{C}\setminus\sigma(a)$ with values in $A$ ({prf:ref}`prop-resolvent-derivative`). We write $\lambda-a$ for
$\lambda1-a$. The main example is $A=B(X)$ for a complex Banach space $X\neq0$, and then we write $T$ for $a$. For an open set
$U\subseteq\mathbb{C}$ let $\mathcal{O}(U)$ be the algebra of the holomorphic functions $U\to\mathbb{C}$. Integrals along paths and over the
boundary of a square are those of {prf:ref}`def-path-integral`, for functions with values in a complex Banach space.

(sec-hfc-contours)=
## Contours of dyadic squares

:::{prf:definition} Contour of dyadic squares
:label: def-dyadic-contour

Let $n\geq0$. A *dyadic square* of order $n$ is a set

$$
\{x+iy:j2^{-n}\leq x\leq(j+1)2^{-n},\ k2^{-n}\leq y\leq(k+1)2^{-n}\}\qquad\text{with }j,k\in\mathbb{Z}.
$$

Let $K\subseteq\mathbb{C}$ be compact. Finitely many dyadic squares of order $n$ meet $K$. Let $S_n(K)$ be their union, and let $V_n(K)$ be the
interior of $S_n(K)$. The *contour* $\Gamma_n(K)$ consists of the sides that belong to exactly one of these squares, and each of them has
the direction that has this square on its left. For a continuous function $g$ on the union of these sides, $\int_{\Gamma_n(K)}g(z)\,dz$ is the
sum of the integrals along them.
:::

:::{prf:lemma} Cauchy's theorem for contours of dyadic squares
:label: lem-dyadic-contour

Let $K\subseteq U\subseteq\mathbb{C}$, where $K$ is compact and $U$ is open, and let $E$ be a complex Banach space.

1. For every $n\geq0$ the set $V_n(K)$ contains $K$, and it is disjoint from the sides in $\Gamma_n(K)$. We have
   $S_{n+1}(K)\subseteq S_n(K)$, and $S_n(K)\subseteq U$ for all large $n$.
1. Let $S_n(K)\subseteq U$, and let $h\colon U\to E$ be holomorphic. Then $\int_{\Gamma_n(K)}h(w)\,dw=0$, and
   $$
   h(z)=\frac1{2\pi i}\int_{\Gamma_n(K)}\frac{h(w)}{w-z}\,dw\qquad\text{for }z\in V_n(K).
   $$
1. Let $S_n(K)\subseteq U$, and let $g\colon U\setminus K\to E$ be holomorphic. Then
   $\int_{\Gamma_m(K)}g(z)\,dz=\int_{\Gamma_n(K)}g(z)\,dz$ for all $m\geq n$.
1. Let $Q$ be a closed square with sides parallel to the axes whose corners have integral real and imaginary parts, let $K$ be contained in
   the interior of $Q$, and let $g\colon\mathbb{C}\setminus K\to E$ be holomorphic. Then $\int_{\Gamma_n(K)}g(z)\,dz=\int_{\partial Q}g(z)\,dz$ for all $n\geq0$.
:::

:::{prf:proof}
We first describe how integrals over the boundaries of squares are added. We give every side of a dyadic square of order $n$ a direction. For a
finite set $F$ of dyadic squares of order $n$ and a side $s$ let $c_F(s)$ be $1$ if only the square on the left of $s$ belongs to $F$, let it be
$-1$ if only the square on the right does, and let it be $0$ otherwise. Let $\partial F$ be the set of the sides $s$ with $c_F(s)\neq0$, and
let $\int_{\partial F}g=\sum_sc_F(s)\int_sg(z)\,dz$ for every continuous $g$ on the union of these sides. This does not depend on the chosen
directions. If $F$ consists of one square $Q$, then $\int_{\partial F}g=\int_{\partial Q}g(z)\,dz$. If $F$ is the set of the squares
that meet $K$, we get the integral over $\Gamma_n(K)$. If $F$ and $G$ are disjoint, then $c_{F\cup G}=c_F+c_G$, and so

$$
\int_{\partial(F\cup G)}g=\int_{\partial F}g+\int_{\partial G}g,
$$

whenever $g$ is continuous on the sides of $\partial F$ and of $\partial G$.

(1) Let $z\in K$. All dyadic squares of order $n$ that contain $z$ meet $K$, and their union is a neighbourhood of $z$. So $z\in V_n(K)$. A side in
$\Gamma_n(K)$ also belongs to a dyadic square $Q$ of order $n$ that does not meet $K$. The interior of $Q$ is disjoint from $S_n(K)$, and every
point of the side is a limit of points of this interior. So no point of the side lies in $V_n(K)$. A dyadic square of order $n+1$ is contained
in one of order $n$, and this square meets $K$ if the small one does. The points of $S_n(K)$ have at most the distance $\sqrt2\cdot2^{-n}$ from $K$.
For large $n$ this is less than the distance from $K$ to $\mathbb{C}\setminus U$.

(2) Let $F$ be the set of the squares that meet $K$. By {prf:ref}`thm-cauchy-goursat-rectangle` we have $\int_{\partial Q}h(w)\,dw=0$ for all
$Q\in F$. Adding these integrals gives the first claim. Let $z$ be an interior point of a square $Q_0\in F$. The function
$w\mapsto(h(w)-h(z))/(w-z)$ on $U\setminus\{z\}$ extends to a holomorphic function on $U$
({prf:ref}`thm-removable-singularity-holomorphic`). So its integral over $\Gamma_n(K)$ is $0$, and

$$
\int_{\Gamma_n(K)}\frac{h(w)}{w-z}\,dw=h(z)\int_{\Gamma_n(K)}\frac{dw}{w-z}=h(z)\int_{\partial Q_0}\frac{dw}{w-z}.
$$

In the last step we used that $\int_{\partial Q}(w-z)^{-1}\,dw=0$ for every $Q\neq Q_0$ in $F$. Let $I(z)$ be the last integral. For $z$ in the
interior of $Q_0$ we can differentiate under the integral. So $I'(z)=\int_{\partial Q_0}(w-z)^{-2}\,dw=0$, because
$w\mapsto-(w-z)^{-1}$ is a primitive of the integrand. Hence $I$ is constant. Let $c$ be the centre of $Q_0$ and $2r$ the length of its sides. The four
sides are the paths $t\mapsto c+i^k(r+it)$ with $-r\leq t\leq r$ and $k=0,1,2,3$. So

$$
I(c)=4\int_{-r}^r\frac{i\,dt}{r+it}=4i\int_{-r}^r\frac{r-it}{r^2+t^2}\,dt=4i\int_{-r}^r\frac{r\,dt}{r^2+t^2}=2\pi i.
$$

This proves the formula if $z$ is an interior point of a square in $F$. These points are dense in the open set $V_n(K)$, and both sides of the
formula are continuous functions of $z$ on $V_n(K)$ by (1). So it holds for all $z\in V_n(K)$.

(3) It suffices to treat $m=n+1$. Let $G$ be the set of the dyadic squares of order $n+1$ that are contained in $S_n(K)$, let $F'\subseteq G$ be
the set of those that meet $K$, and let $G'=G\setminus F'$. By (1), $F'$ consists of all dyadic squares of order $n+1$ that meet $K$. The sides in
$\partial G$ are the halves of the sides in $\Gamma_n(K)$, with the same directions. So the integral of $g$ over $\partial G$ is the one over
$\Gamma_n(K)$. The function $g$ is defined on the sides in $\partial F'$ by (1), and on the squares in $G'$. So

$$
\int_{\Gamma_n(K)}g(z)\,dz=\int_{\Gamma_{n+1}(K)}g(z)\,dz+\sum_{Q\in G'}\int_{\partial Q}g(z)\,dz,
$$

and the integrals in the sum are $0$ by {prf:ref}`thm-cauchy-goursat-rectangle`.

(4) The set $Q$ is a union of dyadic squares of order $n$. A dyadic square of order $n$ that meets $K$ contains an interior point of $Q$, so
it is contained in $Q$. The squares in $Q$ that do not meet $K$ contribute $0$, as in (3).
:::

(sec-hfc-definition)=
## The functional calculus

:::{prf:definition} Holomorphic functional calculus
:label: def-holomorphic-functional-calculus

Let $U$ be an open set that contains $\sigma(a)$, and let $f\in\mathcal{O}(U)$. We put

$$
f(a)=\frac1{2\pi i}\int_{\Gamma_n(\sigma(a))}f(\lambda)R_a(\lambda)\,d\lambda,
$$

where $n$ is so large that $S_n(\sigma(a))\subseteq U$. By {prf:ref}`lem-dyadic-contour`(3), applied to $\lambda\mapsto f(\lambda)R_a(\lambda)$ on
$U\setminus\sigma(a)$, the element $f(a)$ does not depend on $n$. If two holomorphic functions agree on a neighbourhood of $\sigma(a)$, they give the
same element.
:::

:::{prf:theorem} Holomorphic functional calculus
:label: thm-holomorphic-functional-calculus

Let $U$ be an open set that contains $\sigma(a)$.

1. The map $\mathcal{O}(U)\to A$, $f\mapsto f(a)$, is a homomorphism of algebras. It maps the constant function $1$ to $1$ and the function
   $z\mapsto z$ to $a$. So it maps a polynomial $p$ to $p(a)$. If $q$ is a polynomial without zeros in $U$, it maps $p/q$ to $p(a)q(a)^{-1}$.
1. If $f_k\in\mathcal{O}(U)$ converge to $f\in\mathcal{O}(U)$ uniformly on compact subsets of $U$, then $f_k(a)\to f(a)$.
:::

:::{prf:proof}
(2) The sides in the contour $\Gamma_n(\sigma(a))$ form a compact subset of $U\setminus\sigma(a)$, and the resolvent is bounded on it. So
$f_kR_a\to fR_a$ uniformly there, and the integrals converge ({prf:ref}`prop-path-integral-properties`(2)).

(1) The map is linear. Let $f,g\in\mathcal{O}(U)$. We choose $n$ with $S_n(\sigma(a))\subseteq U$, and we put $\Gamma=\Gamma_n(\sigma(a))$ and
$V=V_n(\sigma(a))$. Then we choose $m$ with $S_m(\sigma(a))\subseteq V$, and we put $\Gamma'=\Gamma_m(\sigma(a))$. The sides in $\Gamma'$ lie in $V$,
and those in $\Gamma$ do not meet $V$. For $w$ on $\Gamma$ and $z$ on $\Gamma'$ {prf:ref}`lem-resolvent-identities`(2) gives
$(w-z)R_a(w)R_a(z)=R_a(z)-R_a(w)$. So

$$
\begin{aligned}
f(a)g(a)&=\frac1{(2\pi i)^2}\int_\Gamma\int_{\Gamma'}f(w)g(z)\,\frac{R_a(z)-R_a(w)}{w-z}\,dz\,dw\\
&=\frac1{2\pi i}\int_{\Gamma'}\Bigl(\frac1{2\pi i}\int_\Gamma\frac{f(w)}{w-z}\,dw\Bigr)g(z)R_a(z)\,dz\\
&\qquad-\frac1{2\pi i}\int_\Gamma f(w)R_a(w)\Bigl(\frac1{2\pi i}\int_{\Gamma'}\frac{g(z)}{w-z}\,dz\Bigr)dw.
\end{aligned}
$$

The first inner integral is $f(z)$ by {prf:ref}`lem-dyadic-contour`(2), because $z\in V$. In the second one the function $z\mapsto g(z)/(w-z)$ is
holomorphic on $V$, because $w\notin V$. So this integral is $0$ by the same lemma. It follows that $f(a)g(a)=(fg)(a)$.

Let $N>\|a\|$ be an integer, and let $Q$ be the closed square with the corners $\pm N\pm iN$. Its interior contains $\sigma(a)$, because
$|\lambda|\leq\|a\|$ for all $\lambda\in\sigma(a)$. On $\partial Q$ we have $|\lambda|\geq N$, so
$R_a(\lambda)=\sum_{k\geq0}\lambda^{-k-1}a^k$ with uniform convergence. For $m\geq0$ let $u_m(z)=z^m$. By {prf:ref}`lem-dyadic-contour`(4)

$$
u_m(a)=\frac1{2\pi i}\int_{\partial Q}\lambda^mR_a(\lambda)\,d\lambda=\sum_{k\geq0}\Bigl(\frac1{2\pi i}\int_{\partial Q}\lambda^{m-k-1}\,d\lambda\Bigr)a^k=a^m.
$$

Indeed the integrand has a primitive on $\mathbb{C}\setminus\{0\}$ if $k\neq m$. For $k=m$ the integral is $2\pi i$. This follows from
{prf:ref}`lem-dyadic-contour`(2) and (4), applied to $K=\{0\}$, the constant function $1$, and $z=0$. With $m=0$ and $m=1$ we get the claims on the
functions $1$ and $z$. The claim on polynomials follows. Finally $q\cdot(1/q)=1$ gives $q(a)(1/q)(a)=1$.
:::

:::{prf:definition} Germs of holomorphic functions
:label: def-holomorphic-germs

Let $K\subseteq\mathbb{C}$ be compact. We consider the functions that are holomorphic on an open set containing $K$, and we identify two of them
if they agree on a neighbourhood of $K$. Sums and products are defined, and we get an algebra $\mathcal{O}(K)$ with unit, the algebra of the
*germs* of holomorphic functions at $K$. If $\sigma(a)\subseteq K$, then $f(a)$ is defined for $f\in\mathcal{O}(K)$.

Let $L$ be a subset of $K$ that is open and closed in $K$. Then $L$ and $K\setminus L$ are compact, so there are disjoint open sets $U_1\supseteq L$
and $U_2\supseteq K\setminus L$. We write $1_L\in\mathcal{O}(K)$ for the germ of the function that is $1$ on $U_1$ and $0$ on $U_2$. It does not depend
on the choice of the two sets.
:::

:::{prf:theorem} Uniqueness
:label: thm-holomorphic-calculus-uniqueness

Let $K\subseteq\mathbb{C}$ be compact, let $B$ be a complex Banach algebra with unit $1\neq0$, and let $b\in B$. Let
$\Phi\colon\mathcal{O}(K)\to B$ be a homomorphism of algebras with $\Phi(1)=1$ and $\Phi(z)=b$, where $z$ is the identity function. Suppose that
$\Phi(f_k)\to\Phi(f)$ whenever $f_k$ and $f$ are holomorphic on one open set $U\supseteq K$ and $f_k\to f$ uniformly on compact subsets of $U$.
Then $\sigma(b)\subseteq K$, and $\Phi(f)=f(b)$ for all $f\in\mathcal{O}(K)$.
:::

:::{prf:proof}
For $w\in\mathbb{C}\setminus K$ let $r_w(z)=1/(w-z)$. This function is holomorphic near $K$, and $(w-z)r_w=1$. So
$(w-b)\Phi(r_w)=\Phi(r_w)(w-b)=1$. Hence $w\in\rho(b)$ and $\Phi(r_w)=R_b(w)$. This proves $\sigma(b)\subseteq K$.

Let $f$ be holomorphic on the open set $U\supseteq K$. We choose $n$ with $S_n(K)\subseteq U$, and we put $V=V_n(K)$. By
{prf:ref}`lem-dyadic-contour`(2), $f(z)=\frac1{2\pi i}\int_{\Gamma_n(K)}f(w)r_w(z)\,dw$ for all $z\in V$. The function $(w,z)\mapsto f(w)r_w(z)$ is
uniformly continuous if $w$ runs through the sides in $\Gamma_n(K)$ and $z$ through a compact subset of $V$. So the Riemann sums of the
integral, which are linear combinations of functions $r_w$, converge to $f$ uniformly on compact subsets of $V$. We apply $\Phi$ to these sums
and get

$$
\Phi(f)=\frac1{2\pi i}\int_{\Gamma_n(K)}f(w)R_b(w)\,dw.
$$

The map $f\mapsto f(b)$ from $\mathcal{O}(K)$ to $B$ has all the properties that we supposed for $\Phi$, by
{prf:ref}`thm-holomorphic-functional-calculus`. So $f(b)$ is given by the same formula.
:::

:::{prf:proposition} Circles and other contours
:label: prop-holomorphic-calculus-contours

Let $\gamma_1,\dots,\gamma_k$ be paths in $\rho(a)$, let $S$ be the union of their images, and let $f\colon S\to\mathbb{C}$ be continuous.

1. The function
   $$
   h(z)=\frac1{2\pi i}\sum_{j=1}^k\int_{\gamma_j}\frac{f(w)}{w-z}\,dw
   $$
   is holomorphic on $\mathbb{C}\setminus S$, and $h(a)=\frac1{2\pi i}\sum_{j=1}^k\int_{\gamma_j}f(w)R_a(w)\,dw$.
1. Let $f$ be holomorphic on an open set that contains the closed disc $\overline B(c,r)$, and suppose that no point of $\sigma(a)$ has the
   distance $r$ from $c$. Then
   $$
   \frac1{2\pi i}\oint_{|w-c|=r}f(w)R_a(w)\,dw=f_0(a),
   $$
   where $f_0=f$ on $B(c,r)$ and $f_0=0$ on $\mathbb{C}\setminus\overline B(c,r)$. If $\sigma(a)\subseteq B(c,r)$, this is $f(a)$.
:::

:::{prf:proof}
(1) The Riemann sums of the integrals over the parameter intervals give functions $h_l$ that are linear combinations of the functions $r_w(z)=1/(w-z)$ with $w\in S$. As in the
previous proof, they converge to $h$ uniformly on compact subsets of $\mathbb{C}\setminus S$. So $h$ is holomorphic
({prf:ref}`thm-weierstrass-convergence`), and $h_l(a)\to h(a)$. By {prf:ref}`thm-holomorphic-functional-calculus`(1) we have $r_w(a)=R_a(w)$. So
$h_l(a)$ is the corresponding Riemann sum of the integrals of $f(w)R_a(w)$, and these sums converge to the integrals.

(2) By {prf:ref}`thm-cauchy-integral-formula` the function $h$ of (1) for the circle is equal to $f$ on $B(c,r)$. If $|z-c|>r$, then
$w\mapsto f(w)/(w-z)$ is holomorphic on a disc that contains the circle, and $h(z)=0$ by {prf:ref}`thm-cauchy-disc`. So $h=f_0$.
:::

(sec-hfc-rules)=
## Rules

:::{prf:theorem} Spectral mapping theorem
:label: thm-holomorphic-spectral-mapping

Let $U$ be an open set that contains $\sigma(a)$, and let $f\in\mathcal{O}(U)$.

1. The element $f(a)$ is invertible if and only if $f$ has no zero in $\sigma(a)$. In this case $f(a)^{-1}=(1/f)(a)$.
1. We have $\sigma(f(a))=f(\sigma(a))$.
1. Let $A=B(X)$ and $a=T$. If $Tx=\lambda x$ for some $x\neq0$, then $f(T)x=f(\lambda)x$. The sets $f(\sigma_p(T))$, $f(\sigma_{ap}(T))$, and
   $f(\sigma_{com}(T))$ are contained in $\sigma_p(f(T))$, $\sigma_{ap}(f(T))$, and $\sigma_{com}(f(T))$. If $f$ is not constant on any
   component of $U$ that meets $\sigma(T)$, then these inclusions are equalities.
:::

:::{prf:proof}
Let $\lambda\in\sigma(a)$. The function $z\mapsto(f(\lambda)-f(z))/(\lambda-z)$ extends to a function $h\in\mathcal{O}(U)$
({prf:ref}`thm-removable-singularity-holomorphic`). So

$$
f(\lambda)-f(a)=(\lambda-a)h(a)=h(a)(\lambda-a).
$$

(1) If $f$ has no zero in $\sigma(a)$, then $1/f$ is holomorphic near $\sigma(a)$, and $f\cdot(1/f)=1$ gives $f(a)(1/f)(a)=1$. If $f(\lambda)=0$ for some
$\lambda\in\sigma(a)$, and if $f(a)$ were invertible, the formula above would show that $\lambda-a$ has a left inverse and a right inverse. But
$\lambda-a$ is not invertible.

(2) We have $\mu\in\sigma(f(a))$ if and only if $\mu-f(a)=(\mu-f)(a)$ is not invertible. By (1) this means that $\mu-f$ has a zero in $\sigma(a)$.

(3) If $Tx=\lambda x$, then $\lambda\in\sigma(T)$, and the formula above gives $(f(\lambda)-f(T))x=h(T)(\lambda-T)x=0$. If there are unit vectors $x_n$ with
$(\lambda-T)x_n\to0$, then $(f(\lambda)-f(T))x_n=h(T)(\lambda-T)x_n\to0$. If the range of $\lambda-T$ is not dense, then the range of
$f(\lambda)-f(T)=(\lambda-T)h(T)$ is not dense, because it is contained in the former. This proves the inclusions.

Now let $f$ not be constant on any component of $U$ that meets $\sigma(T)$, and let $\mu\in\mathbb{C}$. By {prf:ref}`thm-identity-theorem` the zeros of $\mu-f$ in
these components do not accumulate at a point of $\sigma(T)$. So the compact set $\sigma(T)$ contains only finitely many of them, and each has a
finite order. Let $\lambda_1,\dots,\lambda_k$ be these zeros, repeated according to their orders. Then
$\mu-f(z)=g(z)\prod_{i=1}^k(\lambda_i-z)$ with a function $g\in\mathcal{O}(U)$ that has no zero in $\sigma(T)$, and

$$
\mu-f(T)=g(T)\prod_{i=1}^k(\lambda_i-T),
$$

where $g(T)$ is invertible by (1). If all operators $\lambda_i-T$ are injective, then so is $\mu-f(T)$. The same holds for operators that are
bounded below, and for operators with dense range. So if $\mu$ belongs to $\sigma_p(f(T))$, then some $\lambda_i$ belongs to $\sigma_p(T)$, and
$f(\lambda_i)=\mu$. With {prf:ref}`prop-decomposition-of-the-spectrum`(2) the same follows for the approximate point spectrum, and it also
follows for the compression spectrum.
:::

:::{prf:theorem} Composition
:label: thm-holomorphic-calculus-composition

Let $f$ be holomorphic on an open set $U\supseteq\sigma(a)$, and let $g$ be holomorphic on an open set $W\supseteq f(\sigma(a))$. Then $g\circ f$ is
holomorphic on the open set $f^{-1}(W)\supseteq\sigma(a)$, and $(g\circ f)(a)=g(f(a))$.
:::

:::{prf:proof}
Let $K=f(\sigma(a))=\sigma(f(a))$. The map $\Phi\colon\mathcal{O}(K)\to A$, $\Phi(g)=(g\circ f)(a)$, is a homomorphism with $\Phi(1)=1$ and $\Phi(z)=f(a)$. If
$g_k\to g$ uniformly on compact subsets of $W$, then $g_k\circ f\to g\circ f$ uniformly on compact subsets of $f^{-1}(W)$, so
$\Phi(g_k)\to\Phi(g)$. By {prf:ref}`thm-holomorphic-calculus-uniqueness`, $\Phi(g)=g(f(a))$.
:::

:::{prf:proposition} Power series
:label: prop-holomorphic-calculus-power-series

Let $f(z)=\sum_{k\geq0}c_k(z-c)^k$ for $|z-c|<R$, and let $\sigma(a)\subseteq B(c,R)$. Then

$$
f(a)=\sum_{k=0}^\infty c_k(a-c)^k,
$$

and the series converges absolutely. In particular $f(a)$ is the exponential $\exp(a)$ of {prf:ref}`def-banach-exponential` for
$f(z)=e^z$.
:::

:::{prf:proof}
The partial sums converge to $f$ uniformly on compact subsets of $B(c,R)$. So the formula follows from
{prf:ref}`thm-holomorphic-functional-calculus`. The spectral radius $s$ of $a-c$ is the maximum of $|\lambda-c|$ for $\lambda\in\sigma(a)$, so $s<R$. We
choose $t$ with $s<t<R$. By {prf:ref}`prop-spectral-radius`, $\|(a-c)^k\|\leq t^k$ for all large $k$, and $\sum_k|c_k|t^k<\infty$.
:::

:::{prf:proposition} Commuting elements, homomorphisms, and adjoints
:label: prop-holomorphic-calculus-homomorphisms

Let $f$ be holomorphic on an open set $U\supseteq\sigma(a)$.

1. If $b\in A$ and $ba=ab$, then $b\,f(a)=f(a)\,b$. If $\varphi\colon A\to B$ is a bounded homomorphism into a complex Banach algebra $B$ with unit and
   $\varphi(1)=1\neq0$, then $\varphi(f(a))=f(\varphi(a))$.
1. Let $T\in B(X)$, let $f$ be holomorphic near $\sigma(T)$, and let $T'\in B(X^*)$ be the adjoint of $T$. Then $f(T')=f(T)'$.
1. Let $A$ be a C*-algebra, and let $f^*(z)=\overline{f(\overline z)}$ for $\overline z\in U$. Then $f(a)^*=f^*(a^*)$.
1. Let $A$ be a C*-algebra, and let $a$ be normal. Then $f(a)$ is the element that the continuous functional calculus of
   {prf:ref}`cor-functional-calculus` assigns to the restriction of $f$ to $\sigma(a)$.
:::

:::{prf:proof}
(1) If $b$ commutes with $a$, then it commutes with $R_a(\lambda)$ for all $\lambda\in\rho(a)$, and hence with the integral. For the second claim let
$\Phi(f)=\varphi(f(a))$ for $f\in\mathcal{O}(\sigma(a))$. This map has the properties in {prf:ref}`thm-holomorphic-calculus-uniqueness` for the
element $\varphi(a)$.

(2) The operators $f(T)$ with $f\in\mathcal{O}(\sigma(T))$ commute with each other. So $\Phi(f)=f(T)'$ defines a homomorphism of $\mathcal{O}(\sigma(T))$ into
$B(X^*)$, although $S\mapsto S'$ reverses products. It is unital and continuous, and $\Phi(z)=T'$. We apply
{prf:ref}`thm-holomorphic-calculus-uniqueness` again.

(3) Let $K=\{\overline\lambda:\lambda\in\sigma(a)\}$ and $\Phi(g)=(g^*(a))^*$ for $g\in\mathcal{O}(K)$. The maps $g\mapsto g^*$ and
$b\mapsto b^*$ are conjugate linear, so $\Phi$ is linear. It is multiplicative, because the elements $g^*(a)$ commute with each other. It is unital and
continuous, and $\Phi(z)=a^*$. So $\Phi(g)=g(a^*)$ for all $g\in\mathcal{O}(K)$. For $g=f^*$ this is the claim.

(4) The map that takes $f\in\mathcal{O}(\sigma(a))$ to the element that the continuous functional calculus assigns to $f|_{\sigma(a)}$ is a unital
homomorphism, it maps $z$ to $a$, and it is continuous for uniform convergence on $\sigma(a)$.
:::

For $z\in\mathbb{C}\setminus(-\infty,0]$ let $\operatorname{Log}z$ be the *principal logarithm* of $z$, the only number $w$ with $e^w=z$ and
$|\operatorname{Im}w|<\pi$. The function $\operatorname{Log}$ is continuous. It is holomorphic, because
$(\operatorname{Log}z-\operatorname{Log}z_0)/(z-z_0)$ is the inverse of the difference quotient of the exponential function at the point
$\operatorname{Log}z_0$, and so it tends to $1/z_0$ as $z\to z_0$.

:::{prf:corollary} Logarithms and roots
:label: cor-holomorphic-logarithms

1. Let $0$ lie in the unbounded component of $\mathbb{C}\setminus\sigma(a)$. Then there is $b\in A$ with $\exp(b)=a$ that commutes with every
   element that commutes with $a$. So for every $n\geq1$ the element $c=\exp(b/n)$ satisfies $c^n=a$.
1. Let $\sigma(a)\cap(-\infty,0]=\emptyset$, and let $\operatorname{Log}$ be the principal logarithm on $\mathbb{C}\setminus(-\infty,0]$, that is,
   $e^{\operatorname{Log}z}=z$ and $|\operatorname{Im}\operatorname{Log}z|<\pi$. Then $b=\operatorname{Log}(a)$ is the only element of $A$ with $\exp(b)=a$ and
   $\sigma(b)\subseteq\{z:|\operatorname{Im}z|<\pi\}$. If $\sigma(a)\subseteq(0,\infty)$, then for every $n\geq1$ there is exactly one $c\in A$ with $c^n=a$ and
   $\sigma(c)\subseteq(0,\infty)$.
:::

:::{prf:proof}
(1) Let $W$ be the unbounded component of $\mathbb{C}\setminus\sigma(a)$. It is open and connected, so there are points $0=p_0,p_1,\dots,p_m$ with
$m\geq1$ and $|p_m|>\|a\|$ such that all segments $[p_{j-1},p_j]$ are contained in $W$. The ray $\{tp_m:t\geq1\}$ is disjoint from $\sigma(a)$ too. Let
$U$ be the complement of the union of these segments and of this ray. For $p\neq q$ and $z\neq q$ the number $(z-p)/(z-q)$ lies in $(-\infty,0]$ if and only if
$z$ lies on the segment $[p,q]$. The number $1-z/p_m$ lies in $(-\infty,0]$ if and only if $z$ lies on the ray. We may assume that $p_{j-1}\neq p_j$ for all $j$. So with
a number $\kappa$ such that $e^\kappa=-p_m$ the function

$$
\ell(z)=\sum_{j=1}^m\operatorname{Log}\frac{z-p_{j-1}}{z-p_j}+\operatorname{Log}\Bigl(1-\frac z{p_m}\Bigr)+\kappa
$$

is holomorphic on $U$, and

$$
e^{\ell(z)}=\frac{z-p_0}{z-p_m}\Bigl(1-\frac z{p_m}\Bigr)(-p_m)=z.
$$

Let $b=\ell(a)$. By {prf:ref}`thm-holomorphic-calculus-composition` and {prf:ref}`prop-holomorphic-calculus-power-series` we have $\exp(b)=a$. By
{prf:ref}`prop-holomorphic-calculus-homomorphisms`(1), $b$ commutes with every element that commutes with $a$. Finally
$\exp(b/n)^n=\exp(b)$ ({prf:ref}`thm-exponential-sum`).

(2) As in (1) we get $\exp(b)=a$ for $b=\operatorname{Log}(a)$, and $\sigma(b)=\operatorname{Log}(\sigma(a))$ lies in the strip. Let $b'$ be another element with these properties. Since
$\operatorname{Log}(e^z)=z$ for $z$ in the strip, {prf:ref}`thm-holomorphic-calculus-composition` gives
$b'=\operatorname{Log}(\exp(b'))=\operatorname{Log}(a)=b$.

Let $\sigma(a)\subseteq(0,\infty)$. Then $\sigma(b)\subseteq\mathbb{R}$, and $c=\exp(b/n)$ satisfies $c^n=a$ and
$\sigma(c)=\{e^{t/n}:t\in\sigma(b)\}\subseteq(0,\infty)$. Let $c'$ be another element with these properties, and let $d=\operatorname{Log}(c')$. Then $\sigma(nd)\subseteq\mathbb{R}$ and
$\exp(nd)=\exp(d)^n=a$. So $nd=b$, and $c'=\exp(d)=c$.
:::

(sec-hfc-decomposition)=
## Decomposition along the spectrum

:::{prf:theorem} Riesz idempotents
:label: thm-riesz-idempotents

For a subset $K$ of $\sigma(a)$ that is open and closed in $\sigma(a)$ let $e_K=1_K(a)$, with the germ $1_K\in\mathcal{O}(\sigma(a))$ of
{prf:ref}`def-holomorphic-germs`.

1. The element $e_K$ is idempotent, and it commutes with every element of $A$ that commutes with $a$. We have $e_{\sigma(a)}=1$,
   $e_{K\cap L}=e_Ke_L$, and $e_{K\cup L}=e_K+e_L-e_Ke_L$ for all such sets $K$ and $L$.
1. We have $e_K=0$ if and only if $K=\emptyset$. If $e_K=e_L$, then $K=L$.
1. For all large $n$ we have $e_K=\frac1{2\pi i}\int_{\Gamma_n(K)}R_a(\lambda)\,d\lambda$. If $K=\sigma(a)\cap B(c,r)$ and no point of $\sigma(a)$ has the
   distance $r$ from $c$, then $e_K=\frac1{2\pi i}\oint_{|\lambda-c|=r}R_a(\lambda)\,d\lambda$.
1. Let $K\neq\emptyset$. Then $e_KAe_K$ is a Banach algebra with unit $e_K$, and the spectrum of $ae_K$ in this algebra is $K$.
:::

:::{prf:proof}
(1) The rules hold for the germs $1_K$, and $f\mapsto f(a)$ is a unital homomorphism. The claim on commuting elements is
{prf:ref}`prop-holomorphic-calculus-homomorphisms`(1).

(2) By {prf:ref}`thm-holomorphic-spectral-mapping` the spectrum of $e_K$ is the set of the values of $1_K$ on $\sigma(a)$. So it contains $1$ if
$K\neq\emptyset$, and then $e_K\neq0$. If $e_K=e_L$, then $e_{K\setminus L}=e_K(1-e_L)=e_K-e_K^2=0$, so $K\subseteq L$. In the same way $L\subseteq K$.

(3) Let $L=\sigma(a)\setminus K$. For large $n$ no side belongs both to a dyadic square of order $n$ that meets $K$ and to one that meets $L$. Then $\Gamma_n(\sigma(a))$
consists of the sides of $\Gamma_n(K)$ and of those of $\Gamma_n(L)$. For large $n$ we also have $1_K=1$ on $S_n(K)$ and $1_K=0$ on $S_n(L)$. So the integral that defines $1_K(a)$ is the
integral of $R_a$ over $\Gamma_n(K)$. The second claim is {prf:ref}`prop-holomorphic-calculus-contours`(2) for the constant function $1$.

(4) The set $eAe=\{x\in A:ex=xe=x\}$ for $e=e_K$ is a closed subalgebra with unit $e$. Let $\lambda\in\mathbb{C}\setminus K$. There are disjoint open sets
$U_1\supseteq K$ and $U_2\supseteq\sigma(a)\setminus K$ with $\lambda\notin U_1$. Let $h$ be the function that is $1/(\lambda-z)$ on $U_1$ and $0$ on $U_2$. Then $h\cdot1_K=h$ and $h\cdot(\lambda-z)=1_K$. So $h(a)\in eAe$, and
$h(a)$ is the inverse of $\lambda e-ae$ in $eAe$. Hence the spectrum of $ae$ in $eAe$ is contained in $K$.

Conversely, suppose that $\lambda\in K$ and that $\lambda e-ae$ has an inverse $x$ in $eAe$. Let $e'=1-e=e_{\sigma(a)\setminus K}$. If $e'\neq0$, then by what we have proved $\lambda e'-ae'$ has an inverse
$x'$ in $e'Ae'$; if $e'=0$, we put $x'=0$. Then $x+x'$ is an inverse of $\lambda-a$ in $A$, because
$\lambda-a=(\lambda e-ae)+(\lambda e'-ae')$ and $ee'=e'e=0$. This contradicts $\lambda\in\sigma(a)$.
:::

:::{prf:theorem} Decomposition along the spectrum
:label: thm-decomposition-along-the-spectrum

Let $T\in B(X)$, and let $\sigma(T)$ be the union of two disjoint non-empty closed sets $K_1$ and $K_2$. Let $P_j=e_{K_j}$ and $X_j=P_jX$.

1. The space $X$ is the direct sum of the closed subspaces $X_1$ and $X_2$, and every operator in $B(X)$ that commutes with $T$ maps $X_1$ into $X_1$ and $X_2$
   into $X_2$.
1. We have $\sigma(T|_{X_j})=K_j$, and $f(T)|_{X_j}=f(T|_{X_j})$ for every function $f$ that is holomorphic near $\sigma(T)$.
1. Let $X$ be the direct sum of closed subspaces $Y_1$ and $Y_2$ with $TY_j\subseteq Y_j$ and $\sigma(T|_{Y_j})\subseteq K_j$ for $j=1,2$. Then $Y_1=X_1$ and $Y_2=X_2$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-riesz-idempotents`(1) the operators $P_1$ and $P_2=I-P_1$ are idempotent, and they commute with every operator that commutes with $T$.

Before we prove (2) and (3), let $P\in B(X)$ be an idempotent with $PT=TP$ and $Y=PX\neq0$. The commutant $B=\{S\in B(X):SP=PS\}$ is a closed
subalgebra of $B(X)$ that contains $I$ and $T$, and $\sigma_B(T)=\sigma(T)$ by {prf:ref}`prop-spectrum-commutant`(1). The map
$S\mapsto S|_Y$ is a bounded unital homomorphism $B\to B(Y)$. We apply {prf:ref}`prop-holomorphic-calculus-homomorphisms`(1) to it and to the inclusion
$B\subseteq B(X)$, and we get $f(T)|_Y=f(T|_Y)$ for every $f\in\mathcal{O}(\sigma(T))$.

(2) The second claim is the formula just proved for $P=P_j$. The map $S\mapsto S|_{X_j}$ is an isomorphism of $P_jB(X)P_j$ onto $B(X_j)$, and it maps
$TP_j$ to $T|_{X_j}$. So the first claim follows from {prf:ref}`thm-riesz-idempotents`(4).

(3) If $Y_1=0$, then $\sigma(T)=\sigma(T|_{Y_2})\subseteq K_2$, which is impossible. So $Y_1\neq0$, and in the same way $Y_2\neq0$. Let $P$ be the projection of $X$ onto $Y_1$ with kernel
$Y_2$. It is bounded ({prf:ref}`prop-complemented-projections`), and it commutes with $T$. We apply the formula proved above to $f=1_{K_1}$. Since $f=1$ near
$\sigma(T|_{Y_1})$ and $f=0$ near $\sigma(T|_{Y_2})$, we get $P_1|_{Y_1}=I$ and $P_1|_{Y_2}=0$. So $P_1=P$.
:::

:::{prf:proposition} Isolated points of the spectrum
:label: prop-isolated-spectral-points

Let $T\in B(X)$, let $\lambda_0$ be an isolated point of $\sigma(T)$, and let $P=e_{\{\lambda_0\}}$. Let $\delta$ be the distance from $\lambda_0$ to the rest of
$\sigma(T)$, or $\delta=\infty$ if $\sigma(T)=\{\lambda_0\}$. Let $S=s(T)$, where $s(z)=0$ near $\lambda_0$ and $s(z)=1/(z-\lambda_0)$ near the rest of
$\sigma(T)$.

1. The operator $(T-\lambda_0)P$ has the spectral radius $0$, and for $0<|\lambda-\lambda_0|<\delta$
   $$
   R_T(\lambda)=\sum_{k=0}^\infty\frac{(T-\lambda_0)^kP}{(\lambda-\lambda_0)^{k+1}}-\sum_{k=0}^\infty(\lambda-\lambda_0)^kS^{k+1}.
   $$
1. For $m\geq1$ the following are equivalent: $(T-\lambda_0)^mP=0$; $PX=\ker(T-\lambda_0)^m$; the function $\lambda\mapsto(\lambda-\lambda_0)^mR_T(\lambda)$ is bounded near
   $\lambda_0$. If this holds for some $m$, then $\lambda_0$ is a *pole* of the resolvent, and the least such $m$ is its *order*. In this case
   $\lambda_0$ is an eigenvalue of $T$, and $(I-P)X=(T-\lambda_0)^mX$.
1. If $PX$ has finite dimension $d$, then $\lambda_0$ is a pole of order at most $d$, and $PX=\ker(T-\lambda_0)^d$.
1. If $T$ is compact and $0\neq\lambda\in\sigma(T)$, then $\lambda$ is an isolated point of $\sigma(T)$, and the range of $e_{\{\lambda\}}$ has finite dimension.
:::

:::{prf:proof}
(1) We write $N=(T-\lambda_0)P$. It is $f(T)$ for the function $f$ that is $z-\lambda_0$ near $\lambda_0$ and $0$ near the rest of $\sigma(T)$. So
$\sigma(N)=\{0\}$, and $\|N^k\|^{1/k}\to0$ by {prf:ref}`prop-spectral-radius`. Hence the first series converges absolutely for all $\lambda\neq\lambda_0$. The spectral radius of $S$ is the
maximum of $|s|$ on $\sigma(T)$, which is at most $1/\delta$. So the second series converges for $|\lambda-\lambda_0|<\delta$. We multiply both series by
$\lambda-T=(\lambda-\lambda_0)-(T-\lambda_0)$. The first one gives

$$
\sum_{k=0}^\infty\frac{(T-\lambda_0)^kP}{(\lambda-\lambda_0)^k}-\sum_{k=0}^\infty\frac{(T-\lambda_0)^{k+1}P}{(\lambda-\lambda_0)^{k+1}}=P.
$$

We have $(T-\lambda_0)S=I-P$ and $S(I-P)=S$ by the functional calculus. So $(T-\lambda_0)S^{k+1}=S^k$ for $k\geq1$, and the second series with its sign gives

$$
-\sum_{k=0}^\infty(\lambda-\lambda_0)^{k+1}S^{k+1}+(I-P)+\sum_{k=1}^\infty(\lambda-\lambda_0)^kS^k=I-P.
$$

The sum of the two results is $I$. All operators commute, so the claim follows.

(2) The number $\lambda_0$ does not belong to the spectrum of the restriction of $T$ to $(I-P)X$ ({prf:ref}`thm-decomposition-along-the-spectrum`; if $P=I$, this space is $0$). So
$(T-\lambda_0)^m$ maps $(I-P)X$ bijectively onto itself. Let $(T-\lambda_0)^mP=0$. If $x\in\ker(T-\lambda_0)^m$, then $(I-P)x$ lies in the kernel too, because $P$ commutes with $T$, so $(I-P)x=0$. Hence
$PX=\ker(T-\lambda_0)^m$. The range of $(T-\lambda_0)^m$ is the range of its restriction to $(I-P)X$, which is $(I-P)X$. If $PX=\ker(T-\lambda_0)^m$, then clearly $(T-\lambda_0)^mP=0$. In this case the first series
in (1) has only $m$ terms, so $(\lambda-\lambda_0)^mR_T(\lambda)$ is bounded near $\lambda_0$. Conversely, let the norm of this function be at most $C$ for
$0<|\lambda-\lambda_0|\leq r_0$, where $r_0<\delta$. For $0<r\leq r_0$ {prf:ref}`prop-holomorphic-calculus-contours`(2) for the function
$(z-\lambda_0)^m$ gives

$$
\|(T-\lambda_0)^mP\|=\Bigl\|\frac1{2\pi i}\oint_{|\lambda-\lambda_0|=r}(\lambda-\lambda_0)^mR_T(\lambda)\,d\lambda\Bigr\|\leq rC.
$$

So $(T-\lambda_0)^mP=0$. If $m$ is the least number with this property, then $(T-\lambda_0)^{m-1}P\neq0$, also for $m=1$, because $P\neq0$. The non-zero vectors in the range of this operator are eigenvectors for $\lambda_0$.

(3) The restriction of $T-\lambda_0$ to $PX$ has the spectrum $\{0\}$. So it is nilpotent, and its $d$-th power is $0$.

(4) By {prf:ref}`thm-compact-operator-spectrum` the point $\lambda$ is isolated if $X$ is infinite-dimensional, and this is clear if $X$ has finite dimension. The space $Y=e_{\{\lambda\}}X$ is closed
and invariant, and $\sigma(T|_Y)=\{\lambda\}$ does not contain $0$. So $T|_Y$ is compact and invertible. Hence the identity of $Y$ is compact, and $Y$ has finite dimension
({prf:ref}`thm-riesz-compact-ball`).
:::

:::{prf:example} Functions of matrices
:label: ex-holomorphic-calculus-matrices

Let $X\neq0$ have finite dimension, let $T\in B(X)$, and let $\lambda_1,\dots,\lambda_k$ be the different eigenvalues of $T$. Let $P_i=e_{\{\lambda_i\}}$ and
$N_i=(T-\lambda_i)P_i$, and let $m_i$ be the least number with $N_i^{m_i}=0$. For every function $f$ that is holomorphic near the eigenvalues we have

$$
f(T)=\sum_{i=1}^k\sum_{j=0}^{m_i-1}\frac{f^{(j)}(\lambda_i)}{j!}\,(T-\lambda_i)^jP_i .
$$

Indeed $X$ is the direct sum of the spaces $P_iX$, and $P_iX=\ker(T-\lambda_i)^{m_i}$ is the generalised eigenspace for $\lambda_i$. The restriction $T_i$ of $T$ to $P_iX$ has the spectrum $\{\lambda_i\}$, and $f$ is the
sum of its Taylor series near $\lambda_i$. So $f(T)|_{P_iX}=f(T_i)=\sum_j\frac{f^{(j)}(\lambda_i)}{j!}(T_i-\lambda_i)^j$ by {prf:ref}`prop-holomorphic-calculus-power-series`.
In particular $f(T)$ depends only on the numbers $f^{(j)}(\lambda_i)$ with $j<m_i$. Hence $f(T)=p(T)$ for every polynomial $p$ with the same numbers.

For a Jordan block this gives

$$
T=\begin{pmatrix}\lambda&1&0\\0&\lambda&1\\0&0&\lambda\end{pmatrix},\qquad
f(T)=\begin{pmatrix}f(\lambda)&f'(\lambda)&\tfrac12f''(\lambda)\\0&f(\lambda)&f'(\lambda)\\0&0&f(\lambda)\end{pmatrix}.
$$

If $T$ is diagonalisable, then all $m_i$ are $1$, and $f(T)=\sum_if(\lambda_i)P_i$ with
$P_i=\prod_{j\neq i}(T-\lambda_j)/(\lambda_i-\lambda_j)$.
:::

% history

Riesz and Sz.-Nagy write that the functional calculus based on the integral of the resolvent was
proposed by F. Riesz in his book of 1913 {cite:p}`Riesz1913` and was elaborated in full generality
by Dunford. They ascribe the spectral mapping theorem to Dunford, and they give the rule for
composite functions (Section 151 of {cite}`RieszNagy1990`). According to Hille and Phillips the
integral is also basic in Fantappiè's theory of analytic functionals, in the work of Gelfand and
Lorch on commutative Banach algebras, and in the work of Dunford and A. E. Taylor on spectral
theory. They treat the mapping theorem for the parts of the spectrum as new, and they split the
resolvent in an annulus into two parts, a theorem that they say was suggested by results of Nagumo
(Sections 5.2, 5.9, and 5.12 of {cite}`HillePhillips1957`).

Lorch studied the projections given by the integral of the resolvent over a closed curve in a
paper of 1942, and he proved that the map from the spectral sets to the projections is a
homomorphism. He notes that for finite matrices these projections were introduced by Frobenius in
1879 (p. 238 and Theorem 9 of {cite}`Lorch1942`).

The textbooks define $f(a)$ by curves with winding number $1$ around the points of the spectrum,
and they use the general form of Cauchy's theorem (Section 6.4 of {cite}`Davidson2025`). Rudin and
Conway also use Runge's theorem (Chapter 10 of {cite}`Rudin1991`; Section VII.4 of
{cite}`Conway1990`). This page uses the sides of small squares, so that Cauchy's theorem for
rectangles is sufficient, and it proves the uniqueness theorem with Riemann sums. No source was
read for {prf:ref}`def-dyadic-contour`, {prf:ref}`lem-dyadic-contour`, and
{prf:ref}`prop-holomorphic-calculus-contours`, which were written for this page. Conway treats the
isolated points of the spectrum (Section VII.6 of {cite}`Conway1990`). In his book the agreement
with the continuous functional calculus is part of the theorem on normal elements (Section VIII.2
of {cite}`Conway1990`).

% formalisation-note

The holomorphic functional calculus is formalised in Tau Ceti, by the Tau Ceti contributors, in the folder
`HolomorphicFunctionalCalculus` of `TauCeti/Analysis/Normed/Algebra`, for a complex Banach algebra and for germs of holomorphic functions at the
spectrum. The contours there are cycles with winding number $1$ around the points of the spectrum, for instance circles around the whole spectrum. The files `Basic.lean`, `Unique.lean`,
`PowerSeries.lean`, `Spectrum.lean`, and `Composition.lean` contain the homomorphism, its uniqueness, also proved with Riemann sums, power
series, the spectral mapping theorem, and compositions. The file `Riesz.lean` contains the idempotents of {prf:ref}`thm-riesz-idempotents` and the
decomposition of a Banach space. For compact operators see `TauCeti/Analysis/Normed/Operator/Compact/SpectralProjection.lean`. The value of a polynomial at a Jordan block is in
`TauCeti/LinearAlgebra/Matrix/JordanBlock/Polynomial.lean`. Mathlib has the logarithm of a strictly positive element of a $C^*$-algebra, by means of the
continuous functional calculus, in the file `ExpLog/Basic.lean` of the folder
`ContinuousFunctionalCalculus` of `Mathlib/Analysis/SpecialFunctions`. The mapping theorem for the
parts of the spectrum, the rules for adjoints, the agreement with the continuous functional calculus, the logarithm for a spectrum that does not separate
$0$ from infinity, the expansion of the resolvent at an isolated point of the spectrum, and the formula of {prf:ref}`ex-holomorphic-calculus-matrices` for functions other than polynomials were not found in Mathlib or in Tau Ceti.
