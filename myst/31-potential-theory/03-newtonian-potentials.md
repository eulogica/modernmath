(sec-newtonian-potentials)=
# Newtonian potentials and Green functions

In space, the potential of a point charge is a multiple of $1/|x|$. It is harmonic away from the charge, and the potential of a charge that is spread with density $f$ is the superposition of the potentials of its parts. This gives a solution of Poisson's equation $-\Delta u=f$ on the whole space by an integral. The same is true in every dimension, with
the Newtonian kernel in place of $1/(4\pi|x|)$. In an open set $\Omega$ one adds to the potential of a point a harmonic function such that the sum is zero on the boundary. The result is the Green function of $\Omega$. It gives the solution of $-\Delta u=f$ in $\Omega$, $u=0$ on $\partial\Omega$ as an integral over $\Omega$. For balls and half-spaces it is known explicitly.

For example, a uniform mass on a sphere attracts a point outside the sphere as if the mass were at the centre, and it does not attract a point inside.

This page contains:

* the Newtonian kernel ({prf:ref}`def-newtonian-kernel`, {prf:ref}`lem-newtonian-kernel`, and {prf:ref}`thm-fundamental-solution`);
* Newtonian potentials and Poisson's equation on the whole space ({prf:ref}`def-newtonian-potential`, {prf:ref}`thm-newtonian-potential`, and {prf:ref}`prop-newtonian-potential-infinity`), and the potentials of spheres and balls ({prf:ref}`prop-potential-sphere-ball`);
* the local form of the weak solutions of Poisson's equation ({prf:ref}`thm-poisson-weak-solutions`);
* Green functions of bounded open sets ({prf:ref}`def-green-function`, {prf:ref}`prop-green-function-properties`, and {prf:ref}`thm-green-function-solution`);
* the Green functions of balls ({prf:ref}`thm-green-function-ball` and {prf:ref}`cor-green-representation-ball`) and half-spaces ({prf:ref}`thm-green-function-half-space`).

**Conventions.** The conventions of [](#sec-harmonic-functions) are in force. In particular $\Omega\subseteq\mathbb{R}^n$ is open and not empty, and $\omega_n$ is the volume of the unit ball. For an integer $k\ge0$ we write $C^k_c(\Omega)$ for the $k$ times continuously differentiable functions with compact support in $\Omega$. Let $f$ and $u$ be locally integrable
functions on $\Omega$. We say that $-\Delta u=f$ *weakly* in $\Omega$ if
$$
\int_\Omega u\,\Delta\varphi\,dx=-\int_\Omega f\varphi\,dx\qquad\text{for all test functions }\varphi\text{ on }\Omega.
$$
If $u\in C^2(\Omega)$, this holds if and only if $-\Delta u=f$ almost everywhere, by integration by parts and {prf:ref}`lem-fundamental-lemma-calculus-variations`. If $u\in H^1(\Omega)$, it says that $\int_\Omega\nabla u\cdot\nabla\varphi\,dx=\int_\Omega f\varphi\,dx$ for all test functions.

Let $F$ be a continuously differentiable map from $\mathbb{R}^n\setminus\{0\}$ to $\mathbb{R}^n$ that vanishes outside a bounded set. For $\varepsilon>0$ we have
$$
\int_{\{|x|>\varepsilon\}}\operatorname{div}F\,dx=-\frac1\varepsilon\int_{\partial B(0,\varepsilon)}F(x)\cdot x\,d\sigma(x).
$$
To see this, we multiply $F$ by a smooth function that is $0$ near $0$ and $1$ outside $B(0,\varepsilon/2)$, and apply the divergence formula ({prf:ref}`prop-surface-measure`) in $B(0,\varepsilon)$ and the fact that the integral of the divergence over $\mathbb{R}^n$ is $0$.

## The Newtonian kernel

:::{prf:definition} Newtonian kernel
:label: def-newtonian-kernel

For $r>0$ let
$$
\gamma(r)=\frac{r^{2-n}}{n(n-2)\omega_n}\quad\text{if }n\ne2,\qquad\gamma(r)=-\frac1{2\pi}\log r\quad\text{if }n=2.
$$
The *Newtonian kernel* is the function $G(x)=\gamma(|x|)$ on $\mathbb{R}^n\setminus\{0\}$.
:::

For $n=3$ we have $G(x)=\frac1{4\pi|x|}$, and for $n=1$ we have $G(x)=-\frac12|x|$; in this case we also set $G(0)=0$. In all dimensions $\gamma'(r)=-\frac1{n\omega_n}r^{1-n}$, so $\gamma$ is strictly decreasing.

:::{prf:lemma} Properties of the Newtonian kernel
:label: lem-newtonian-kernel

1. The function $G$ is harmonic in $\mathbb{R}^n\setminus\{0\}$, and $\nabla G(x)=-\dfrac{x}{n\omega_n|x|^n}$.
1. For $\varepsilon>0$ the flux of $\nabla G$ through the sphere $\partial B(0,\varepsilon)$ is $\displaystyle\int_{\partial B(0,\varepsilon)}\nabla G(x)\cdot\frac x\varepsilon\,d\sigma(x)=-1$.
1. The functions $G$ and $\nabla G$ are locally integrable on $\mathbb{R}^n$, and $\nabla G$ is the weak gradient of $G$ on $\mathbb{R}^n$.

:::

:::{prf:proof}
(1) By {prf:ref}`lem-laplacian-radial`, $G$ is harmonic, and $\nabla G(x)=\gamma'(|x|)\,x/|x|$.

(2) On the sphere we have $\nabla G(x)\cdot\frac x\varepsilon=-\frac1{n\omega_n\varepsilon^{n-1}}$, and the sphere has measure $n\omega_n\varepsilon^{n-1}$.

(3) In polar coordinates the integrals of $|G|$ and $|\nabla G|$ over $B(0,R)$ are $n\omega_n\int_0^R|\gamma(r)|r^{n-1}\,dr$ and $\int_0^R1\,dr$, which are finite. Let $\varphi$ be a test function on $\mathbb{R}^n$. We apply the formula in the conventions to $F=G\varphi e_i$, where $e_i$ is the $i$th unit vector, and get
$$
\int_{\{|x|>\varepsilon\}}G\,\partial_i\varphi\,dx=-\int_{\{|x|>\varepsilon\}}\varphi\,\partial_iG\,dx-\frac1\varepsilon\int_{\partial B(0,\varepsilon)}G\varphi\,x_i\,d\sigma.
$$
The last term is at most $|\gamma(\varepsilon)|\,n\omega_n\varepsilon^{n-1}\sup|\varphi|$, which tends to $0$ as $\varepsilon\to0$.
:::

:::{prf:theorem} Fundamental solution of the Laplace operator
:label: thm-fundamental-solution

Let $\varphi\in C^2_c(\mathbb{R}^n)$. For all $x\in\mathbb{R}^n$ we have
$$
\varphi(x)=-\int_{\mathbb{R}^n}G(x-y)\,\Delta\varphi(y)\,dy.
$$
:::

:::{prf:proof}
As $G$ is even, we may assume $x=0$, by a translation. Away from $0$ we have $\operatorname{div}(G\nabla\varphi-\varphi\nabla G)=G\Delta\varphi$ by {prf:ref}`lem-newtonian-kernel`(1), so the formula in the conventions gives
$$
\int_{\{|y|>\varepsilon\}}G\,\Delta\varphi\,dy=-\int_{\partial B(0,\varepsilon)}G\,\nabla\varphi\cdot\frac y\varepsilon\,d\sigma(y)+\int_{\partial B(0,\varepsilon)}\varphi\,\nabla G\cdot\frac y\varepsilon\,d\sigma(y).
$$
The first term on the right is at most $|\gamma(\varepsilon)|\,n\omega_n\varepsilon^{n-1}\sup|\nabla\varphi|$ and tends to $0$. In the second term $\nabla G\cdot\frac y\varepsilon=-\frac1{n\omega_n\varepsilon^{n-1}}$, so this term is $-M_\varphi(0,\varepsilon)$, which tends to $-\varphi(0)$. The left-hand side tends to the integral over $\mathbb{R}^n$, because $G$ is locally integrable.
:::

## Newtonian potentials

:::{prf:definition} Newtonian potential
:label: def-newtonian-potential

Let $f$ be an integrable function on $\mathbb{R}^n$ that vanishes almost everywhere outside a bounded set. The *Newtonian potential* of $f$ is the function
$$
Nf(x)=\int_{\mathbb{R}^n}G(x-y)\,f(y)\,dy.
$$
For an integrable function $f$ on a bounded open set $\Omega$ we write $Nf$ for the Newtonian potential of the extension of $f$ by zero.
:::

The integral converges absolutely for almost all $x$. In fact let $f$ vanish almost everywhere outside $B(0,R)$. The integral of $|G(x-y)f(y)|$ over all $x\in B(0,r)$ and $y\in\mathbb{R}^n$ is at most $\|f\|_1\int_{B(0,r+R)}|G|\,dz$, which is finite by {prf:ref}`lem-newtonian-kernel`(3). So $Nf$ is defined almost everywhere, and it is locally integrable.

:::{prf:theorem} Poisson's equation on the whole space
:label: thm-newtonian-potential

Let $f$ be an integrable function on $\mathbb{R}^n$ that vanishes almost everywhere outside a bounded set.

1. We have $-\Delta(Nf)=f$ weakly in $\mathbb{R}^n$. The function $Nf$ is weakly differentiable, with $\nabla(Nf)(x)=\int_{\mathbb{R}^n}\nabla G(x-y)f(y)\,dy$ for almost all $x$.
1. If $f$ is bounded, then $Nf$ is defined everywhere and continuously differentiable, and the formula in (1) holds for all $x$.
1. If $f\in C^k_c(\mathbb{R}^n)$ with $k\ge1$, then $Nf\in C^{k+1}(\mathbb{R}^n)$, and $-\Delta(Nf)(x)=f(x)$ for all $x\in\mathbb{R}^n$.
1. If $f$ vanishes almost everywhere on an open set $U$, then $Nf$ is defined everywhere on $U$ and harmonic in $U$.

:::

:::{prf:proof}
(1) For a test function $\varphi$ Fubini's theorem and {prf:ref}`thm-fundamental-solution` give
$$
\int Nf\,\Delta\varphi\,dx=\int f(y)\int G(x-y)\,\Delta\varphi(x)\,dx\,dy=-\int f\varphi\,dy.
$$
In the same way {prf:ref}`lem-newtonian-kernel`(3) for the test functions $\varphi(\cdot+y)$ gives $\int Nf\,\partial_i\varphi\,dx=-\int\varphi(x)\int\partial_iG(x-y)f(y)\,dy\,dx$.

(2) Let $f$ vanish almost everywhere outside $B(0,R)$, and let $r>0$. For $x\in B(0,r)$ the integrals of $G(x-y)f(y)$ and $\partial_iG(x-y)f(y)$ do not change if we replace $G$ and $\partial_iG$ by $0$ outside $B(0,r+R)$. So on $B(0,r)$ the two functions are convolutions of an integrable function $k$ with the bounded function $f$. Such a convolution is
defined everywhere and continuous, because $|(k*f)(x)-(k*f)(x')|\le\sup|f|\,\|k(\cdot+x-x')-k\|_1$, and translations are continuous in $L^1$. So $u=Nf$ and its weak gradient $V$ have continuous representatives. The functions $\varrho_\varepsilon*u$ converge to $u$, and their gradients $\varrho_\varepsilon*V$ converge to $V$, uniformly on compact sets as
$\varepsilon\to0$. So $u$ is continuously differentiable with gradient $V$.

(3) We have $Nf(x)=\int G(z)f(x-z)\,dz$. As $G$ is locally integrable and $f\in C^1_c(\mathbb{R}^n)$, we may differentiate under the integral and get $\partial_i(Nf)=N(\partial_if)$. By (2) the right-hand side is continuously differentiable, so $Nf\in C^2(\mathbb{R}^n)$. By (1) $-\Delta(Nf)=f$ almost everywhere, and hence everywhere, since both sides are
continuous. For $k\ge2$ the claim follows by induction from $\partial_i(Nf)=N(\partial_if)$.

(4) Let $\overline B(z,2r)\subseteq U$. For $x\in B(z,r)$ and $y\notin U$ we have $|x-y|\ge r$. So the function $G(x-y)$ of $x\in B(z,r)$ and its derivatives are bounded, uniformly for the $y$ in a bounded set outside $U$. Hence we may differentiate under the integral, and $Nf$ is harmonic in $B(z,r)$ by {prf:ref}`lem-newtonian-kernel`(1).
:::

:::{prf:proposition} Behaviour at infinity and uniqueness
:label: prop-newtonian-potential-infinity

Let $f$ be an integrable function on $\mathbb{R}^n$ that vanishes almost everywhere outside $B(0,R)$.

1. If $n\ge3$, then $|Nf(x)|\le\gamma(|x|-R)\,\|f\|_1$ for $|x|>R$. In particular $Nf(x)\to0$ as $|x|\to\infty$.
1. If $n=2$, then $Nf(x)-G(x)\int f\,dy\to0$ as $|x|\to\infty$.
1. Let $f\in C^1_c(\mathbb{R}^n)$. If $n\ge3$, then $Nf$ is the only function $u\in C^2(\mathbb{R}^n)$ with $-\Delta u=f$ and $u(x)\to0$ as $|x|\to\infty$. If $n=2$, then $Nf$ is the only function $u\in C^2(\mathbb{R}^2)$ with $-\Delta u=f$ and $u(x)-G(x)\int f\,dy\to0$ as $|x|\to\infty$.

:::

:::{prf:proof}
Let $|x|>R$ and $|y|<R$. Then $|x|-R\le|x-y|\le|x|+R$, and $\gamma$ is decreasing. This gives (1). For $n=2$ we get
$$
|G(x-y)-G(x)|=\frac1{2\pi}\Bigl|\log\frac{|x-y|}{|x|}\Bigr|\le\frac1{2\pi}\log\frac{|x|}{|x|-R},
$$
and this bound tends to $0$ as $|x|\to\infty$. We multiply by $f(y)$ and integrate, and get (2).

(3) By {prf:ref}`thm-newtonian-potential`(3) and by (1) and (2) the function $Nf$ has the properties. The difference of two functions with these properties is harmonic in $\mathbb{R}^n$ and tends to $0$ at infinity. So it is bounded, and it is constant by {prf:ref}`thm-liouville-harmonic`. Hence it is $0$.
:::

:::{prf:proposition} Potentials of spheres and balls
:label: prop-potential-sphere-ball

Let $z\in\mathbb{R}^n$ and $R>0$.

1. The mean of the function $y\mapsto G(x-y)$ over the sphere $\partial B(z,R)$ is $\gamma(|x-z|)$ if $|x-z|\ge R$, and $\gamma(R)$ if $|x-z|\le R$.
1. We have
   $$
   \int_{B(z,R)}G(x-y)\,dy=
   \begin{cases}
   \omega_nR^n\,\gamma(|x-z|)&\text{if }|x-z|\ge R,\\[2pt]
   \omega_nR^n\,\gamma(R)+\dfrac{R^2-|x-z|^2}{2n}&\text{if }|x-z|\le R.
   \end{cases}
   $$

:::

:::{prf:proof}
We may assume $z=0$.

(1) Let $m(x)$ be the mean. If $|x|>R$, then $y\mapsto G(x-y)$ is harmonic in a neighbourhood of $\overline B(0,R)$, and $m(x)=G(x)$ by the mean value property ({prf:ref}`thm-mean-value-property`). For $|x|<R$ we may differentiate under the integral, so $m$ is harmonic in $B(0,R)$. As the surface measure is invariant under orthogonal maps, $m(x)$ depends only
on $|x|$. So $m(x)=M_m(0,|x|)=m(0)=\gamma(R)$, again by the mean value property.

Now let $|x|=R$, and let $x_k=t_kx$ with $0<t_k<1$ and $t_k\to1$. For $y\in\partial B(0,R)$ we have $|x-x_k|=R-|x_k|\le|x_k-y|$, and hence $|x-y|\le2|x_k-y|$. So $G(x_k-y)\le\gamma(|x-y|/2)$, because $\gamma$ is decreasing. The functions $G(x_k-y)$ of $y\in\partial B(0,R)$ are at least $\gamma(2R)$, they converge to $G(x-y)$ for $y\ne x$, and their means
are $\gamma(R)$. By Fatou's lemma $G(x-y)$ is integrable over the sphere, and so is $\gamma(|x-y|/2)$, which is a multiple of $G(x-y)$ if $n\ne2$, and $G(x-y)$ plus a constant if $n=2$. So dominated convergence gives $m(x)=\gamma(R)$.

(2) In polar coordinates the integral is $\int_0^Rn\omega_ns^{n-1}m_s(x)\,ds$, where $m_s(x)$ is the mean of $G(x-y)$ over the sphere $\partial B(0,s)$. For $|x|\ge R$ the claim follows from (1). Let $\rho=|x|\le R$. By (1) the integral is
$$
h(\rho)=\omega_n\rho^n\gamma(\rho)+\int_\rho^Rn\omega_ns^{n-1}\gamma(s)\,ds.
$$
We have $h(R)=\omega_nR^n\gamma(R)$ and $h'(\rho)=\omega_n\rho^n\gamma'(\rho)=-\frac\rho n$, and the claim follows. For $\rho=0$ it holds by continuity.
:::

By (1) the potential of a uniform mass on a sphere is outside the sphere the same as if the mass were at the centre, and it is constant inside. The function in (2) is the Newtonian potential of the function $f=1$ on $B(z,R)$. It is continuously differentiable on $\mathbb{R}^n$, but its second derivatives have jumps on the sphere $\partial B(z,R)$, because $-\Delta(Nf)$ is
$1$ inside and $0$ outside. So in {prf:ref}`thm-newtonian-potential`(2) we cannot expect that $Nf$ is twice continuously differentiable.

:::{prf:theorem} Weak solutions of Poisson's equation
:label: thm-poisson-weak-solutions

Let $u$ and $f$ be locally integrable functions on $\Omega$ with $-\Delta u=f$ weakly in $\Omega$.

1. If $\Omega$ is bounded and $f$ is integrable, then there is a harmonic function $h$ in $\Omega$ with $u=Nf+h$ almost everywhere in $\Omega$.
1. If $f$ is bounded on every compact subset of $\Omega$, then $u$ is equal almost everywhere to a continuously differentiable function on $\Omega$.
1. If $f\in C^k(\Omega)$ with $k\ge1$, then $u$ is equal almost everywhere to a function in $C^{k+1}(\Omega)$ that satisfies $-\Delta u=f$ everywhere in $\Omega$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-newtonian-potential`(1) the function $u-Nf$ satisfies $\int_\Omega(u-Nf)\Delta\varphi\,dx=0$ for all test functions $\varphi$ on $\Omega$. So Weyl's lemma ({prf:ref}`thm-weyl-lemma`) gives the claim.

(2) and (3). Let $B$ be a ball with $\overline B\subseteq\Omega$, and let $\eta$ be a test function on $\Omega$ with $\eta=1$ on $B$. Then $\eta f$, extended by zero, vanishes outside a bounded set, and it is bounded in (2) and in $C^k_c(\mathbb{R}^n)$ in (3). As in (1) there is a harmonic function $h$ in $B$ with $u=N(\eta f)+h$ almost everywhere in $B$. So the claims
hold in $B$, by {prf:ref}`thm-newtonian-potential` and {prf:ref}`cor-harmonic-smooth`. Two continuous functions that are equal almost everywhere on an open set are equal there, so the functions for different balls fit together.
:::

In particular let $\Omega$ be bounded and $f\in L^2(\Omega)$. Then the weak solution $u\in g+H^1_0(\Omega)$ of the Dirichlet problem $-\Delta u=f$ in $\Omega$, $u=g$ on $\partial\Omega$ ({prf:ref}`thm-dirichlet-problem`) is the sum of the Newtonian potential of $f$ and a harmonic function in $\Omega$.

## Green functions

:::{prf:definition} Green function
:label: def-green-function

Let $\Omega$ be bounded. For every $x\in\Omega$ let there be a function $h_x\in C(\overline\Omega)$ that is harmonic in $\Omega$, with $h_x(y)=G(x-y)$ for all $y\in\partial\Omega$. Then we say that $\Omega$ *has a Green function*, and the *Green function* of $\Omega$ is
$$
G_\Omega(x,y)=G(x-y)-h_x(y)\qquad\text{for }x\in\Omega\text{ and }y\in\overline\Omega\setminus\{x\}.
$$
The function $h_x$ is unique by {prf:ref}`cor-classical-comparison`.
:::

If the Dirichlet problem for the Laplace operator on $\Omega$ has a solution for all continuous boundary values, then $\Omega$ has a Green function. [](#sec-perron-method) treats the sets with this property.

:::{prf:example} Intervals
:label: ex-green-function-interval

Let $n=1$ and $\Omega=(a,b)$. The harmonic functions in $\Omega$ are the affine functions, and
$$
G_\Omega(x,y)=\frac{(\min(x,y)-a)\,(b-\max(x,y))}{b-a}.
$$
In fact for fixed $x$ the right-hand side is a continuous function of $y\in[a,b]$ that is zero at $a$ and $b$ and affine on $[a,x]$ and $[x,b]$. Its slope is $\frac{b-x}{b-a}$ on the first interval and $-\frac{x-a}{b-a}$ on the second one, so the slope drops by $1$ at $x$, as the slope of $G(x-y)=-\frac12|x-y|$ does. Hence its difference to $G(x-y)$ is affine on $[a,b]$.
:::

:::{prf:proposition} Properties of Green functions
:label: prop-green-function-properties

Let $\Omega$ be a bounded open set that has a Green function.

1. For $x\in\Omega$ the function $G_\Omega(x,\cdot)$ is continuous on $\overline\Omega\setminus\{x\}$, harmonic in $\Omega\setminus\{x\}$, and $0$ on $\partial\Omega$.
1. We have $G_\Omega(x,y)\ge0$ for all $x,y\in\Omega$ with $x\ne y$. More precisely, $G_\Omega(x,y)>0$ if $x$ and $y$ belong to the same connected component of $\Omega$, and $G_\Omega(x,y)=0$ if they do not.
1. We have $G_\Omega(x,y)\le\gamma(|x-y|)-\gamma(d)$, where $d$ is the diameter of $\Omega$. If $n\ge3$, then moreover $G_\Omega(x,y)\le G(x-y)$.
1. We have $G_\Omega(x,y)=G_\Omega(y,x)$ for all $x,y\in\Omega$ with $x\ne y$.
1. For all $\varphi\in C^2_c(\Omega)$ and $x\in\Omega$ we have $\varphi(x)=-\int_\Omega G_\Omega(x,y)\,\Delta\varphi(y)\,dy$.

:::

:::{prf:proof}
Claim (1) follows from the definition. We use the weak maximum principle ({prf:ref}`thm-weak-maximum-principle`) in the following form. If $w$ is harmonic in a bounded open set $U$, and for every $\varepsilon>0$ the set $\{x\in U:w(x)\le-\varepsilon\}$ is compact, then $w\ge0$. In fact the set $V=\{x\in U:w(x)<-\varepsilon\}$ is open, its closure is
contained in $U$, and $w=-\varepsilon$ on its boundary, so $w\ge-\varepsilon$ in $V$, and $V$ is empty.

(3) For $y\in\partial\Omega$ we have $h_x(y)=\gamma(|x-y|)\ge\gamma(d)$, because $\gamma$ is decreasing. So $h_x\ge\gamma(d)$ in $\Omega$ by the maximum principle. If $n\ge3$, then $\gamma(d)>0$.

(2) For $n=1$ the claim follows from {prf:ref}`ex-green-function-interval`, applied to the components of $\Omega$: if $y$ is in a component that does not contain $x$, then $G(x-\cdot)$ is affine on this component, so it is equal to $h_x$ there. Let $n\ge2$. As $G(x-y)\to\infty$ for $y\to x$, and $G_\Omega(x,\cdot)$ is continuous on $\overline\Omega\setminus\{x\}$ and $0$
on $\partial\Omega$, the maximum principle applies to $G_\Omega(x,\cdot)$ in $\Omega\setminus\{x\}$, and $G_\Omega(x,\cdot)\ge0$. On a component of $\Omega$ that does not contain $x$ the function $G_\Omega(x,\cdot)$ is harmonic, and it is $0$ on the boundary of the component. So it is $0$ there. Let $D$ be the component that contains $x$. The set $D\setminus\{x\}$ is connected.
If $G_\Omega(x,\cdot)$ is $0$ at a point of this set, then it is $0$ on the whole set by the strong maximum principle ({prf:ref}`thm-strong-maximum-principle`), but it tends to $\infty$ at $x$.

(4) First we show that for fixed $y\in\Omega$ the function $x\mapsto h_x(y)$ is harmonic in $\Omega$. For $x,x'\in\Omega$ the maximum principle gives $|h_x-h_{x'}|\le\sup_{\zeta\in\partial\Omega}|G(x-\zeta)-G(x'-\zeta)|$ on $\overline\Omega$, so $h_x(y)$ is continuous in $(x,y)\in\Omega\times\overline\Omega$. Let $\overline B(x,r)\subseteq\Omega$, and let $k(y)$ be the mean of
$h_{x'}(y)$ over all $x'\in B(x,r)$. The function $k$ is continuous on $\overline\Omega$, and by Fubini's theorem it has the mean value property on all closed balls in $\Omega$. So it is harmonic in $\Omega$ by {prf:ref}`thm-mean-value-converse`. For $y\in\partial\Omega$ it is the mean of the harmonic function $G(\cdot-y)$ over $B(x,r)$, which is $G(x-y)=h_x(y)$. Hence $k=h_x$ by
{prf:ref}`cor-classical-comparison`. So for fixed $y$ the continuous function $x\mapsto h_x(y)$ has the mean value property on all closed balls in $\Omega$, and it is harmonic by {prf:ref}`thm-mean-value-converse`.

Now let $y\in\Omega$ be fixed. The function $w(x)=h_y(x)-h_x(y)$ is harmonic in $\Omega$, and $w(x)=G_\Omega(x,y)-G_\Omega(y,x)$ for $x\ne y$. By (2) we have $w(x)\ge-G_\Omega(y,x)$, and $G_\Omega(y,x)\to0$ as $x$ tends to $\partial\Omega$. So the maximum principle gives $w\ge0$. Hence $G_\Omega(x,y)\ge G_\Omega(y,x)$ for all $x\ne y$. We exchange $x$ and $y$ and get equality.

(5) As $h_x$ is harmonic, integration by parts gives $\int_\Omega h_x\,\Delta\varphi\,dy=0$. So the claim follows from {prf:ref}`thm-fundamental-solution`.
:::

:::{prf:theorem} Solution of Poisson's equation by the Green function
:label: thm-green-function-solution

Let $\Omega$ be a bounded open set that has a Green function.

1. Let $f$ be a bounded measurable function on $\Omega$. The function
   $$
   u(x)=\int_\Omega G_\Omega(x,y)\,f(y)\,dy\qquad\text{for }x\in\Omega
   $$
   is continuously differentiable in $\Omega$, and $u(x)\to0$ as $x$ tends to $\partial\Omega$. It is the only continuous function in $\Omega$ with this property and with $-\Delta u=f$ weakly in $\Omega$. If $f\in C^1(\Omega)$, then $u\in C^2(\Omega)$, and $-\Delta u=f$ everywhere in $\Omega$.
1. Let $f\in L^2(\Omega)$, and let $u\in H^1_0(\Omega)$ be the weak solution of $-\Delta u=f$ in $\Omega$, $u=0$ on $\partial\Omega$. Then $u(x)=\int_\Omega G_\Omega(x,y)\,f(y)\,dy$ for almost all $x\in\Omega$.

:::

:::{prf:proof}
(1) We have $u=Nf-H$ with $H(x)=\int_\Omega h_x(y)f(y)\,dy$. In the proof of {prf:ref}`prop-green-function-properties`(4) we have seen that $h_x(y)$ is continuous in $(x,y)\in\Omega\times\overline\Omega$ and harmonic in $x$. So $H$ is continuous and has the mean value property on all closed balls in $\Omega$, by Fubini's theorem, and it is harmonic by
{prf:ref}`thm-mean-value-converse`. By {prf:ref}`thm-newtonian-potential` the function $u$ is continuously differentiable and satisfies $-\Delta u=f$ weakly in $\Omega$. The last claim is {prf:ref}`thm-poisson-weak-solutions`(3).

For the boundary values let $K=\sup|f|$ and $\rho>0$. By {prf:ref}`prop-green-function-properties`(2) and (3)
$$
|u(x)|\le K\int_{B(0,\rho)}|G(z)-\gamma(d)|\,dz+K\int_{\{y\in\Omega:|x-y|\ge\rho\}}G_\Omega(x,y)\,dy.
$$
The first term is small if $\rho$ is small. For fixed $\rho$ the integrand in the second term is at most $\gamma(\rho)-\gamma(d)$, and for fixed $y$ it tends to $0$ as $x\to\partial\Omega$, because $G_\Omega(x,y)=G_\Omega(y,x)$. So the second term tends to $0$ by dominated convergence.

Let $v$ be another function with these properties. Then $u-v$ is continuous and $\int_\Omega(u-v)\Delta\varphi\,dx=0$ for all test functions $\varphi$, so $u-v$ is harmonic by {prf:ref}`thm-weyl-lemma`. It tends to $0$ at $\partial\Omega$, so $u=v$ by {prf:ref}`cor-classical-comparison`.

(2) First let $f$ be bounded, and let $u$ be as in (1). For $\varepsilon>0$ the function $v=(u-\varepsilon)^+$ vanishes outside a compact subset of $\Omega$, and it is in $H^1_0(\Omega)$ with $\nabla v=\nabla u$ on $\{u>\varepsilon\}$ and $\nabla v=0$ elsewhere ({prf:ref}`prop-positive-part-gradient` and {prf:ref}`prop-sobolev-zero-boundary`). By mollification we may use $v$ as a test function in
$\int_\Omega\nabla u\cdot\nabla v\,dx=\int_\Omega fv\,dx$. So $\int_\Omega|\nabla v|^2\,dx\le K\int_\Omega|u|\,dx$, and the functions $(u-\varepsilon)^+$ are bounded in $H^1_0(\Omega)$. They converge to $u^+$ uniformly as $\varepsilon\to0$, so $u^+\in H^1_0(\Omega)$, because a bounded sequence in this Hilbert space has a weakly convergent subsequence. The same holds for
$u^-=(-u)^+$. Hence $u\in H^1_0(\Omega)$, and $u$ is the weak solution by {prf:ref}`prop-weak-classical-solutions`(1).

Now let $f\in L^2(\Omega)$. By {prf:ref}`prop-green-function-properties` the numbers $\int_\Omega G_\Omega(x,y)\,dy=\int_\Omega G_\Omega(y,x)\,dy$ are at most a constant $C$ for all $x\in\Omega$. The Cauchy–Schwarz inequality gives
$$
\int_\Omega\Bigl(\int_\Omega G_\Omega(x,y)\,|f(y)|\,dy\Bigr)^2dx\le\int_\Omega C\int_\Omega G_\Omega(x,y)\,|f(y)|^2\,dy\,dx\le C^2\|f\|_2^2.
$$
So $f\mapsto\int_\Omega G_\Omega(\cdot,y)f(y)\,dy$ is a bounded operator on $L^2(\Omega)$. The map from $f$ to the weak solution is also bounded on $L^2(\Omega)$ ({prf:ref}`cor-poisson-equation`). The two operators are equal on the bounded functions, which are dense.
:::

## Balls and half-spaces

:::{prf:theorem} Green function of a ball
:label: thm-green-function-ball

Let $B=B(z,R)$. For $x,y\in\overline B$ let $[x,y]\ge0$ be the number with
$$
[x,y]^2=|x-y|^2+\frac{(R^2-|x-z|^2)(R^2-|y-z|^2)}{R^2}.
$$
Then $B$ has a Green function, and
$$
G_B(x,y)=\gamma(|x-y|)-\gamma([x,y])\qquad\text{for }x\in B\text{ and }y\in\overline B\setminus\{x\}.
$$
For $x\in B$ the function $G_B(x,\cdot)$ is continuously differentiable on $\overline B\setminus\{x\}$, and its derivative in the direction of the outward unit normal $\nu(y)=(y-z)/R$ at $y\in\partial B$ is $-P(x,y)$, where $P$ is the Poisson kernel of $B$.
:::

:::{prf:proof}
We may assume $z=0$. We have
$$
[x,y]^2=\frac{|x|^2|y|^2}{R^2}-2x\cdot y+R^2=\Bigl|\frac{|x|}R\,y-\frac R{|x|}\,x\Bigr|^2,
$$
where the last expression makes sense for $x\ne0$, and $[0,y]=R$. Let $x\in B$. For $x\ne0$ and $|y|\le R$ the point $\frac{|x|}Ry$ has norm less than $R$, and $\frac R{|x|}x$ has norm $R$. So $[x,y]>0$ for all $y\in\overline B$. Let $h_x(y)=\gamma([x,y])$. For $x\ne0$ this is $G\bigl(\frac{|x|}Ry-\frac R{|x|}x\bigr)$, a harmonic function of $y$ by
{prf:ref}`lem-laplacian-radial`(1), and $h_0=\gamma(R)$ is constant. So $h_x$ is harmonic in $B$ and continuous on $\overline B$, and for $|y|=R$ we have $[x,y]=|x-y|$ and $h_x(y)=G(x-y)$.

In fact $h_x$ is smooth in a neighbourhood of $\overline B$. The gradient of $[x,y]^2$ with respect to $y$ is $2(y-x)-2\frac{R^2-|x|^2}{R^2}y$. As $\gamma'(r)=-\frac1{n\omega_n}r^{1-n}$ and $[x,y]=|x-y|$ for $|y|=R$, the gradient of $G_B(x,\cdot)$ at $y\in\partial B$ is
$$
-\frac1{n\omega_n|x-y|^n}\Bigl((y-x)-(y-x)+\frac{R^2-|x|^2}{R^2}\,y\Bigr)=-\frac{R^2-|x|^2}{n\omega_nR^2|x-y|^n}\,y.
$$
Its product with $\nu(y)=y/R$ is $-\frac{R^2-|x|^2}{n\omega_nR|x-y|^n}=-P(x,y)$.
:::

For the unit disc in the complex plane we have $[x,y]=|1-\bar xy|$, so $G_B(x,y)=-\frac1{2\pi}\log\Bigl|\dfrac{x-y}{1-\bar xy}\Bigr|$.

:::{prf:corollary} Dirichlet problem for Poisson's equation on a ball
:label: cor-green-representation-ball

Let $B=B(z,R)$.

1. Let $f$ be a bounded function in $C^1(B)$, and let $g$ be a continuous function on $\partial B$. Then
   $$
   u(x)=\int_{\partial B}P(x,y)\,g(y)\,d\sigma(y)+\int_BG_B(x,y)\,f(y)\,dy
   $$
   is the only function in $C^2(B)\cap C(\overline B)$ with $-\Delta u=f$ in $B$ and $u=g$ on $\partial B$.
1. Let $u\in C^2(B)\cap C(\overline B)$ be such that $\Delta u$ is bounded in $B$. Then for all $x\in B$
   $$
   u(x)=\int_{\partial B}P(x,y)\,u(y)\,d\sigma(y)-\int_BG_B(x,y)\,\Delta u(y)\,dy.
   $$

:::

:::{prf:proof}
(1) By {prf:ref}`thm-poisson-integral` and {prf:ref}`thm-green-function-solution`(1) the function $u$ has these properties. The uniqueness is {prf:ref}`cor-classical-comparison`.

(2) Let $f=-\Delta u$, and let $v$ be the right-hand side. By the same theorems $v$ is continuous on $\overline B$ with $v=u$ on $\partial B$, and $-\Delta v=f$ weakly in $B$. So $u-v$ is harmonic by {prf:ref}`thm-weyl-lemma` and $0$ on $\partial B$. Hence $u=v$.
:::

:::{prf:example} Torsion function of a ball
:label: ex-torsion-function-ball

The function $u(x)=\frac1{2n}(R^2-|x-z|^2)$ satisfies $-\Delta u=1$ in $B=B(z,R)$ and $u=0$ on $\partial B$. So
$$
\int_BG_B(x,y)\,dy=\frac{R^2-|x-z|^2}{2n}\qquad\text{for all }x\in B.
$$
For $x=z$ and a function $u$ as in {prf:ref}`cor-green-representation-ball`(2) the formula there is
$$
u(z)=M_u(z,R)-\int_B\bigl(\gamma(|y-z|)-\gamma(R)\bigr)\,\Delta u(y)\,dy.
$$
It shows how much $u(z)$ differs from the mean of $u$ over the sphere.
:::

:::{prf:theorem} Green function of a half-space
:label: thm-green-function-half-space

Let $n\ge2$, let $H=\{x\in\mathbb{R}^n:x_n>0\}$, and let $x^*=(x_1,\dots,x_{n-1},-x_n)$. For $x\in H$ and $y\in\overline H\setminus\{x\}$ let
$$
G_H(x,y)=G(x-y)-G(x^*-y).
$$

1. The function $G_H(x,\cdot)$ is harmonic in $H\setminus\{x\}$, positive in this set, and $0$ on $\partial H$. We have $G_H(x,y)=G_H(y,x)$ for $x,y\in H$, $x\ne y$. The derivative of $G_H(x,\cdot)$ at $y\in\partial H$ in the direction of the outward normal $-e_n$ is $-K(x,y)$, where $K$ is the Poisson kernel of $H$.
1. Let $f$ be a bounded measurable function on $H$ that vanishes outside a bounded set, and let $g$ be a bounded continuous function on $\partial H$. The function
   $$
   u(x)=\int_{\partial H}K(x,y)\,g(y)\,dy+\int_HG_H(x,y)\,f(y)\,dy\qquad\text{for }x\in H,
   $$
   with the values $g$ on $\partial H$, is the only bounded function in $C(\overline H)$ with $u=g$ on $\partial H$ and $-\Delta u=f$ weakly in $H$. If $f\in C^1(H)$, then $u\in C^2(H)$, and $-\Delta u=f$ everywhere in $H$.

:::

:::{prf:proof}
(1) For $x\in H$ and $y\in\overline H$ we have $|x^*-y|^2=|x-y|^2+4x_ny_n=|x-y^*|^2$. So the function is symmetric, $0$ for $y_n=0$, and positive for $y\in H$, as $\gamma$ is strictly decreasing. By {prf:ref}`lem-newtonian-kernel`(1) it is harmonic in $y\in H\setminus\{x\}$. For $y_n=0$ the same lemma gives
$$
\partial_{y_n}G_H(x,y)=\frac{x_n-y_n}{n\omega_n|x-y|^n}+\frac{x_n+y_n}{n\omega_n|x^*-y|^n}=\frac{2x_n}{n\omega_n|x-y|^n}=K(x,y).
$$

(2) We extend $f$ by zero to $\mathbb{R}^n$. The integral over $H$ is $v(x)=Nf(x)-Nf(x^*)$. By {prf:ref}`thm-newtonian-potential` $v$ is continuous on $\mathbb{R}^n$, and it is $0$ on $\partial H$. The function $Nf$ is harmonic in $\{x_n<0\}$, so $x\mapsto Nf(x^*)$ is harmonic in $H$, and $-\Delta v=f$ weakly in $H$. By
{prf:ref}`prop-newtonian-potential-infinity` $v(x)\to0$ as $|x|\to\infty$; for $n=2$ we use $G(x)=G(x^*)$. So $v$ is bounded. With {prf:ref}`thm-poisson-half-space` we see that $u$ has the claimed properties. The difference of two functions with these properties is bounded and continuous on $\overline H$, $0$ on $\partial H$, and harmonic in $H$ by {prf:ref}`thm-weyl-lemma`. So it is $0$ by
{prf:ref}`thm-poisson-half-space`(3). The last claim is {prf:ref}`thm-poisson-weak-solutions`(3).
:::

% history

According to Gauss, Newton was the first to show that a homogeneous ball attracts the points
outside it as if its whole mass were at the centre {cite:p}`Gauss1813`. The equation $-\Delta u=f$
is called Poisson's equation after a paper of Poisson of 1813, as Kellogg reports
{cite:p}`Kellogg1929`. Kellogg also notes that the continuity of the density is not enough for the
existence of the second derivatives of the potential. The earlier proofs of the equation used
derivatives of the density. In his dissertation of 1882 on potential theory Hölder showed that at
a point $x$ it is enough to have $|f(y)-f(x)|\le A|y-x|^\mu$ for all $y$ near $x$, with positive
constants $A$ and $\mu$, and that the second derivatives are continuous in a region where this
holds for all pairs of points with the same constants {cite:p}`Hoelder1882`.

Green introduced the function that carries his name in his essay of 1828 {cite:p}`Green1828`. He
used it to express a potential inside a closed surface by its values on the surface. For the
existence of the function he argued with physics: it is the total potential inside a conducting
surface that is connected with the earth, when a unit charge is placed at the point $x$. The name
*potential* was used by Gauss in his memoir of 1840, where he computed the potential of a uniform
mass on a sphere and derived the mean value property of the potentials of masses outside the
sphere {cite:p}`Gauss1840`.

The statements about the Newtonian kernel and about the ball follow the book of Gilbarg and
Trudinger {cite:p}`GilbargTrudinger2001`, whose kernel has the opposite sign.

% formalisation-note

The results about the Newtonian kernel, its potentials, balls, and half-spaces are formalised in Tau Ceti, in the folders `FundamentalSolution`, `GreenFunction`, and `TorsionFunction` of `TauCeti/Analysis/PDE` (by the Tau Ceti contributors). There the kernel of the plane is treated separately, as a function on the complex numbers. Green functions
of general open sets are not in Tau Ceti.
