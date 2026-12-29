(sec-kolmogorov-skew-products-over-toral-automorphisms)=
# Kolmogorov skew products over hyperbolic toral automorphisms

A skew product over a hyperbolic automorphism of a torus moves a first coordinate by the automorphism and lets a second coordinate follow a
flow for a time that depends on the first one. For example, let a point $x=(x_1,x_2)$ of the two-dimensional torus move under the cat map
$(x_1,x_2)\mapsto(2x_1+x_2,\,x_1+x_2)$, and at every step let a point $w$ of the circle $\mathbb{R}/\mathbb{Z}$ move to
$w+c+\varepsilon\cos2\pi x_1$. If $\varepsilon=0$, the second coordinate is a rotation that does not depend on the first one, and it is
predictable for all times. If $\varepsilon\neq0$, the two motions cannot be separated any more, and the map of the three-dimensional torus
is a K-automorphism: every partition into finitely many sets, except for the trivial ones, has positive entropy. The reason is geometric. If
one goes around a rectangle in the torus whose sides have the contracting and the expanding directions of the automorphism, and moves the
second coordinate along in the way that is adapted to the dynamics, then in general the second coordinate does not return to its initial
value.

This page contains, as its main results, the theorem that such a skew product with an ergodic flow in the fibre is a K-automorphism as soon
as the time that is gained around one rectangle is not zero ({prf:ref}`thm-kolmogorov-skew-products-with-flow-fibres`), which for smooth
functions means that the function is not cohomologous to a constant by a continuous function
({prf:ref}`cor-kolmogorov-skew-products-and-cohomology`); the theorem that the special flow over a hyperbolic automorphism of the
two-dimensional torus under a positive smooth function with this property has time maps that are isomorphic to Bernoulli shifts
({prf:ref}`thm-special-flow-over-a-toral-automorphism-is-bernoulli`), which rests on a cited theorem on equilibrium measures of flows
({prf:ref}`thm-equilibrium-measures-of-flows-on-three-manifolds`); the Kakutani equivalence of the skew product, for the suspension flow of
a diffeomorphism $T$ in the fibre, with the product of $T$ and a Bernoulli shift
({prf:ref}`thm-skew-products-and-products-with-a-bernoulli-shift`); and the construction, for every tree of unbounded height, of two
real-analytic diffeomorphisms of $\mathbb{T}^5$ that are K-automorphisms of the same entropy, and that are isomorphic if and only if the
tree has an infinite branch ({prf:ref}`cor-analytic-kolmogorov-diffeomorphisms-of-a-tree`).

It also contains the definition of these skew products ({prf:ref}`def-skew-product-with-a-flow-in-the-fibres`); the bounded speed of flows
on tori ({prf:ref}`lem-flows-of-fields-have-bounded-speed`); the maps along the stable and the unstable directions
({prf:ref}`lem-stable-and-unstable-maps-of-a-skew-product`); the values of the characters on these directions
({prf:ref}`lem-characters-on-stable-and-unstable-subspaces`); the time in the fibre around a rectangle and its Fourier coefficients
({prf:ref}`lem-fibre-time-around-a-rectangle`); its relation to cohomology ({prf:ref}`prop-fibre-times-and-cohomology`); the invariance of
the sets of entropy zero under maps that take almost every point to a point whose orbit approaches its own
({prf:ref}`lem-asymptotic-maps-and-the-pinsker-sigma-algebra`); real-analytic skew products on tori and their lifts
({prf:ref}`prop-real-analytic-skew-products-over-toral-automorphisms`); and examples
({prf:ref}`ex-kolmogorov-skew-products-over-the-cat-map`).

**Conventions.** Here $\mathbb{N}=\{0,1,2,\dots\}$, $\pi$ denotes the projection $\mathbb{R}^k\to\mathbb{T}^k$ for every $k\geq1$, and
$\lambda$ is the Haar probability measure on each of the tori $\mathbb{T}^k$. The norm $\|\cdot\|$ on $\mathbb{R}^k$ and on $\mathbb{C}^k$
is the maximum norm, $\|u\|$ for $u\in\mathbb{T}^k$ is the distance of $u$ and $0$, and $e_n$ and $\widehat f(n)$ are the characters and the
Fourier coefficients, as on [](#sec-toral-endomorphisms). For $x\in\mathbb{T}^k$ and $u\in\mathbb{R}^k$ we write $x+u$ for $x+\pi(u)$ and
$e_n(u)$ for $e_n(\pi(u))=e^{2\pi i\langle n,u\rangle}$. For $x\in\mathbb{T}^k$ the number $\cos2\pi x_j$ is the real part of $e_n(x)$ for
the $j$th unit vector $n$. The toral automorphism of a matrix $A$ is $T_A$, and $A^{\mathsf T}$ is the transposed matrix. Smooth means of
class $C^\infty$. A function $\varphi\colon\mathbb{T}^k\to\mathbb{R}$ is *cohomologous to a constant by a continuous function* for $T_A$ if
there are a number $c\in\mathbb{R}$ and a continuous function $h\colon\mathbb{T}^k\to\mathbb{R}$ with $\varphi=c+h\circ T_A-h$. Isomorphic,
for maps and for flows, means isomorphic modulo null sets, and two sets or two functions are equal almost everywhere if they differ on a
null set only. The logarithm is the natural one.

(sec-stable-and-unstable-maps-of-skew-products)=
## Skew products and their stable and unstable maps

:::{prf:definition} Skew product with a flow in the fibre
:label: def-skew-product-with-a-flow-in-the-fibres

1. Let $Z$ be a compact metric space with the metric $\varrho_Z$. A continuous flow $\psi$ of $\mathbb{R}$ on $Z$ has *bounded speed* if
   there is a number $c\geq0$ with $\varrho_Z(\psi_t(z),z)\leq c\,|t|$ for all $t\in\mathbb{R}$ and $z\in Z$.
1. Let $d\geq2$, and let $A\in M_d(\mathbb{Z})$ be a hyperbolic matrix with $\det A=1$ or $\det A=-1$. The *stable subspace* $E^s$ and the
   *unstable subspace* $E^u$ of $A$ are the subspaces $S$ and $U$ of {prf:ref}`lem-splitting-by-the-eigenvalues` for $M=A$. So
   $\mathbb{R}^d=E^s\oplus E^u$, $AE^s=E^s$, $AE^u=E^u$, the eigenvalues of $A$ on $E^s$ have absolute values less than $1$, and those on
   $E^u$ have absolute values greater than $1$. By {prf:ref}`lem-growth-of-powers`, for the restrictions of $A$ to $E^s$ and of $A^{-1}$ to
   $E^u$, there are constants $C\geq1$ and $0<\theta<1$ with

   $$
     \|A^ku\|\leq C\theta^k\|u\|,\qquad\|A^{-k}v\|\leq C\theta^k\|v\|\qquad(k\in\mathbb{N},\ u\in E^s,\ v\in E^u).
   $$ (eq-contraction-on-stable-and-unstable-subspaces)
1. Let $A$ be as in (2), let $\varphi\colon\mathbb{T}^d\to\mathbb{R}$ be a Lipschitz function, and let $\psi$ be a continuous flow of
   bounded speed on a compact metric space $Z$ that preserves a Borel probability measure $\kappa$. The *skew product over $T_A$ by
   $\varphi$ with the flow $\psi$ in the fibre* is the map

   $$
     P\colon\mathbb{T}^d\times Z\to\mathbb{T}^d\times Z,\qquad P(x,z)=\bigl(T_A(x),\,\psi_{\varphi(x)}(z)\bigr),
   $$

   with the measure $\lambda\otimes\kappa$ on $\mathbb{T}^d\times Z$ and with the metric
   $\varrho\bigl((x,z),(x',z')\bigr)=\max\bigl(\|x-x'\|,\varrho_Z(z,z')\bigr)$. It is a skew product in the sense of
   {prf:ref}`def-skew-product-by-a-cocycle`(4).
:::

The two subspaces are determined by $A$. If $A^ky\to0$ for $k\to\infty$ and $y=u+v$ with $u\in E^s$ and $v\in E^u$, then $A^kv\to0$ and
$\|v\|\leq C\theta^k\|A^kv\|$ for all $k$, so that $v=0$. Hence $E^s$ consists of the $y$ with $A^ky\to0$, and in the same way $E^u$
consists of the $y$ with $A^{-k}y\to0$. Neither of them is $\{0\}$, because the product of the absolute values of the eigenvalues of $A$ is
$1$ and none of these values is $1$.

The space $\mathbb{T}^d\times Z$ is a compact metric space, and its Borel sets are the sets of the product $\sigma$-algebra. The map $P$ is
a homeomorphism with the inverse $(x,z)\mapsto(T_A^{-1}x,\psi_{-\varphi(T_A^{-1}x)}(z))$. It preserves $\lambda\otimes\kappa$ by
{prf:ref}`prop-skew-product-preserves-the-measure`(4). If $Z$ has one point, then $P$ is $T_A$. Every function of class $C^1$ on
$\mathbb{T}^d$ is Lipschitz. The flow of a smooth vector field on a compact smooth manifold that is embedded in a Euclidean space has
bounded speed for the Euclidean metric, because the lengths of the vectors of the field are bounded. For tori the next lemma gives an
explicit constant.

:::{prf:lemma} Flows on tori have bounded speed
:label: lem-flows-of-fields-have-bounded-speed

Let $k\geq1$.

1. Let $V\in C^\infty(\mathbb{T}^k;\mathbb{R}^k)$. The flow $(t,u)\mapsto e^{tV}(u)$ of $V$ is a continuous flow of bounded speed on
   $\mathbb{T}^k$, with the metric $\|u-u'\|$. More precisely, $\|e^{tV}(u)-u\|\leq c\,|t|$ for all $t\in\mathbb{R}$ and $u\in\mathbb{T}^k$,
   where $c$ is the maximum of the numbers $\|V(u')\|$ with $u'\in\mathbb{T}^k$.
1. For $a\in\mathbb{R}^k$ the translations $u\mapsto u+ta$ of $\mathbb{T}^k$ with $t\in\mathbb{R}$ form a continuous flow of bounded speed.
1. The suspension flow of a diffeomorphism $T\in\operatorname{Diff}^\infty(\mathbb{T}^k)$ along a suspension path is a continuous flow of
   bounded speed on $\mathbb{T}^{k+1}$.
:::

:::{prf:proof}
(1) The flow is a smooth action of $\mathbb{R}$, so it is continuous. Let $(t,x)\mapsto X_t(x)$ be the map of
{prf:ref}`prop-flows-of-divergence-free-fields`(1), so that $e^{tV}(\pi(x))=\pi(X_t(x))$. Then $X_t(x)-x=\int_0^tV(\pi(X_s(x)))\,ds$, and so
$\|X_t(x)-x\|\leq c\,|t|$. By {prf:ref}`prop-properties-of-the-torus`(2) we have
$\|e^{tV}(\pi(x))-\pi(x)\|=\|\pi(X_t(x)-x)\|\leq\|X_t(x)-x\|$. (2) This is (1) for the constant field $V=a$. (3) By
{prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`(1) the suspension flow is the flow of a smooth field on $\mathbb{T}^{k+1}$.
:::

The next lemma lifts the translations of the torus in the directions of $E^s$ and $E^u$ to maps of the skew product. The orbits of a point
and of its image under such a map approach each other in the future or in the past.

:::{prf:lemma} Stable and unstable maps of a skew product
:label: lem-stable-and-unstable-maps-of-a-skew-product

Let $P$ be the skew product over $T_A$ by $\varphi$ with the flow $\psi$ in the fibre of
{prf:ref}`def-skew-product-with-a-flow-in-the-fibres`(3), with the subspaces $E^s$ and $E^u$ and the constants $C$ and $\theta$ of
{eq}`eq-contraction-on-stable-and-unstable-subspaces`. Let $K$ be a Lipschitz constant of $\varphi$, and let $c$ be such that
$\varrho_Z(\psi_t(z),z)\leq c\,|t|$ for all $t$ and $z$. For $u\in E^s$, $v\in E^u$, and $x\in\mathbb{T}^d$ let

$$
\begin{aligned}
a_u(x)&=\sum_{k=0}^\infty\bigl[\varphi(T_A^kx)-\varphi(T_A^k(x+u))\bigr],\\
b_v(x)&=-\sum_{k=1}^\infty\bigl[\varphi(T_A^{-k}x)-\varphi(T_A^{-k}(x+v))\bigr].
\end{aligned}
$$

1. The series converge absolutely, $|a_u(x)|\leq\frac{KC}{1-\theta}\|u\|$, and $|b_v(x)|\leq\frac{KC}{1-\theta}\|v\|$. The functions
   $(x,u)\mapsto a_u(x)$ on $\mathbb{T}^d\times E^s$ and $(x,v)\mapsto b_v(x)$ on $\mathbb{T}^d\times E^u$ are continuous. We have
   $a_{-u}(x+u)=-a_u(x)$ and $b_{-v}(x+v)=-b_v(x)$.
1. The maps

   $$
     H^s_u(x,z)=\bigl(x+u,\,\psi_{a_u(x)}(z)\bigr),\qquad H^u_v(x,z)=\bigl(x+v,\,\psi_{b_v(x)}(z)\bigr)
   $$

   are homeomorphisms of $\mathbb{T}^d\times Z$ that preserve $\lambda\otimes\kappa$, and their inverses are $H^s_{-u}$ and $H^u_{-v}$.
1. We have $P\circ H^s_u=H^s_{Au}\circ P$ and $P\circ H^u_v=H^u_{Av}\circ P$.
1. Let $M=\max\bigl(1,\frac{cKC}{1-\theta}\bigr)$. For all $w\in\mathbb{T}^d\times Z$ and $n\in\mathbb{N}$

   $$
     \begin{aligned}
     \varrho\bigl(P^n(w),P^n(H^s_u(w))\bigr)&\leq MC\theta^n\|u\|,\\
     \varrho\bigl(P^{-n}(w),P^{-n}(H^u_v(w))\bigr)&\leq MC\theta^n\|v\| .
     \end{aligned}
   $$
:::

:::{prf:proof}
(1) For $k\in\mathbb{Z}$ and $y\in\mathbb{R}^d$ we have $T_A^k(x+y)=T_A^kx+A^ky$ ({prf:ref}`prop-rules-for-toral-endomorphisms` and
{prf:ref}`prop-toral-automorphisms`), and the distance of this point and $T_A^kx$ is at most $\|A^ky\|$
({prf:ref}`prop-properties-of-the-torus`(2)). So the terms of the two series are at most $K\|A^ku\|\leq KC\theta^k\|u\|$ and
$K\|A^{-k}v\|\leq KC\theta^k\|v\|$. This gives the convergence and the estimates. The terms are continuous functions, and the series
converge uniformly for $\|u\|\leq R$ and $\|v\|\leq R$, for every $R>0$. So the sums are continuous ({prf:ref}`thm-uniform-limits`(1)). The
last two equations hold for every term.

(2) By (1) the maps are continuous. Since $\psi_{a_{-u}(x+u)}\circ\psi_{a_u(x)}$ is the identity, $H^s_{-u}\circ H^s_u$ is the identity, and
the same holds with $u$ and $-u$ exchanged, and for the maps $H^u_v$. The translation by $u$ preserves $\lambda$, and the maps $\psi_t$
preserve $\kappa$. So the maps preserve $\lambda\otimes\kappa$ by {prf:ref}`prop-skew-products`.

(3) By the definition of the series

$$
a_{Au}(T_Ax)=\sum_{k=1}^\infty\bigl[\varphi(T_A^kx)-\varphi(T_A^k(x+u))\bigr]=a_u(x)-\varphi(x)+\varphi(x+u),
$$

$$
b_{Av}(T_Ax)=-\sum_{k=0}^\infty\bigl[\varphi(T_A^{-k}x)-\varphi(T_A^{-k}(x+v))\bigr]=b_v(x)-\varphi(x)+\varphi(x+v).
$$

Hence

$$
\begin{aligned}
P(H^s_u(x,z))&=\bigl(T_Ax+Au,\,\psi_{\varphi(x+u)+a_u(x)}(z)\bigr)\\
&=\bigl(T_Ax+Au,\,\psi_{a_{Au}(T_Ax)+\varphi(x)}(z)\bigr)=H^s_{Au}(P(x,z)),
\end{aligned}
$$

and the second equation follows in the same way from the formula for $b_{Av}(T_Ax)$.

(4) For $w=(x,z)$ and $u\in E^s$ we have $\varrho(w,H^s_u(w))\leq\max(\|u\|,c\,|a_u(x)|)\leq M\|u\|$ by (1), and in the same way
$\varrho(w,H^u_v(w))\leq M\|v\|$. By (3) we have $P^n\circ H^s_u=H^s_{A^nu}\circ P^n$ and $P^{-n}\circ H^u_v=H^u_{A^{-n}v}\circ P^{-n}$. So
the two distances in the claim are at most $M\|A^nu\|$ and $M\|A^{-n}v\|$, and {eq}`eq-contraction-on-stable-and-unstable-subspaces` gives
the claim.
:::

(sec-time-around-a-rectangle)=
## The time around a rectangle

:::{prf:lemma} Characters on the stable and on the unstable subspace
:label: lem-characters-on-stable-and-unstable-subspaces

Let $d\geq2$, let $A\in M_d(\mathbb{Z})$ be a hyperbolic matrix with $\det A=\pm1$, and let $E^s$ and $E^u$ be its stable and its unstable
subspace.

1. For every $n\in\mathbb{Z}^d$ with $n\neq0$ there are $u\in E^s$ with $e_n(u)\neq1$ and $v\in E^u$ with $e_n(v)\neq1$.
1. Let $g\colon\mathbb{T}^d\to\mathbb{C}$ be a bounded measurable function such that, for every $u\in E^s$, $g(x+u)=g(x)$ for almost every
   $x\in\mathbb{T}^d$. Then $g$ is constant almost everywhere. The same holds with $E^u$ in the place of $E^s$.
:::

:::{prf:proof}
The matrix $A^{-1}$ satisfies the same conditions, and its stable subspace is $E^u$. So it is enough to prove both claims for $E^s$.

(1) Suppose that $e_n(u)=1$ for all $u\in E^s$. For $u\in E^s$ the continuous function $t\mapsto\langle n,tu\rangle$ on $\mathbb{R}$ has
integral values and is $0$ at $t=0$, so $\langle n,u\rangle=0$. The matrix $A^{\mathsf T}$ is invertible over $\mathbb{Z}$, so the vectors
$n_k=(A^{\mathsf T})^{-k}n$ with $k\in\mathbb{N}$ belong to $\mathbb{Z}^d$ and are not $0$. Let $y=u+v$ with $u\in E^s$ and $v\in E^u$. Then

$$
\langle n_k,y\rangle=\langle n,A^{-k}u\rangle+\langle n,A^{-k}v\rangle=\langle n,A^{-k}v\rangle\to0\qquad(k\to\infty)
$$

by {eq}`eq-contraction-on-stable-and-unstable-subspaces`, since $A^{-k}u\in E^s$. For the unit vectors $y$ this shows that the coordinates
of $n_k$ tend to $0$. They are integers, so $n_k=0$ for large $k$. This is a contradiction.

(2) Since $\lambda$ is invariant under translations, the $n$th Fourier coefficient of $x\mapsto g(x+u)$ is $e_n(u)\,\widehat g(n)$. So
$(e_n(u)-1)\,\widehat g(n)=0$ for all $u\in E^s$, and by (1) $\widehat g(n)=0$ for $n\neq0$. By {prf:ref}`thm-fourier-series-on-the-torus`
we have $g=\widehat g(0)$ almost everywhere.
:::

:::{prf:lemma} The time in the fibre around a rectangle
:label: lem-fibre-time-around-a-rectangle

Let $d\geq2$, let $A\in M_d(\mathbb{Z})$ be a hyperbolic matrix with $\det A=\pm1$, let $E^s$ and $E^u$ be its stable and its unstable
subspace, and let $\varphi\colon\mathbb{T}^d\to\mathbb{R}$ be a Lipschitz function. For $x\in\mathbb{T}^d$, $u\in E^s$, and $v\in E^u$ let

$$
D(x,u,v)=\sum_{k\in\mathbb{Z}}\bigl[\varphi(T_A^kx)-\varphi(T_A^k(x+u))-\varphi(T_A^k(x+v))+\varphi(T_A^k(x+u+v))\bigr].
$$ (eq-fibre-time-around-a-rectangle)

1. The series converges absolutely, and uniformly on the set of the $(x,u,v)$ with $\|u\|\leq R$ and $\|v\|\leq R$, for every $R>0$. The
   function $D\colon\mathbb{T}^d\times E^s\times E^u\to\mathbb{R}$ is continuous, and $D(x,0,v)=D(x,u,0)=0$.
1. Let $P$ be the skew product over $T_A$ by $\varphi$ with a flow $\psi$ in the fibre as in
   {prf:ref}`def-skew-product-with-a-flow-in-the-fibres`(3). The maps of {prf:ref}`lem-stable-and-unstable-maps-of-a-skew-product` satisfy

   $$
     \bigl(H^u_{-v}\circ H^s_{-u}\circ H^u_v\circ H^s_u\bigr)(x,z)=\bigl(x,\,\psi_{D(x,u,v)}(z)\bigr) .
   $$
1. For every $n\in\mathbb{Z}^d$ with $n\neq0$ the series

   $$
     \Sigma_\varphi(n)=\sum_{k\in\mathbb{Z}}\widehat\varphi\bigl((A^{\mathsf T})^kn\bigr)
   $$

   converges absolutely. The Fourier coefficient of the function $x\mapsto D(x,u,v)$ at $n$ is $(1-e_n(u))(1-e_n(v))\,\Sigma_\varphi(n)$ if
   $n\neq0$, and it is $0$ if $n=0$.
1. The function $D$ is not identically $0$ if and only if $\Sigma_\varphi(n)\neq0$ for some $n\neq0$. This holds, for example, if $\varphi$
   is not constant and the numbers $\widehat\varphi(n)$ with $n\neq0$ are real and all of them are $\geq0$, or all of them are $\leq0$.
:::

:::{prf:proof}
Let $K$ be a Lipschitz constant of $\varphi$, and let $\Delta_k(x)$ be the term with the index $k$ in
{eq}`eq-fibre-time-around-a-rectangle`. We use the equation $T_A^k(x+y)=T_A^kx+A^ky$ for $y\in\mathbb{R}^d$.

(1) The term $\Delta_k(x)$ is the difference of the values of $y\mapsto\varphi(T_A^ky)-\varphi(T_A^k(y+u))$ at $x$ and at $x+v$, and these
values are at most $K\|A^ku\|$. So $|\Delta_k(x)|\leq2K\|A^ku\|$, and in the same way $|\Delta_k(x)|\leq2K\|A^kv\|$. We use the first
estimate for $k\geq0$ and the second one for $k<0$. By {eq}`eq-contraction-on-stable-and-unstable-subspaces` we get
$|\Delta_k(x)|\leq2KC\theta^{|k|}R$ if $\|u\|\leq R$ and $\|v\|\leq R$. This gives the convergence, and $D$ is continuous by
{prf:ref}`thm-uniform-limits`(1). If $u=0$ or $v=0$, all terms are $0$.

(2) The four maps lead from $x$ to $x+u$, $x+u+v$, $x+v$, and $x$, and the times in the fibre are $a_u(x)$, $b_v(x+u)$,
$a_{-u}(x+u+v)=-a_u(x+v)$, and $b_{-v}(x+v)=-b_v(x)$, by {prf:ref}`lem-stable-and-unstable-maps-of-a-skew-product`(1). By the definition of
$a_u$ and $b_v$

$$
a_u(x)-a_u(x+v)=\sum_{k\geq0}\Delta_k(x),\qquad b_v(x+u)-b_v(x)=\sum_{k<0}\Delta_k(x) .
$$

So the sum of the four times is $D(x,u,v)$.

(3) By {prf:ref}`prop-fourier-coefficients-and-toral-endomorphisms` the Fourier coefficient of $\varphi\circ T_A^k$ at $n$ is
$\widehat\varphi((A^{\mathsf T})^{-k}n)$. For $f\in L^2(\lambda)$ the coefficient of $x\mapsto f(x+y)$ at $n$ is $e_n(y)\widehat f(n)$, and
$e_n(u+v)=e_n(u)e_n(v)$. So the coefficient of $\Delta_k$ at $n$ is

$$
\widehat{\Delta_k}(n)=(1-e_n(u))(1-e_n(v))\,\widehat\varphi\bigl((A^{\mathsf T})^{-k}n\bigr).
$$

By the uniform convergence in (1) the coefficient of $D(\cdot,u,v)$ at $n$ is $\sum_k\widehat{\Delta_k}(n)$, and this series converges
absolutely, because $|\widehat{\Delta_k}(n)|\leq\max|\Delta_k|$. For $n=0$ all terms are $0$. Let $n\neq0$. By
{prf:ref}`lem-characters-on-stable-and-unstable-subspaces`(1) one can choose $u$ and $v$ such that $(1-e_n(u))(1-e_n(v))\neq0$. So
$\Sigma_\varphi(n)$ converges absolutely, and the formula follows.

(4) If $\Sigma_\varphi(n)\neq0$ for some $n\neq0$, then by {prf:ref}`lem-characters-on-stable-and-unstable-subspaces`(1) there are $u$ and
$v$ such that the coefficient in (3) is not $0$, and $D(\cdot,u,v)$ is not $0$. If $\Sigma_\varphi(n)=0$ for all $n\neq0$, then all Fourier
coefficients of the continuous functions $D(\cdot,u,v)$ are $0$. So these functions are $0$ almost everywhere
({prf:ref}`thm-fourier-series-on-the-torus`), and hence everywhere, because nonempty open sets have positive measure. In the example there
is $n\neq0$ with $\widehat\varphi(n)\neq0$, since $\varphi$ is not constant. All terms of $\Sigma_\varphi(n)$ have the same sign, and the
term with $k=0$ is not $0$.
:::

If $\varphi$ is constant, then $D=0$, and more generally this holds if $\varphi$ is cohomologous to a constant by a continuous function. For
functions with enough derivatives there are no other cases.

:::{prf:proposition} The time around rectangles and cohomology
:label: prop-fibre-times-and-cohomology

Let $d\geq2$, let $A\in M_d(\mathbb{Z})$ be a hyperbolic matrix with $\det A=\pm1$, let $\varphi\colon\mathbb{T}^d\to\mathbb{R}$ be a
Lipschitz function, and let $D$ be the function of {prf:ref}`lem-fibre-time-around-a-rectangle`.

1. Let $\varphi=c+h\circ T_A-h$ with $c\in\mathbb{R}$ and a continuous function $h\colon\mathbb{T}^d\to\mathbb{R}$. Then $D=0$,
   $c=\int\varphi\,d\lambda$, and $\sum_{j=0}^{k-1}\varphi(T_A^jx)=kc$ for every $k\geq1$ and every $x\in\mathbb{T}^d$ with $T_A^kx=x$. In
   particular $\varphi(0)=\int\varphi\,d\lambda$.
1. Let $\varphi$ be of class $C^{d+1}$, and let $D=0$. Then there is a continuous function $h\colon\mathbb{T}^d\to\mathbb{R}$ with
   $\varphi=\int\varphi\,d\lambda+h\circ T_A-h$.
:::

:::{prf:proof}
(1) Since $T_A$ preserves $\lambda$, we have $\int\varphi\,d\lambda=c$. If $T_A^kx=x$, the sum of $h(T_A^{j+1}x)-h(T_A^jx)$ over $0\leq j<k$
is $h(T_A^kx)-h(x)=0$. The case $x=0$ and $k=1$ is the last claim. For $u\in E^s$, $v\in E^u$, $x\in\mathbb{T}^d$, and $k\in\mathbb{Z}$ let

$$
\delta_k=h(T_A^kx)-h(T_A^k(x+u))-h(T_A^k(x+v))+h(T_A^k(x+u+v)) .
$$

The term with the index $k$ in {eq}`eq-fibre-time-around-a-rectangle` is $\delta_{k+1}-\delta_k$. So the sum of the terms with $|k|\leq N$
is $\delta_{N+1}-\delta_{-N}$. Let $m(r)$ be the largest value of $|h(y)-h(y')|$ for $\|y-y'\|\leq r$. Since $h$ is uniformly continuous,
$m(r)\to0$ for $r\to0$. We have $|\delta_k|\leq2m(\|A^ku\|)$ and $|\delta_k|\leq2m(\|A^kv\|)$. By
{eq}`eq-contraction-on-stable-and-unstable-subspaces` the first bound tends to $0$ for $k\to\infty$, and the second one for $k\to-\infty$.
So $D(x,u,v)=0$.

(2) Let $B=A^{\mathsf T}$ and $N=d+1$. By {prf:ref}`lem-fibre-time-around-a-rectangle`(4) we have $\Sigma_\varphi(n)=0$ for all $n\neq0$.

*Decay of the coefficients.* For $n\neq0$ choose $j$ with $|n_j|=\|n\|$. We integrate by parts $N$ times in the $j$th variable. The boundary
terms cancel, because the functions are periodic, and we get $\widehat{\partial_j^N\varphi}(n)=(2\pi in_j)^N\widehat\varphi(n)$. So
$|\widehat\varphi(n)|\leq C_1\|n\|^{-N}$ for all $n\neq0$, where $(2\pi)^NC_1$ is the largest value of the functions $|\partial_j^N\varphi|$
with $1\leq j\leq d$.

*Growth along the orbits of $B$.* The matrix $B$ has the same characteristic polynomial as $A$, so it is hyperbolic, and $\det B=\det A$.
Let $\mathbb{R}^d=F^s\oplus F^u$ be its stable and its unstable subspace, and let the constants in
{eq}`eq-contraction-on-stable-and-unstable-subspaces` for $B$ be $C_2$ and $\theta$; those for $A$ are not needed any more. Let $p^s$ and
$p^u$ be the projections onto $F^s$ and $F^u$. They are linear and commute with $B$, and there is $C_3\geq1$ with $\|p^s(y)\|\leq C_3\|y\|$
and $\|p^u(y)\|\leq C_3\|y\|$ for all $y\in\mathbb{R}^d$. Let $n\in\mathbb{Z}^d$ with $n\neq0$. Since $\|n\|\leq\|p^s(n)\|+\|p^u(n)\|$,
there are two cases, which do not exclude each other. If $\|p^u(n)\|\geq\frac12\|n\|$, then for every $k\geq0$

$$
\tfrac12\|n\|\leq\|p^u(n)\|=\|B^{-k}p^u(B^kn)\|\leq C_2\theta^k\|p^u(B^kn)\|\leq C_2C_3\theta^k\|B^kn\| .
$$

If $\|p^s(n)\|\geq\frac12\|n\|$, then in the same way $\frac12\|n\|\leq C_2C_3\theta^{|k|}\|B^kn\|$ for every $k\leq0$.

*The function $h$.* For $n\neq0$ let

$$
g(n)=\sum_{k\geq1}\widehat\varphi(B^kn)=-\sum_{k\leq0}\widehat\varphi(B^kn),
$$

where the series converge absolutely by {prf:ref}`lem-fibre-time-around-a-rectangle`(3), and the two sums are equal because
$\Sigma_\varphi(n)=0$. Let $g(0)=0$. In the first case we estimate the first sum, and in the second case the second one. In both cases

$$
|g(n)|\leq\sum_{k\geq0}C_1\Bigl(\frac{2C_2C_3\theta^k}{\|n\|}\Bigr)^N\leq\frac{C_1(2C_2C_3)^N}{1-\theta^N}\,\|n\|^{-N} .
$$

There are at most $2d(2k+1)^{d-1}\leq2d\,3^{d-1}k^{d-1}$ vectors $n\in\mathbb{Z}^d$ with $\|n\|=k\geq1$. Since $N=d+1$, the sum of the
numbers $\|n\|^{-N}$ over $n\neq0$ is at most $2d\,3^{d-1}\sum_kk^{-2}<\infty$. So the series $h=\sum_ng(n)e_n$ converges uniformly, $h$ is
continuous ({prf:ref}`thm-uniform-limits`(1)), and $\widehat h(n)=g(n)$ for all $n$. Since $\varphi$ is real, $\widehat\varphi(-n)$ is the
complex conjugate of $\widehat\varphi(n)$. So $g(-n)$ is the complex conjugate of $g(n)$, and $h$ is real.

By {prf:ref}`prop-fourier-coefficients-and-toral-endomorphisms` we have $\widehat{h\circ T_A}(n)=\widehat h(B^{-1}n)=g(B^{-1}n)$. For
$n\neq0$ this is $\sum_{k\geq0}\widehat\varphi(B^kn)=\widehat\varphi(n)+g(n)$, and for $n=0$ it is $0$. So the continuous functions $h\circ
T_A-h$ and $\varphi-\int\varphi\,d\lambda$ have the same Fourier coefficients. They are equal almost everywhere
({prf:ref}`thm-fourier-series-on-the-torus`), and hence everywhere, because nonempty open sets have positive measure.
:::

(sec-k-property-of-skew-products)=
## The K-property

Let $R$ be a map of a metric space that preserves a probability measure, and let $H$ be a map such that the orbits of $w$ and of $H(w)$
under $R$ approach each other exponentially fast. The next lemma says that a set of entropy zero cannot distinguish $w$ and $H(w)$. The
reason is that, by {prf:ref}`lem-sets-of-entropy-zero-and-futures`, its conditional probability given the names of a point for a partition
is determined by the names in the far future.

:::{prf:lemma} Asymptotic maps preserve the sets of entropy zero
:label: lem-asymptotic-maps-and-the-pinsker-sigma-algebra

Let $X$ be a separable metric space with the metric $\varrho$, and let $\mu$ be a Borel probability measure on $X$. Let $R\colon X\to X$ be
a bijective map such that $R$ and $R^{-1}$ are Borel maps that preserve $\mu$, and let $H\colon X\to X$ be a Borel map that preserves $\mu$.
Suppose that there are numbers $C\geq0$ and $0<\theta<1$ with

$$
\varrho\bigl(R^n(w),R^n(H(w))\bigr)\leq C\theta^n\qquad\text{for all }n\in\mathbb{N}\text{ and almost every }w\in X .
$$

Then every set $B\in\Pi_\mu(R)$ satisfies $H^{-1}(B)=B$ almost everywhere.
:::

:::{prf:proof}
*A base of balls.* Let $(w_i)_{i\geq1}$ be a dense sequence in $X$. For $i\geq1$, $r>0$, and $n\in\mathbb{N}$ let

$$
E_{i,r,n}=\{w\in X:|\varrho(w_i,w)-r|\leq C\theta^n\} .
$$

For fixed $w$, $i$, and $n$ the set of the $r$ with $w\in E_{i,r,n}$ has Lebesgue measure at most $2C\theta^n$. So by {prf:ref}`thm-tonelli`

$$
\int_0^\infty\sum_{n\geq0}\mu(E_{i,r,n})\,dr\leq\sum_{n\geq0}2C\theta^n<\infty .
$$

Hence for almost every $r>0$ all the sums $\sum_n\mu(E_{i,r,n})$ with $i\geq1$ are finite. We choose a countable dense set
$Q\subseteq(0,\infty)$ of numbers $r$ with this property. The open balls with the centres $w_i$ and the radii $r\in Q$ form a base of the
topology of $X$. For if $W$ is open and contains the ball of radius $2\varepsilon$ around $w\in W$, choose $i$ with
$\varrho(w,w_i)<\varepsilon/2$ and $r\in Q$ with $\varepsilon/2<r<\varepsilon$. The ball of radius $r$ around $w_i$ contains $w$ and is
contained in $W$. Let $B_1,B_2,\dots$ be an enumeration of these balls. They generate the Borel $\sigma$-algebra, because every open set is
a countable union of them.

*Equal names in the far future.* Let $B_j$ be the ball around $w_i$ with the radius $r\in Q$. If $\varrho(w',w'')\leq C\theta^n$ and exactly
one of the points $w',w''$ belongs to $B_j$, then $w'\in E_{i,r,n}$, because $r$ lies between $\varrho(w_i,w')$ and $\varrho(w_i,w'')$, and
these numbers differ by at most $C\theta^n$. The measure of $R^{-n}(E_{i,r,n})$ is $\mu(E_{i,r,n})$. So by {prf:ref}`thm-borel-cantelli`(1)
almost every $w$ belongs to only finitely many of the sets $R^{-n}(E_{i,r,n})$ with $n\in\mathbb{N}$. Hence for almost every $w$ the points
$R^n(w)$ and $R^n(H(w))$ belong to the same ones of the sets $B_1,\dots,B_j$ for all sufficiently large $n$.

*The conditional probabilities.* For $j\geq1$ let $\gamma_j(w)=(1_{B_1}(w),\dots,1_{B_j}(w))$. This is a finite partition of $X$, indexed by
$\{0,1\}^j$, and it has finite entropy. Let $f_j$ be a version of $\mu(B\mid\mathcal{S}_R(\gamma_j))$. By
{prf:ref}`lem-sets-of-entropy-zero-and-futures`, for every $n\in\mathbb{N}$ there is a function $f_{j,n}$ with $f_{j,n}=f_j$ almost
everywhere that is measurable for the $\sigma$-algebra generated by the sets $R^{-k}(A)$ with $k\geq n$ and $A\in\sigma(\gamma_j)$. Let
$w',w''\in X$ be two points with $\gamma_j(R^k(w'))=\gamma_j(R^k(w''))$ for all $k\geq n$. The sets that contain both points or none of them
form a $\sigma$-algebra, and the sets $R^{-k}(A)$ belong to it. So $f_{j,n}(w')=f_{j,n}(w'')$. For almost every $w$ we have
$f_{j,n}(w)=f_j(w)$ and $f_{j,n}(H(w))=f_j(H(w))$ for all $n$, the latter because $H$ preserves $\mu$. By the second step, for almost every
$w$ there is $n$ such that the condition holds for $w'=w$ and $w''=H(w)$. Therefore

$$
f_j(H(w))=f_{j,n}(H(w))=f_{j,n}(w)=f_j(w)\qquad\text{for almost every }w\in X .
$$

*The limit.* The $\sigma$-algebras $\mathcal{S}_R(\gamma_j)$ increase with $j$, and together they generate the Borel $\sigma$-algebra. By
{prf:ref}`thm-levy-convergence-theorem`(1), $f_j\to1_B$ almost everywhere. Since $H$ preserves $\mu$, also $f_j\circ H\to1_B\circ H$ almost
everywhere. Hence $1_B\circ H=1_B$ almost everywhere.
:::

:::{prf:theorem} K-property of skew products with a flow in the fibre
:label: thm-kolmogorov-skew-products-with-flow-fibres

Let $d\geq2$, let $A\in M_d(\mathbb{Z})$ be a hyperbolic matrix with $\det A=1$ or $\det A=-1$, and let
$\varphi\colon\mathbb{T}^d\to\mathbb{R}$ be a Lipschitz function. Let $\psi$ be a continuous flow of bounded speed on a compact metric space
$Z$ that preserves a Borel probability measure $\kappa$ and is ergodic for $\kappa$. Suppose that the function $D$ of
{eq}`eq-fibre-time-around-a-rectangle` is not identically $0$, or, equivalently, that

$$
\sum_{k\in\mathbb{Z}}\widehat\varphi\bigl((A^{\mathsf T})^kn\bigr)\neq0\qquad\text{for some }n\in\mathbb{Z}^d\text{ with }n\neq0 .
$$

Then the skew product $P(x,z)=(T_A(x),\psi_{\varphi(x)}(z))$ is a K-automorphism of $\mathbb{T}^d\times Z$ for the measure
$\lambda\otimes\kappa$. In particular $P$ is mixing of every order and ergodic.
:::

:::{prf:proof}
Let $X=\mathbb{T}^d\times Z$ and $\mu=\lambda\otimes\kappa$. The space $X$ is a compact metric space, so it is a standard Borel space. By
{prf:ref}`thm-kolmogorov-automorphisms-and-the-pinsker-sigma-algebra`(2) it is enough to show that every set $B\in\Pi_\mu(P)$ has the
measure $0$ or $1$. The last claim then follows from {prf:ref}`thm-kolmogorov-automorphisms-are-mixing`. Let $B\in\Pi_\mu(P)$, and for
$x\in\mathbb{T}^d$ let $B_x=\{z\in Z:(x,z)\in B\}$.

*Step 1. The invariance of $B$.* Let $u\in E^s$ and $v\in E^u$. By {prf:ref}`lem-stable-and-unstable-maps-of-a-skew-product`(2) and (4) we
can apply {prf:ref}`lem-asymptotic-maps-and-the-pinsker-sigma-algebra` to $R=P$ and $H=H^s_u$, and also to $R=P^{-1}$ and $H=H^u_v$, because
$\Pi_\mu(P^{-1})=\Pi_\mu(P)$ ({prf:ref}`prop-properties-of-the-pinsker-sigma-algebra`(3)). So

$$
1_B\circ H^s_u=1_B\quad\text{and}\quad1_B\circ H^u_v=1_B\qquad\text{almost everywhere.}
$$ (eq-invariance-under-stable-and-unstable-maps)

These maps preserve $\mu$, so the same holds for their compositions. By {prf:ref}`lem-fibre-time-around-a-rectangle`(2), for all $u\in E^s$
and $v\in E^u$,

$$
1_{B_x}\bigl(\psi_{D(x,u,v)}(z)\bigr)=1_{B_x}(z)\qquad\text{for almost every }(x,z)\in X .
$$ (eq-invariance-around-a-rectangle)

*Step 2. The sets $B_x$ for $x$ in an open set.* We fix $u\in E^s$ and $v\in E^u$ such that the set $W=\{x\in\mathbb{T}^d:D(x,u,v)\neq0\}$
is not empty. It is open, so $\lambda(W)>0$. We apply {eq}`eq-invariance-around-a-rectangle` to $tu$ and $v$ for all rational $t\in[0,1]$.
By {prf:ref}`thm-tonelli`, for almost every $x\in\mathbb{T}^d$ all the numbers $D(x,tu,v)$ with $t\in[0,1]\cap\mathbb{Q}$ belong to the set

$$
J_x=\{\tau\in\mathbb{R}:\kappa(\psi_\tau^{-1}(B_x)\mathbin{\triangle}B_x)=0\} .
$$

The set $J_x$ is a subgroup of $\mathbb{R}$, because the maps $\psi_\tau$ preserve $\kappa$. It is closed, because the norm of
$1_{B_x}\circ\psi_\tau-1_{B_x}$ in $L^1(\kappa)$ is a continuous function of $\tau$ ({prf:ref}`cor-koopman-group-of-a-flow`(1)). The
function $t\mapsto D(x,tu,v)$ is continuous on $[0,1]$ with the value $0$ at $t=0$. So $J_x$ contains all its values, and if $x\in W$, then
$J_x$ contains the interval between $0$ and $D(x,u,v)\neq0$. A subgroup of $\mathbb{R}$ that contains such an interval is $\mathbb{R}$.
Hence, for almost every $x\in W$, $\psi_\tau^{-1}(B_x)=B_x$ almost everywhere for every $\tau\in\mathbb{R}$, and since $\psi$ is ergodic,
$\kappa(B_x)\in\{0,1\}$.

*Step 3. The measure of $B$.* Let $m(x)=\kappa(B_x)$. This is a measurable function with values in $[0,1]$. For $u\in E^s$ the first
equation in {eq}`eq-invariance-under-stable-and-unstable-maps` means that $1_{B_{x+u}}(\psi_{a_u(x)}(z))=1_{B_x}(z)$ for almost every
$(x,z)$. We integrate over $z$ and get $m(x+u)=m(x)$ for almost every $x$, because $\psi_{a_u(x)}$ preserves $\kappa$. By
{prf:ref}`lem-characters-on-stable-and-unstable-subspaces`(2) there is a number $m_0$ with $m=m_0$ almost everywhere. By Step 2 the function
$m$ has only the values $0$ and $1$ almost everywhere on $W$, and $\lambda(W)>0$. So $m_0\in\{0,1\}$, and $\mu(B)=\int m\,d\lambda=m_0$.
:::

The flow in the fibre may have the entropy $0$. If moreover $\varphi>0$, then $P$ has the same entropy as $T_A$
({prf:ref}`cor-entropy-of-skew-products-with-a-flow`). The hypothesis on $\varphi$ cannot be left out: if $\varphi$ is a constant $c$, then
$P$ is the product of $T_A$ and $\psi_c$, and it is not a K-automorphism if $\psi$ has the entropy $0$ and there is a Borel set $B\subseteq
Z$ with $0<\kappa(B)<1$ ({prf:ref}`cor-kolmogorov-skew-products-and-cohomology`(3)). For functions with enough derivatives the two cases are
complementary.

:::{prf:corollary} The K-property and cohomology
:label: cor-kolmogorov-skew-products-and-cohomology

Let $d\geq2$, and let $A\in M_d(\mathbb{Z})$ be a hyperbolic matrix with $\det A=1$ or $\det A=-1$. Let $\psi$ be a continuous flow of
bounded speed on a compact metric space $Z$ that preserves a Borel probability measure $\kappa$ and is ergodic for $\kappa$, and let $P$ be
the skew product over $T_A$ by a function $\varphi$ with the flow $\psi$ in the fibre.

1. The hyperbolic toral automorphism $T_A$ is a K-automorphism for $\lambda$.
1. Let $\varphi\colon\mathbb{T}^d\to\mathbb{R}$ be of class $C^{d+1}$. If there is no continuous function $h\colon\mathbb{T}^d\to\mathbb{R}$
   with $\varphi=\int\varphi\,d\lambda+h\circ T_A-h$, then $P$ is a K-automorphism for $\lambda\otimes\kappa$. This is the case, for
   example, if $\varphi(0)\neq\int\varphi\,d\lambda$.
1. Let $\varphi$ be a Lipschitz function, and let $h\colon\mathbb{T}^d\to\mathbb{R}$ be a continuous function with $\varphi=c+h\circ T_A-h$
   for a constant $c$. Then $(x,z)\mapsto(x,\psi_{-h(x)}(z))$ is an isomorphism from $P$ to $T_A\times\psi_c$. In this case $P$ is a
   K-automorphism if and only if $\psi_c$ is a K-automorphism for $\kappa$. In particular $P$ is not a K-automorphism if $h_\kappa(\psi)=0$
   and there is a Borel set $B\subseteq Z$ with $0<\kappa(B)<1$.
:::

:::{prf:proof}
(1) We apply {prf:ref}`thm-kolmogorov-skew-products-with-flow-fibres` to the function $x\mapsto\cos2\pi x_1$ and to the flow on a space with
one point. This flow is ergodic, and the skew product is $T_A$. The Fourier coefficients of the function are $\frac12$ at two points
$n\neq0$ and $0$ elsewhere, so the hypothesis holds by {prf:ref}`lem-fibre-time-around-a-rectangle`(4).

(2) The function $D$ is not identically $0$ by {prf:ref}`prop-fibre-times-and-cohomology`(2), and
{prf:ref}`thm-kolmogorov-skew-products-with-flow-fibres` gives the claim. If there is a function $h$ as in the statement, then
$\varphi(0)=\int\varphi\,d\lambda$ by {prf:ref}`prop-fibre-times-and-cohomology`(1).

(3) Let $\Theta(x,z)=(x,\psi_{-h(x)}(z))$. This is a homeomorphism of $\mathbb{T}^d\times Z$ with the inverse
$(x,z)\mapsto(x,\psi_{h(x)}(z))$, and it preserves $\lambda\otimes\kappa$ by {prf:ref}`prop-skew-products`. We have

$$
\begin{aligned}
\Theta(P(x,z))&=\bigl(T_A(x),\psi_{\varphi(x)-h(T_A(x))}(z)\bigr)\\
&=\bigl(T_A(x),\psi_{c-h(x)}(z)\bigr)=(T_A\times\psi_c)(\Theta(x,z)) .
\end{aligned}
$$

So $\Theta$ is an isomorphism. The measures are separable, because the Borel $\sigma$-algebras are countably generated
({prf:ref}`prop-separable-measure-criterion`(1)). By {prf:ref}`cor-factors-of-kolmogorov-automorphisms`(3) $P$ is a K-automorphism if and
only if $T_A\times\psi_c$ is one, and by {prf:ref}`cor-products-with-kolmogorov-automorphisms`(1) and by (1) this holds if and only if
$\psi_c$ is one. If $h_\kappa(\psi)=0$, then $h_\kappa(\psi_c)=0$ by {prf:ref}`thm-entropy-of-time-maps-of-measurable-flows`. So if there is
a set $B$ as in the statement, then $\psi_c$ is not a K-automorphism by {prf:ref}`cor-factors-of-kolmogorov-automorphisms`(1), applied to
$\psi_c$ as a factor of itself.
:::

:::{prf:example} Skew products over the cat map
:label: ex-kolmogorov-skew-products-over-the-cat-map

Let $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$, so that $T_A(x_1,x_2)=(2x_1+x_2,x_1+x_2)$ is the cat map, let $c,\varepsilon\in\mathbb{R}$,
and let $\psi_t(w)=w+\pi(t)$ for $w\in\mathbb{T}$. The measure on $\mathbb{T}^3=\mathbb{T}^2\times\mathbb{T}$ is $\lambda$.

1. The diffeomorphism

   $$
     P(x_1,x_2,w)=\bigl(2x_1+x_2,\ x_1+x_2,\ w+\pi(c+\varepsilon\cos2\pi x_1)\bigr)
   $$

   of $\mathbb{T}^3$ is a K-automorphism if and only if $\varepsilon\neq0$. It has the entropy $\log\frac{3+\sqrt5}2$ for all values of $c$
   and $\varepsilon$.
1. The function $\varphi(x)=c+\cos2\pi(2x_1+x_2)-\cos2\pi x_1$ is not constant, and the skew product over $T_A$ by $\varphi$ with the flow
   $\psi$ in the fibre is not a K-automorphism.
:::

:::{prf:proof}
The flow $\psi$ has bounded speed ({prf:ref}`lem-flows-of-fields-have-bounded-speed`(2)) and preserves $\lambda$. It is a transitive action,
so it is ergodic ({prf:ref}`thm-transitive-actions-are-ergodic`). Its time map $\psi_1$ is the identity, so $h_\lambda(\psi)=0$
({prf:ref}`cor-measure-entropy-of-periodic-maps`).

(1) The function $\varphi(x)=c+\varepsilon\cos2\pi x_1$ satisfies $\varphi(0)=c+\varepsilon$ and $\int\varphi\,d\lambda=c$. So the first
claim is {prf:ref}`cor-kolmogorov-skew-products-and-cohomology`(2) if $\varepsilon\neq0$ and
{prf:ref}`cor-kolmogorov-skew-products-and-cohomology`(3) with $h=0$ if $\varepsilon=0$. If an integer is added to $\varphi$, the map $P$
does not change. So we may assume that $\varphi>0$. Then $P$ has the same entropy as $T_A$ by
{prf:ref}`cor-entropy-of-skew-products-with-a-flow`, and this is $\log\frac{3+\sqrt5}2$ by
{prf:ref}`thm-haar-entropy-of-toral-endomorphisms` and {prf:ref}`ex-cat-map`.

(2) We have $\varphi=c+h\circ T_A-h$ with $h(x)=\cos2\pi x_1$, and {prf:ref}`cor-kolmogorov-skew-products-and-cohomology`(3) applies.
:::

(sec-special-flows-over-hyperbolic-toral-automorphisms)=
## Special flows over automorphisms of the two-dimensional torus

The time maps of a special flow over a hyperbolic automorphism of $\mathbb{T}^2$ are treated by a theorem on smooth flows in dimension
three. A Borel probability measure $\eta$ that is preserved by a continuous flow $\chi$ on a compact metrizable space $M$ is an *equilibrium
measure* of a continuous function $F\colon M\to\mathbb{R}$ if

$$
h_\eta(\chi)+\int F\,d\eta\geq h_{\eta'}(\chi)+\int F\,d\eta'
$$ (eq-equilibrium-measure-of-a-flow)

for every Borel probability measure $\eta'$ on $M$ that is preserved by $\chi$. The next theorem is given here without proof. It is usually
stated for completed measures and for flows on Lebesgue spaces, but this makes no difference. An isomorphism between two completed Borel
probability measures on standard Borel spaces is a Borel isomorphism between conull Borel sets after the restriction to a conull set. A flow
$\beta$ on a Lebesgue space $W$ is isomorphic to a measurable flow on a standard Borel space. To see this, let $f\colon W\to[0,1]$ be a
measurable function that is injective on a conull set, and assign to almost every $w$ the class of the function $t\mapsto f(\beta_t(w))$.
The classes of the measurable functions $\mathbb{R}\to[0,1]$ form a compact metrizable space for the weak* topology of
$L^\infty(\mathbb{R})$, on which $\mathbb{R}$ acts continuously by translations, and $\beta$ is taken to this action. The assignment is
injective on a conull set, because there are numbers $t_j>0$ with $t_j\to0$ such that the means of $t\mapsto f(\beta_t(w))$ over $[0,t_j]$
converge to $f(w)$ for almost every $w$.

:::{prf:theorem} Equilibrium measures of flows on three-dimensional manifolds
:label: thm-equilibrium-measures-of-flows-on-three-manifolds

Let $M$ be a compact smooth manifold of dimension $3$, let $\chi$ be the flow of a smooth vector field on $M$ that has no zeros, and let
$F\colon M\to\mathbb{R}$ be a smooth function. Let $\eta$ be a Borel probability measure on $M$ that is preserved by $\chi$ and ergodic for
$\chi$, that is an equilibrium measure of $F$ in the sense of {eq}`eq-equilibrium-measure-of-a-flow`, and that satisfies $h_\eta(\chi)>0$.
Then one of the following holds.

- (a) The time map $\chi_1$, for the measure $\eta$, is isomorphic modulo null sets to a two-sided Bernoulli shift whose base is a standard
  Borel space.
- (b) There are a number $c>0$ and a measurable flow $\beta$ on a standard Borel space $W$ that preserves a probability measure $\omega$,
  such that $\beta_1$ is isomorphic modulo null sets to a two-sided Bernoulli shift and $\chi$, for the measure $\eta$, is isomorphic modulo
  null sets to the flow with the time maps $(z,w)\mapsto(\beta_t(z),w+\pi(t/c))$ on $W\times\mathbb{T}$, for the measure
  $\omega\otimes\lambda$.
:::

:::{prf:theorem} Special flows over hyperbolic automorphisms of the two-dimensional
torus
:label: thm-special-flow-over-a-toral-automorphism-is-bernoulli

Let $A\in M_2(\mathbb{Z})$ be a hyperbolic matrix with $\det A=1$ or $\det A=-1$, and let $\varphi\colon\mathbb{T}^2\to(0,\infty)$ be a
smooth function for which there is no continuous function $h\colon\mathbb{T}^2\to\mathbb{R}$ with $\varphi=\int\varphi\,d\lambda+h\circ
T_A-h$. Let $S^\varphi$ be the special flow over $T_A$ under $\varphi$, with the measure $\widehat\lambda^\varphi$.

1. The flow $S^\varphi$ is weakly mixing. It has no eigenvalue except for $0$.
1. For every real number $t\neq0$ the time map $S^\varphi_t$ is isomorphic modulo null sets to every two-sided Bernoulli shift whose base is
   a standard Borel space and whose entropy is $|t|\,h_\lambda(T_A)/\int\varphi\,d\lambda$, and there are such Bernoulli shifts.

In particular, if $\int\varphi\,d\lambda=h_\lambda(T_A)/\log2$, then $S^\varphi_1$ is isomorphic modulo null sets to the two-sided Bernoulli
shift on $\{0,1\}^{\mathbb{Z}}$ whose base gives the measure $\frac12$ to both points.
:::

:::{prf:proof}
The function $D$ of {eq}`eq-fibre-time-around-a-rectangle` is not identically $0$ by {prf:ref}`prop-fibre-times-and-cohomology`(2). Let
$h_0=h_\lambda(T_A)$. The numbers $\varphi_n(x)$ are those of {prf:ref}`def-special-flow` for $S=T_A$ and $f=\varphi$. Since $\varphi$ has a
positive lower bound, $\varphi_n(x)\to\pm\infty$ for $n\to\pm\infty$ and all $x$.

(1) Let $\omega\neq0$ be a real number, and let $g\colon\mathbb{T}^2\to\mathbb{C}$ be a measurable function with
$g(T_A(x))=e^{i\omega\varphi(x)}g(x)$ for almost every $x$. We show that $g=0$ almost everywhere. The translations $\psi_t(w)=w+\pi(\omega
t/2\pi)$ of $\mathbb{T}$ form a continuous flow of bounded speed ({prf:ref}`lem-flows-of-fields-have-bounded-speed`(2)) that preserves
$\lambda$. It is a transitive action, so it is ergodic ({prf:ref}`thm-transitive-actions-are-ergodic`). By
{prf:ref}`thm-kolmogorov-skew-products-with-flow-fibres` the map $P(x,w)=(T_A(x),\psi_{\varphi(x)}(w))$ is a K-automorphism of
$\mathbb{T}^2\times\mathbb{T}$, and it is ergodic. Let $G(x,w)=g(x)e_{-1}(w)$. Since $e_{-1}(\psi_t(w))=e^{-i\omega t}e_{-1}(w)$, we have
$G\circ P=G$ almost everywhere. So $G$ is equal to a constant almost everywhere ({prf:ref}`thm-ergodicity-and-invariant-functions`(1)). By
{prf:ref}`thm-tonelli`, for almost every $x$ the function $w\mapsto g(x)e_{-1}(w)$ is constant almost everywhere. This is possible only if
$g(x)=0$.

The map $T_A$ is ergodic by {prf:ref}`cor-kolmogorov-skew-products-and-cohomology`(1) and
{prf:ref}`thm-kolmogorov-automorphisms-are-mixing`. So $S^\varphi$ is weakly mixing by {prf:ref}`cor-weakly-mixing-special-flows`, and it
has no eigenvalue $\omega\neq0$ by {prf:ref}`thm-eigenvalues-of-special-flows`.

(2) We first treat $t=1$. The idea is to realise $S^\varphi$ by the flow of a smooth field on a manifold of dimension three, and to find a
function for which the measure is an equilibrium measure.

*The field.* The map $T_A$ is a diffeomorphism of $\mathbb{T}^2$, because it and its inverse $T_{A^{-1}}$
({prf:ref}`prop-toral-automorphisms`) have linear lifts. Let $F(x,r)=(T_A(x),r-1)$ on $\mathbb{T}^2\times\mathbb{R}$, let $N$ be the mapping
torus of $T_A$, that is, the space of the orbits of the group $\{F^n:n\in\mathbb{Z}\}$, and let $q\colon\mathbb{T}^2\times\mathbb{R}\to N$
be the projection. By {prf:ref}`prop-mapping-torus-of-a-diffeomorphism` $N$ is a compact smooth manifold of dimension $3$ and $q$ is a local
diffeomorphism. Let $c_0=\frac12\min\varphi$. We choose a smooth function $b\colon\mathbb{R}\to[0,\infty)$ whose support is a compact subset
of $(0,1)$ and whose integral is $1$ ({prf:ref}`cor-smooth-separation-extension`(1)), and let

$$
\rho(x,r)=c_0+\sum_{n\in\mathbb{Z}}\bigl(\varphi(T_A^n(x))-c_0\bigr)\,b(r-n),\qquad\tilde b(r)=\sum_{n\in\mathbb{Z}}b(r-n) .
$$

If $n\leq r<n+1$, then only the term with this $n$ can be different from $0$, and each point of $\mathbb{T}^2\times\mathbb{R}$ has a
neighbourhood on which only finitely many terms are different from $0$. So $\rho$ and $\tilde b$ are smooth, and $\rho\geq c_0>0$. We have
$\rho(F(x,r))=\rho(x,r)$ and $\tilde b(r-1)=\tilde b(r)$. Hence there are smooth functions $\rho_0\colon N\to(0,\infty)$ and $b_0\colon
N\to[0,\infty)$ with $\rho_0(q(x,r))=\rho(x,r)$ and $b_0(q(x,r))=\tilde b(r)$. Let $X_0$ be the generator of the suspension flow of $T_A$ on
$N$, so that $X_0$ has the value $Dq(x,r)(0,1)$ at $q(x,r)$ and has no zeros ({prf:ref}`prop-suspension-of-a-diffeomorphism`). Let $\chi$ be
the flow of the smooth field $X_0/\rho_0$ on $N$, which exists for all times because $N$ is compact
({prf:ref}`cor-complete-vector-fields`(2) and {prf:ref}`thm-complete-fields-and-smooth-flows`). The field $X_0/\rho_0$ has no zeros.

*The isomorphism with the special flow.* For $x\in\mathbb{T}^2$ and $r\in\mathbb{R}$ let $\sigma_x(r)=\int_0^r\rho(x,r')\,dr'$. Since
$\rho\geq c_0$, the function $\sigma_x$ is a strictly increasing smooth bijection of $\mathbb{R}$. For $n\in\mathbb{Z}$ we have
$\int_n^{n+1}\rho(x,r)\,dr=c_0+(\varphi(T_A^n(x))-c_0)=\varphi(T_A^n(x))$, so that $\sigma_x(n)=\varphi_n(x)$. By the invariance of $\rho$
under $F^n$ we get

$$
\sigma_x(n+r)=\varphi_n(x)+\sigma_{T_A^n(x)}(r)\qquad(n\in\mathbb{Z},\ r\in\mathbb{R}).
$$ (eq-time-on-the-mapping-torus)

The curve $s\mapsto q(x,\sigma_x^{-1}(s))$ is an integral curve of $X_0/\rho_0$, because the derivative of $\sigma_x^{-1}$ at $s$ is
$1/\rho(x,\sigma_x^{-1}(s))$. Hence $\chi_t(q(x,\sigma_x^{-1}(s)))=q(x,\sigma_x^{-1}(s+t))$ for all $s,t\in\mathbb{R}$. Let
$Y=\{(x,s):x\in\mathbb{T}^2,\ 0\leq s<\varphi(x)\}$ be the space of $S^\varphi$, and let

$$
\kappa_0\colon Y\to N,\qquad\kappa_0(x,s)=q\bigl(x,\sigma_x^{-1}(s)\bigr) .
$$

The map $(x,s)\mapsto(x,\sigma_x^{-1}(s))$ is a homeomorphism of $\mathbb{T}^2\times\mathbb{R}$, being the inverse of the diffeomorphism
$(x,r)\mapsto(x,\sigma_x(r))$. Since $\sigma_x(1)=\varphi(x)$, it takes $Y$ onto $\mathbb{T}^2\times[0,1)$. This set contains exactly one
point of every orbit of the group $\{F^n\}$. So $\kappa_0$ is a continuous bijection, and it is a Borel isomorphism
({prf:ref}`thm-lusin-souslin`). Let $(x,s)\in Y$ and $t\in\mathbb{R}$, and let $n$ be the integer with $\varphi_n(x)\leq
s+t<\varphi_{n+1}(x)$. By {eq}`eq-time-on-the-mapping-torus` we have $\sigma^{-1}_{T_A^n(x)}(s+t-\varphi_n(x))=\sigma_x^{-1}(s+t)-n$, and so

$$
\kappa_0(S^\varphi_t(x,s))=q\bigl(T_A^n(x),\sigma_x^{-1}(s+t)-n\bigr)=q\bigl(x,\sigma_x^{-1}(s+t)\bigr)=\chi_t(\kappa_0(x,s)) .
$$

Let $\eta=(\kappa_0)_*\widehat\lambda^\varphi$. Then $\kappa_0$ is a strict isomorphism from $S^\varphi$, with the measure
$\widehat\lambda^\varphi$, to $\chi$, with the measure $\eta$.

*The equilibrium measure.* Let $F_0=-h_0\,b_0/\rho_0$. This is a smooth function on $N$. Let $\eta'$ be a Borel probability measure on $N$
that is preserved by $\chi$. Its image under $\kappa_0^{-1}$ is preserved by $S^\varphi$. Since $\varphi$ has a positive lower bound,
{prf:ref}`cor-invariant-measures-of-special-flows-and-entropy` gives a probability measure $\nu$ on $\mathbb{T}^2$ that is preserved by
$T_A$ such that this image is $\widehat\nu^\varphi$ and has the entropy $h_\nu(T_A)/\int\varphi\,d\nu$ for $S^\varphi$. Isomorphic flows
have the same entropy ({prf:ref}`prop-rules-for-the-entropy-of-a-measurable-flow`(2)), so

$$
h_{\eta'}(\chi)=\frac{h_\nu(T_A)}{\int\varphi\,d\nu} .
$$

For $\eta'=\eta$ we have $\nu=\lambda$. The substitution $s=\sigma_x(r)$, with $ds=\rho(x,r)\,dr$, gives

$$
\int_0^{\varphi(x)}F_0(\kappa_0(x,s))\,ds=\int_0^1F_0(q(x,r))\,\rho(x,r)\,dr=-h_0\int_0^1b(r)\,dr=-h_0
$$

for every $x$, because $\tilde b=b$ on $[0,1)$. Hence $\int F_0\,d\eta'=-h_0/\int\varphi\,d\nu$ and

$$
h_{\eta'}(\chi)+\int F_0\,d\eta'=\frac{h_\nu(T_A)-h_0}{\int\varphi\,d\nu} .
$$

This is at most $0$, because $\lambda$ is a measure of maximal entropy of $T_A$ ({prf:ref}`cor-haar-measure-has-maximal-entropy`), and it is
$0$ for $\eta'=\eta$. So $\eta$ is an equilibrium measure of $F_0$. The flow $S^\varphi$ is ergodic because $T_A$ is
({prf:ref}`thm-ergodicity-of-special-flows`(2)), so $\eta$ is ergodic for $\chi$ ({prf:ref}`prop-strict-isomorphisms-of-flows`(1)). The
matrix $A$ has an eigenvalue of absolute value greater than $1$, so $h_0>0$ by {prf:ref}`thm-haar-entropy-of-toral-endomorphisms`, and
$h_\eta(\chi)=h_0/\int\varphi\,d\lambda>0$.

*The conclusion for $t=1$.* We apply {prf:ref}`thm-equilibrium-measures-of-flows-on-three-manifolds` to $\chi$, $F_0$, and $\eta$. In case
(b) the function $(z,w)\mapsto e_1(w)$ would be an eigenfunction of the flow on $W\times\mathbb{T}$ for the eigenvalue $2\pi/c\neq0$. Its
composition with isomorphisms modulo null sets would be an eigenfunction of $S^\varphi$ for the same eigenvalue, in contradiction to (1). So
case (a) holds, and $\chi_1$ and $S^\varphi_1$ are isomorphic to a two-sided Bernoulli shift whose base is a standard Borel space. Its
entropy is $h_{\widehat\lambda^\varphi}(S^\varphi_1)$ ({prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`), and this is
$h_0/\int\varphi\,d\lambda$ ({prf:ref}`thm-entropy-of-special-flows`). By {prf:ref}`thm-ornstein` it is isomorphic to every other Bernoulli
shift of this kind with the same entropy.

*The other times.* Let $t>0$. The function $\varphi/t$ satisfies the hypotheses of the theorem, and the map $(x,s)\mapsto(x,s/t)$ takes
$S^\varphi_t$ to the time map for the time $1$ of the special flow over $T_A$ under $\varphi/t$, and $\widehat\lambda^\varphi$ to
$\widehat\lambda^{\varphi/t}$. So the claim for $t$ follows from the case that has been proved. If $t<0$, then $S^\varphi_t$ is the inverse
of $S^\varphi_{-t}$. The inverse of a two-sided Bernoulli shift is isomorphic to the shift by the map $(x_i)\mapsto(x_{-i})$, so the claim
follows from {prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(1). The last claim of the theorem is the case $t=1$, because the
Bernoulli shift described there has the entropy $\log2$ ({prf:ref}`thm-entropy-of-bernoulli-shifts`).
:::

If $\varphi$ is a constant $c$, then the function $(x,s)\mapsto e^{2\pi is/c}$ is an eigenfunction of $S^\varphi$ for the eigenvalue
$2\pi/c$ ({prf:ref}`thm-eigenvalues-of-special-flows`(1)), and $S^\varphi$ is not weakly mixing. So the hypothesis on $\varphi$ cannot be
left out.

(sec-skew-products-with-suspension-flows)=
## Suspension flows in the fibre

If the fibre is a torus $\mathbb{T}^{m+1}$ with the suspension flow of a diffeomorphism $T$, then $P$ is a diffeomorphism of a torus. It is
a cross-section of a product of two special flows, and the other cross-section of this product is the product of $T$ and a Bernoulli shift.
In this way properties of $T$ become properties of a K-automorphism.

:::{prf:theorem} Kakutani equivalence with the product of a Bernoulli shift
:label: thm-skew-products-and-products-with-a-bernoulli-shift

Let $A\in M_2(\mathbb{Z})$ be a hyperbolic matrix with $\det A=1$ or $\det A=-1$, and let $\varphi\colon\mathbb{T}^2\to(0,\infty)$ be a
smooth function for which there is no continuous function $h\colon\mathbb{T}^2\to\mathbb{R}$ with $\varphi=\int\varphi\,d\lambda+h\circ
T_A-h$. Let $m\geq1$, let $T$ be a smooth diffeomorphism of $\mathbb{T}^m$ that preserves $\lambda$ and is ergodic for $\lambda$, let $I$ be
a suspension path of $T$ that preserves $\lambda$, and let $L$ be the suspension flow of $T$ along $I$ on $\mathbb{T}^{m+1}$. The map

$$
P(x,w)=\bigl(T_A(x),\,L_{\varphi(x)}(w)\bigr)\qquad(x\in\mathbb{T}^2,\ w\in\mathbb{T}^{m+1})
$$

of $\mathbb{T}^{m+3}$ has the following properties for the measure $\lambda$.

1. It is a K-automorphism.
1. Its entropy is $h_\lambda(P)=h_\lambda(T_A)+h_\lambda(T)\int\varphi\,d\lambda$.
1. Let $V$ be a two-sided Bernoulli shift whose base is a standard Borel space and whose entropy is $h_\lambda(T_A)/\int\varphi\,d\lambda$.
   Then $V\times T$ is ergodic, and $P$ and $V\times T$ are Kakutani equivalent.
:::

:::{prf:proof}
The measure $\lambda$ on $\mathbb{T}^{m+3}$ is $\lambda\otimes\lambda$ ({prf:ref}`prop-properties-of-the-torus`(3)). Let $\sigma$ be the
special flow over $T$ under the constant function $1$, on $Y_1=\mathbb{T}^m\times[0,1)$ with the probability measure $\widehat\lambda^1$. By
{prf:ref}`prop-suspension-on-a-torus-as-a-special-flow` there is a Borel isomorphism $\kappa\colon Y_1\to\mathbb{T}^{m+1}$ that takes
$\widehat\lambda^1$ to $\lambda$ and satisfies $\kappa\circ\sigma_t=L_t\circ\kappa$ for all $t$, and $L$ is ergodic for $\lambda$.

(1) The flow $L$ is continuous and has bounded speed by {prf:ref}`lem-flows-of-fields-have-bounded-speed`(3), and it preserves $\lambda$. So
the claim follows from {prf:ref}`cor-kolmogorov-skew-products-and-cohomology`(2).

(2) By {prf:ref}`thm-entropy-of-special-flows` the entropy of $\sigma$ is $h_\lambda(T)$, and by
{prf:ref}`prop-rules-for-the-entropy-of-a-measurable-flow`(2) this is the entropy of $L$. The claim is the formula of
{prf:ref}`cor-entropy-of-skew-products-with-a-flow`.

(3) Let $S^\varphi$ be the special flow over $T_A$ under $\varphi$, on the space $Y$ with the measure $\widehat\lambda^\varphi$. Let
$P'(x,y)=(T_A(x),\sigma_{\varphi(x)}(y))$ on $\mathbb{T}^2\times Y_1$. The map $(x,y)\mapsto(x,\kappa(y))$ is an isomorphism from $P'$ to
$P$, for the product measures. By (1) and {prf:ref}`thm-kolmogorov-automorphisms-are-mixing` $P$ is ergodic, so $P'$ is ergodic
({prf:ref}`prop-ergodicity-under-isomorphism`). By {prf:ref}`thm-ergodicity-of-special-flows`(2) the special flow over $P'$ under the
function $(x,y)\mapsto\varphi(x)$ is ergodic. By {prf:ref}`prop-products-of-special-flows-with-flows` it is strictly isomorphic to the flow
with the time maps $S^\varphi_t\times\sigma_t$ on $Y\times Y_1$. So this flow is ergodic for
$\widehat\lambda^\varphi\otimes\widehat\lambda^1$ ({prf:ref}`prop-strict-isomorphisms-of-flows`(1)); a constant factor of the measure plays
no role. Now {prf:ref}`cor-cross-sections-of-a-product-of-special-flows`, with $S=T_A$, $f=\varphi$, $R=T$, and $g=1$, shows that $P'$ and
$S^\varphi_1\times T$ are ergodic and Kakutani equivalent.

By {prf:ref}`thm-special-flow-over-a-toral-automorphism-is-bernoulli`(2) $S^\varphi_1$ is isomorphic to $V$. So $S^\varphi_1\times T$ is
isomorphic to $V\times T$ ({prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(2)), and $V\times T$ is ergodic
({prf:ref}`prop-ergodicity-under-isomorphism`). By {prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(3) $P$ is Kakutani equivalent to
$P'$, and $S^\varphi_1\times T$ is Kakutani equivalent to $V\times T$. Kakutani equivalence is transitive
({prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`), so $P$ is Kakutani equivalent to $V\times T$.
:::

If $T$ has the entropy $0$, then $V\times T$ is not a K-automorphism, because it has the factor $T$ of entropy zero
({prf:ref}`cor-factors-of-kolmogorov-automorphisms`(1)). So a K-automorphism can be Kakutani equivalent to a map that is not one.

The next proposition describes the skew products as diffeomorphisms of tori. For a square matrix $A$ and $k\geq1$ let $A\oplus1_k$ be the
block diagonal matrix with the blocks $A$ and the unit matrix with $k$ rows.

:::{prf:proposition} Smooth and real-analytic skew products on tori
:label: prop-real-analytic-skew-products-over-toral-automorphisms

Let $d,m\geq1$, let $A\in M_d(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$, and let $\varphi\colon\mathbb{T}^d\to\mathbb{R}$ be smooth. Let
$L$ be the suspension flow of a diffeomorphism $T\in\operatorname{Diff}^\infty(\mathbb{T}^m)$ along a suspension path $I$, and for
$s\in\mathbb{R}$ let

$$
P_s(x,w)=\bigl(T_A(x),\,L_{s\varphi(x)}(w)\bigr)\qquad(x\in\mathbb{T}^d,\ w\in\mathbb{T}^{m+1}).
$$

1. We have $P_s\in\operatorname{Diff}^\infty(\mathbb{T}^{d+m+1})$, the matrix of $P_s$ is $A\oplus1_{m+1}$, and
   $P_s^{-1}(y,w)=\bigl(T_A^{-1}(y),L_{-s\varphi(T_A^{-1}(y))}(w)\bigr)$. The maps $P_s$ with $0\leq s\leq1$ form a smooth isotopy from
   $T_A\times\mathrm{id}$ to $P_1$. If $I$ preserves $\lambda$, then every $P_s$ preserves $\lambda$, and the isotopy is one in
   $\operatorname{Diff}^\infty(\mathbb{T}^{d+m+1},\lambda)$.
1. If $\varphi$ and $I$ are real-analytic, then $P_s\in\operatorname{Diff}^\omega(\mathbb{T}^{d+m+1})$ for every $s$, and the isotopy in (1)
   is real-analytic.
1. Let $\varphi$ be a trigonometric polynomial, and let $Q$ be the holomorphic function on $\mathbb{C}^d$ with $Q(x)=\varphi(\pi(x))$ for
   $x\in\mathbb{R}^d$. Let $(F,G)$ be an entire family of lifts on $\mathbb{T}^m$ with one parameter and the matrix $1$, with $F(0,z)=z$ for
   all $z\in\mathbb{C}^m$ and with $f_{r+1}=f_r\circ f_1$ for the diffeomorphisms $f_r$ of the family with $r\in\mathbb{R}$. Let $T=f_1$ and
   $I(r)=f_r$. For $a\in\mathbb{C}$ and $(z,r)\in\mathbb{C}^m\times\mathbb{C}$ let $\Lambda(a,(z,r))=\bigl(F(r+a,G(r,z)),r+a\bigr)$, as in
   {prf:ref}`prop-entire-suspension-paths`(3). The maps

   $$
     \begin{aligned}
     (s,(x,\zeta))&\mapsto\bigl(Ax,\Lambda(sQ(x),\zeta)\bigr),\\
     (s,(y,\zeta))&\mapsto\bigl(A^{-1}y,\Lambda(-sQ(A^{-1}y),\zeta)\bigr),
     \end{aligned}
   $$

   with $s\in\mathbb{C}$, $x,y\in\mathbb{C}^d$, and $\zeta\in\mathbb{C}^{m+1}$, form an entire family of lifts on $\mathbb{T}^{d+m+1}$ with
   one parameter and the matrix $A\oplus1_{m+1}$. For $s\in\mathbb{R}$ its diffeomorphism is $P_s$.
:::

:::{prf:proof}
(1) Let $X_t$ be the lift of $L_t$ of {prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`(1). The map $(t,\zeta)\mapsto X_t(\zeta)$ is
smooth on $\mathbb{R}\times\mathbb{R}^{m+1}$, and $X_t(\zeta+k)=X_t(\zeta)+k$ for $k\in\mathbb{Z}^{m+1}$
({prf:ref}`prop-flows-of-divergence-free-fields`(1)). So the maps

$$
\widehat P_s(x,\zeta)=\bigl(Ax,X_{s\varphi(\pi(x))}(\zeta)\bigr),\qquad\widehat P'_s(y,\zeta)=\bigl(A^{-1}y,X_{-s\varphi(\pi(A^{-1}y))}(\zeta)\bigr)
$$

depend smoothly on $s$ and the point of $\mathbb{R}^{d+m+1}$. They are inverse to each other, because the $X_t$ form a flow. The map
$\widehat P_s$ is a lift of $P_s$ with the matrix $A\oplus1_{m+1}$, and $\widehat P'_s$ is a lift of the map in the formula for $P_s^{-1}$.
So $P_s$ is bijective with this inverse, and both are smooth ({prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(1)). The map $(s,p)\mapsto
P_s(p)$ is smooth on $\mathbb{R}\times\mathbb{T}^{d+m+1}$, and $P_0=T_A\times\mathrm{id}$. So the $P_s$ form a smooth isotopy
({prf:ref}`prop-isotopies-and-isotopy-classes`(1)). If $I$ preserves $\lambda$, then all $L_t$ preserve $\lambda$
({prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`(3)). The map $T_A$ preserves $\lambda$
({prf:ref}`thm-toral-endomorphisms-and-haar-measure`), so $P_s$ preserves $\lambda=\lambda\otimes\lambda$ by {prf:ref}`prop-skew-products`.

(2) In this case $(t,\zeta)\mapsto X_t(\zeta)$ is real-analytic ({prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`(3)), and so are the
maps $(s,p)\mapsto\widehat P_s(p)$ and $(s,p)\mapsto\widehat P'_s(p)$ ({prf:ref}`prop-rules-for-real-analytic-functions`(2)). The claim
follows from {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4).

(3) By {prf:ref}`prop-entire-suspension-paths`(1) $I$ is a suspension path of $T$, and by {prf:ref}`prop-entire-suspension-paths`(3)
$\Lambda$ is holomorphic, $\Lambda(0,\cdot)=\mathrm{id}$, $\Lambda(a,\Lambda(b,\cdot))=\Lambda(a+b,\cdot)$, and
$\Lambda(a,\zeta+k)=\Lambda(a,\zeta)+k$ for $k\in\mathbb{Z}^{m+1}$; the points $\Lambda(a,\zeta)$ are real for real $a$ and $\zeta$; and
$\Lambda(a,\cdot)$ is a lift of $L_a$ for $a\in\mathbb{R}$. The function $Q$ is $\mathbb{Z}^d$-periodic, and it has real values on
$\mathbb{R}^d$. So the two maps are holomorphic and satisfy (b) and (c) of {prf:ref}`def-entire-family-of-lifts` for $A\oplus1_{m+1}$. If
the second map is applied to $(s,(y,\zeta))$ and then the first one with the same $s$, the result is
$\bigl(y,\Lambda(sQ(A^{-1}y),\Lambda(-sQ(A^{-1}y),\zeta))\bigr)=(y,\zeta)$, and the same computation in the other order gives (a). For
$s\in\mathbb{R}$ the first map is a lift of $P_s$.
:::

(sec-kolmogorov-diffeomorphisms-and-trees)=
## K-automorphisms of the five-dimensional torus and trees

The last result combines the skew products with the diffeomorphisms $T_{\mathcal{T}}$ of $\mathbb{T}^2$ that
{prf:ref}`thm-analytic-interpolation-of-circular-systems` assigns to the trees $\mathcal{T}$ on $\mathbb{N}$ of unbounded height. Each of
them is the end of a real-analytic suspension path $r\mapsto f^{\mathcal{T}}_r$, whose lifts and inverse lifts are given by an entire family
$(\Phi^{\mathcal{T}},\Psi^{\mathcal{T}})$. The theorem needs parameters of word systems, which can be chosen one after the other
({prf:ref}`def-parameters-of-word-systems`), two spacers, lower bounds $M_n$ for the numbers of repetitions, for example $M_n=0$, and a
finite list of decorations.

:::{prf:corollary} Real-analytic K-automorphisms of the five-torus and trees
:label: cor-analytic-kolmogorov-diffeomorphisms-of-a-tree

Let $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$, let $h=\log\frac{3+\sqrt5}2$, let $0<\varepsilon<\frac12$, and for $x\in\mathbb{T}^2$ let

$$
\varphi(x)=\frac h{\log2}+\varepsilon\,(\cos2\pi x_1+\cos2\pi x_2) .
$$

In the situation of {prf:ref}`thm-analytic-interpolation-of-circular-systems`, let the two-sided Bernoulli shift $V$ on
$\{0,1\}^{\mathbb{Z}}$ whose base gives the measure $\frac12$ to both points, with $\beta(z)=z_0$, be one of the given decorations. For
$\mathcal{T}\in\mathrm{Tr}_\infty$ let $L^{\mathcal{T},+}$ be the suspension flow of $T_{\mathcal{T}}$ along $r\mapsto f^{\mathcal{T}}_r$,
let $L^{\mathcal{T},-}$ be the suspension flow of $T_{\mathcal{T}}^{-1}$ along $r\mapsto f^{\mathcal{T}}_{-r}$, and let

$$
\begin{aligned}
P^+_{\mathcal{T}}(x,w)&=\bigl(T_A(x),L^{\mathcal{T},+}_{\varphi(x)}(w)\bigr),\\
P^-_{\mathcal{T}}(x,w)&=\bigl(T_A(x),L^{\mathcal{T},-}_{\varphi(x)}(w)\bigr)
\end{aligned}
\qquad(x\in\mathbb{T}^2,\ w\in\mathbb{T}^3).
$$

1. The maps $P^+_{\mathcal{T}}$ and $P^-_{\mathcal{T}}$ belong to $\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda)$. Each of them is the
   end of a real-analytic isotopy in $\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda)$ that starts at $T_A\times\mathrm{id}$.
1. The maps $P^+_{\mathcal{T}}$ and $P^-_{\mathcal{T}}$ are K-automorphisms for $\lambda$, and their entropy is $h$.
1. The following are equivalent: (a) the tree $\mathcal{T}$ has an infinite branch; (b) $P^+_{\mathcal{T}}$ and $P^-_{\mathcal{T}}$ are
   isomorphic modulo null sets; (c) $P^+_{\mathcal{T}}$ and $P^-_{\mathcal{T}}$ are Kakutani equivalent.
1. There are entire families of lifts $(F^+_{\mathcal{T}},G^+_{\mathcal{T}})$ and $(F^-_{\mathcal{T}},G^-_{\mathcal{T}})$ on $\mathbb{T}^5$
   without parameters and with the matrix $A\oplus1_3$, for all $\mathcal{T}\in\mathrm{Tr}_\infty$, whose diffeomorphisms are
   $P^+_{\mathcal{T}}$ and $P^-_{\mathcal{T}}$, such that the following holds. If $\mathcal{T}_j\to\mathcal{T}$ in $\mathrm{Tr}_\infty$,
   then every partial derivative of any order of $F^\pm_{\mathcal{T}_j}$ and of $G^\pm_{\mathcal{T}_j}$ converges to that of
   $F^\pm_{\mathcal{T}}$ and of $G^\pm_{\mathcal{T}}$, uniformly on $\{\zeta\in\mathbb{C}^5:|\operatorname{Im}\zeta_i|\leq R\text{ for all
   }i\}$ for every $R>0$. In particular the maps $\mathcal{T}\mapsto P^+_{\mathcal{T}}$ and $\mathcal{T}\mapsto P^-_{\mathcal{T}}$ from
   $\mathrm{Tr}_\infty$ to $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$ are continuous.
:::

:::{prf:proof}
By {prf:ref}`ex-cat-map` and {prf:ref}`thm-haar-entropy-of-toral-endomorphisms` the matrix $A$ is hyperbolic with $\det A=1$ and
$h_\lambda(T_A)=h$. Since $\frac{3+\sqrt5}2>2$, we have $\varphi\geq h/\log2-2\varepsilon>1-2\varepsilon>0$. Moreover
$\int\varphi\,d\lambda=h/\log2$ and $\varphi(0)=h/\log2+2\varepsilon$. So by {prf:ref}`prop-fibre-times-and-cohomology`(1) there is no
continuous function $g$ on $\mathbb{T}^2$ with $\varphi=\int\varphi\,d\lambda+g\circ T_A-g$. By
{prf:ref}`thm-analytic-interpolation-of-circular-systems`(2) and {prf:ref}`prop-reversal-of-a-suspension-path`(1), $r\mapsto
f^{\mathcal{T}}_r$ and $r\mapsto f^{\mathcal{T}}_{-r}$ are real-analytic suspension paths of $T_{\mathcal{T}}$ and of $T_{\mathcal{T}}^{-1}$
that preserve $\lambda$. By {prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(1) $T_{\mathcal{T}}$ and $T_{\mathcal{T}}^{-1}$
are ergodic, and $h_\lambda(T_{\mathcal{T}})=0$. Hence also $h_\lambda(T_{\mathcal{T}}^{-1})=0$
({prf:ref}`thm-measure-entropy-of-the-inverse`).

(1) The function $\varphi$ is real-analytic, so this is {prf:ref}`prop-real-analytic-skew-products-over-toral-automorphisms`(1) and (2) with
$d=m=2$.

(2) This is {prf:ref}`thm-skew-products-and-products-with-a-bernoulli-shift`(1) and (2).

(3) Suppose (a), and write $T=T_{\mathcal{T}}$. By {prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(2) $T$ and $T^{-1}$ are
isomorphic. By {prf:ref}`prop-suspensions-of-isomorphic-automorphisms` the special flows over $T$ and over $T^{-1}$ under the constant
function $1$ are strictly isomorphic. By {prf:ref}`prop-suspension-on-a-torus-as-a-special-flow`(2) there is a strict isomorphism from
$L^{\mathcal{T},+}$ to $L^{\mathcal{T},-}$, that is, a measure-preserving Borel isomorphism $\Theta\colon W_0\to W_0'$ between conull Borel
subsets of $\mathbb{T}^3$ that are invariant under the respective flows, with $\Theta\circ
L^{\mathcal{T},+}_t=L^{\mathcal{T},-}_t\circ\Theta$ on $W_0$ for all $t\in\mathbb{R}$. The map $(x,w)\mapsto(x,\Theta(w))$ from
$\mathbb{T}^2\times W_0$ to $\mathbb{T}^2\times W_0'$ is an isomorphism from $P^+_{\mathcal{T}}$ to $P^-_{\mathcal{T}}$, because

$$
\bigl(T_A(x),\Theta(L^{\mathcal{T},+}_{\varphi(x)}(w))\bigr)
=\bigl(T_A(x),L^{\mathcal{T},-}_{\varphi(x)}(\Theta(w))\bigr)\qquad(x\in\mathbb{T}^2,\ w\in W_0).
$$

So (b) holds. K-automorphisms are ergodic ({prf:ref}`thm-kolmogorov-automorphisms-are-mixing`), so (b) implies (c) by
{prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(3).

Suppose (c). The entropy of $V$ is $\log2=h/\int\varphi\,d\lambda$ ({prf:ref}`thm-entropy-of-bernoulli-shifts`). By
{prf:ref}`thm-skew-products-and-products-with-a-bernoulli-shift`(3) $P^+_{\mathcal{T}}$ is Kakutani equivalent to $V\times T_{\mathcal{T}}$,
and $P^-_{\mathcal{T}}$ is Kakutani equivalent to $V\times T_{\mathcal{T}}^{-1}$. The exchange of the coordinates is an isomorphism from
$V\times T_{\mathcal{T}}$ to $T_{\mathcal{T}}\times V$, and from $V\times T_{\mathcal{T}}^{-1}$ to $T_{\mathcal{T}}^{-1}\times V$. So
$T_{\mathcal{T}}\times V$ and $T_{\mathcal{T}}^{-1}\times V$ are ergodic ({prf:ref}`prop-ergodicity-under-isomorphism`), and they are
Kakutani equivalent by {prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(3) and
{prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`. The decoration $V$ is admissible
({prf:ref}`prop-examples-of-admissible-decorations`(2)). So (a) holds by {prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(3)
with $V'=V$.

(4) For $\mathcal{T}\in\mathrm{Tr}_\infty$ let $\Phi^+_{\mathcal{T}}=\Phi^{\mathcal{T}}$ and $\Psi^+_{\mathcal{T}}=\Psi^{\mathcal{T}}$, and
let $\Phi^-_{\mathcal{T}}(r,z)=\Phi^{\mathcal{T}}(-r,z)$ and $\Psi^-_{\mathcal{T}}(r,z)=\Psi^{\mathcal{T}}(-r,z)$ for $r\in\mathbb{C}$ and
$z\in\mathbb{C}^2$. These are entire families of lifts with one parameter and the matrix $1$. Their diffeomorphisms are $f^{\mathcal{T}}_r$
and $f^{\mathcal{T}}_{-r}$, which form suspension paths, so they satisfy the conditions of {prf:ref}`prop-entire-suspension-paths`. Let
$Q(x)=h/\log2+\varepsilon(\cos2\pi x_1+\cos2\pi x_2)$ for $x\in\mathbb{C}^2$, let

$$
\Lambda^\pm_{\mathcal{T}}(a,(z,r))=\bigl(\Phi^\pm_{\mathcal{T}}(r+a,\Psi^\pm_{\mathcal{T}}(r,z)),\,r+a\bigr)\qquad(a,r\in\mathbb{C},\
z\in\mathbb{C}^2),
$$

and for $x,y\in\mathbb{C}^2$ and $\zeta\in\mathbb{C}^3$ let

$$
F^\pm_{\mathcal{T}}(x,\zeta)=\bigl(Ax,\Lambda^\pm_{\mathcal{T}}(Q(x),\zeta)\bigr),\qquad
G^\pm_{\mathcal{T}}(y,\zeta)=\bigl(A^{-1}y,\Lambda^\pm_{\mathcal{T}}(-Q(A^{-1}y),\zeta)\bigr).
$$

By {prf:ref}`prop-real-analytic-skew-products-over-toral-automorphisms`(3) with $s=1$ these are entire families of lifts without parameters
and with the matrix $A\oplus1_3$, and their diffeomorphisms are $P^\pm_{\mathcal{T}}$.

Let $\mathcal{T}_j\to\mathcal{T}$. By {prf:ref}`thm-analytic-interpolation-of-circular-systems`(5)
$\Phi^\pm_{\mathcal{T}_j}\to\Phi^\pm_{\mathcal{T}}$ and $\Psi^\pm_{\mathcal{T}_j}\to\Psi^\pm_{\mathcal{T}}$ uniformly on compact subsets of
$\mathbb{C}\times\mathbb{C}^2$. If continuous maps $g_j$ and $h_j$ between Euclidean spaces converge uniformly on compact sets to $g$ and
$h$, then $g_j\circ h_j\to g\circ h$ uniformly on every compact set $K$. For the sets $h_j(K)$ with $j\geq1$ and $h(K)$ lie in one compact
set, on which $g_j\to g$ uniformly and $g$ is uniformly continuous. So $F^\pm_{\mathcal{T}_j}\to F^\pm_{\mathcal{T}}$ and
$G^\pm_{\mathcal{T}_j}\to G^\pm_{\mathcal{T}}$ uniformly on compact subsets of $\mathbb{C}^5$. The matrix of all $F^\pm_{\mathcal{T}_j}$ and
of $F^\pm_{\mathcal{T}}$ is $A\oplus1_3$, so the differences $F^\pm_{\mathcal{T}_j}-F^\pm_{\mathcal{T}}$ are $\mathbb{Z}^5$-periodic. The
same holds for the maps $G^\pm$, with the matrix $(A\oplus1_3)^{-1}$, because (a) and (b) of {prf:ref}`def-entire-family-of-lifts` give
$G(z+(A\oplus1_3)n)=G(z)+n$ for $n\in\mathbb{Z}^5$. Every point of the set $\{|\operatorname{Im}\zeta_i|\leq R+1\text{ for all }i\}$ differs
by an element of $\mathbb{Z}^5$ from a point of its compact subset where $0\leq\operatorname{Re}\zeta_i\leq1$ for all $i$. So the
convergence is uniform on this set. For $\zeta$ with $|\operatorname{Im}\zeta_i|\leq R$ the polydisc with the centre $\zeta$ and all radii
$1$ lies in it, and {prf:ref}`thm-cauchy-inequalities-polydisc`(3) gives the uniform convergence of all partial derivatives on
$\{|\operatorname{Im}\zeta_i|\leq R\text{ for all }i\}$.

At real points this shows that $P^\pm_{\mathcal{T}_j}\to P^\pm_{\mathcal{T}}$ in the $C^\infty$ topology
({prf:ref}`prop-smooth-topology-on-maps-of-tori`(2)). Since $\mathrm{Tr}_\infty$ is a subspace of a countable product of discrete spaces, it
is metrizable, and the maps $\mathcal{T}\mapsto P^\pm_{\mathcal{T}}$ are continuous.
:::

% history

Katok studied in 1980 the skew products in which the base is a smooth Anosov diffeomorphism that preserves a smooth measure and the fibre is
a compact manifold with a smooth ergodic flow ((1), p. 291 of {cite}`Katok1980`). His theorem gives the K-property if a cohomological
equation for the function has no solution (pp. 291–292 of {cite}`Katok1980`). For the hyperbolic automorphisms of tori this means that the
function is not cohomologous to a constant by a continuous function (Remark 1, p. 292 of {cite}`Katok1980`). It is enough that the sum of
the values of the function along one periodic orbit is not the product of the period and the mean (Remark 2, p. 292 of {cite}`Katok1980`).
The condition $\varphi(0)\neq\int\varphi\,d\lambda$ in {prf:ref}`cor-kolmogorov-skew-products-and-cohomology` is of this kind. The maps of
{prf:ref}`lem-stable-and-unstable-maps-of-a-skew-product` and the way around a quadrangle are in his proof (Section 2, pp. 293–297 of
{cite}`Katok1980`). He writes that his approach modifies one of Brin for group extensions of Anosov diffeomorphisms (p. 291 of
{cite}`Katok1980`). The last step of the proof uses a theorem of Sinai, by which a set of entropy zero is, up to a null set, a union of
leaves of the contracting foliation, and also one of leaves of the expanding foliation (p. 298 of {cite}`Katok1980`). The aim was to find
smooth K-automorphisms that are not Bernoulli: this holds if the function is positive and the flow in the fibre is not loosely Bernoulli
(Corollary, p. 292 of {cite}`Katok1980`). This notion is taken from Feldman's article of 1976 on K-automorphisms and a problem of Kakutani
{cite:p}`Feldman1976`.

In 1973 Ornstein and Weiss proved that the geodesic flow of a compact surface of constant negative curvature is Bernoulli, and Ratner
{cite:p}`Ratner1974` treated in 1974 the Anosov flows with equilibrium measures of Hölder continuous functions. They are Bernoulli flows or
products of a Bernoulli flow with a flow of rotations (p. 1 of the arXiv version of {cite}`LedrappierLimaSarig2016`). Ledrappier, Lima, and
Sarig extended this statement to the flows of vector fields of class $C^{1+\beta}$ with $\beta>0$ and without zeros on compact manifolds of
dimension three, with the ergodic components of positive entropy (Theorem 1.1, p. 2 of the arXiv version of
{cite}`LedrappierLimaSarig2016`). This is {prf:ref}`thm-equilibrium-measures-of-flows-on-three-manifolds`. That Bernoulli shifts with the
same entropy are isomorphic is Ornstein's theorem of 1970 {cite:p}`Ornstein1970`, which is Theorem 4.28 in the book of Walters (p. 105 of
{cite}`Walters1982`). The formula for the entropy of a special flow is due to Abramov {cite:p}`Abramov1959`; it is also in the chapter of
Cornfeld and Sinai on entropy (Theorem 2.1, p. 39 of {cite}`CornfeldSinai1989Entropy`). Special flows and the equivalence relation that is
named after Kakutani are in his paper of 1943 {cite:p}`Kakutani1943`.

Gerber and Kunde used Katok's construction in a preprint of 2023, over an Anosov diffeomorphism of $\mathbb{T}^2$ and with the suspension
flows of smooth diffeomorphisms of $\mathbb{T}^2$ in the fibre (Section 7.1, pp. 30–32 of the arXiv version of {cite}`GerberKunde2023`).
They proved that the pairs of isomorphic, and the pairs of Kakutani equivalent, smooth K-automorphisms of $\mathbb{T}^5$ form complete
analytic sets (Corollary C, p. 7 of the arXiv version of {cite}`GerberKunde2023`). The comparison of two cross-sections of a product flow in
{prf:ref}`thm-skew-products-and-products-with-a-bernoulli-shift` is their Proposition 28, which they base partly on an argument of Thouvenot
(p. 33 of the arXiv version of {cite}`GerberKunde2023`). There the function is so close to a constant that the special flow is an Anosov
flow, and the Bernoulli property of its time maps comes from the alternative of Anosov and a theorem of Bunimovich {cite:p}`Bunimovich1974`,
as they explain (p. 33 of the arXiv version of {cite}`GerberKunde2023`). The choice of the mean of $\varphi$, which gives the special flow
the entropy $\log2$, is also from this work ((7.2), p. 30 of the arXiv version of {cite}`GerberKunde2023`). Gerber and Kunde call the
extension of their results on K-automorphisms to the real-analytic setting an open problem (p. 4 of the arXiv version of
{cite}`GerberKunde2023`).

The real-analytic diffeomorphisms of {prf:ref}`cor-analytic-kolmogorov-diffeomorphisms-of-a-tree` are from a preprint of Lupini, which has
not been refereed (Theorem 1.1, p. 2, Section 6, pp. 24–27, and Remark 8.2, p. 33 of {cite}`LupiniFiveTorus2026`). The direct proof of the
K-property on this page, with the test of finite partitions in the far future and the Fourier coefficient of the time around a rectangle,
follows this preprint (Section 6.1, pp. 25–26 of {cite}`LupiniFiveTorus2026`), and so does the use of the theorem of Ledrappier, Lima, and
Sarig for a time change of the suspension of the automorphism (Section 6.2, p. 26 of {cite}`LupiniFiveTorus2026`). The preprint works with
the function of {prf:ref}`cor-analytic-kolmogorov-diffeomorphisms-of-a-tree`. The formulation of
{prf:ref}`thm-kolmogorov-skew-products-with-flow-fibres` for Lipschitz functions and hyperbolic automorphisms of tori of all dimensions uses
the same argument.
