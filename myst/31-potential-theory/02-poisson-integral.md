(sec-poisson-integral)=
# The Poisson integral

A function that is continuous on a closed ball and harmonic in its interior is determined by its values on the sphere, and there is an explicit formula for it: its value at a point of the ball is a weighted mean of its values on the sphere, and the weight is the Poisson kernel. Conversely, for every continuous function on the sphere the formula gives a
function that is harmonic in the ball and has the given boundary values. So the Dirichlet problem for the Laplace operator can be solved on balls. Many properties of harmonic functions follow from this. A continuous function that is equal to its mean over arbitrarily small balls around each point is harmonic, the best constants in Harnack's inequality can be
read off from the kernel, and a bounded harmonic function has no isolated singularities in dimension at least $2$. There is a similar kernel for a half-space.

This page contains:

* the Poisson kernel of a ball ({prf:ref}`def-poisson-kernel` and {prf:ref}`lem-poisson-kernel`), the solution of the Dirichlet problem on a ball ({prf:ref}`thm-poisson-integral`), and the representation of harmonic functions by their boundary values ({prf:ref}`cor-poisson-representation`);
* the converse of the mean value property with small radii ({prf:ref}`thm-mean-value-small-radii`) and the reflection principle ({prf:ref}`prop-schwarz-reflection`);
* Harnack's inequality with the best constants ({prf:ref}`thm-harnack-sharp`);
* removable singularities ({prf:ref}`thm-removable-singularity`);
* the Poisson integral for a half-space ({prf:ref}`def-poisson-kernel-half-space`, {prf:ref}`lem-poisson-kernel-half-space`, and {prf:ref}`thm-poisson-half-space`).

**Conventions.** The conventions of [](#sec-harmonic-functions) are in force. In particular $\Omega\subseteq\mathbb{R}^n$ is open and not empty, $\omega_n$ is the volume of the unit ball, $\sigma$ is the surface measure of a sphere, and $M_u(x,r)$ and $A_u(x,r)$ are the means of $u$ over the sphere $\partial B(x,r)$ and over the ball $B(x,r)$. For a closed
set $F$ we write $C(F)$ for the continuous functions on $F$.

## The Dirichlet problem on a ball

:::{prf:definition} Poisson kernel, Poisson integral
:label: def-poisson-kernel

Let $B=B(z,R)$. The *Poisson kernel* of $B$ is the function
$$
P(x,y)=\frac{R^2-|x-z|^2}{n\omega_nR\,|x-y|^n}\qquad\text{for }y\in\partial B\text{ and }x\in\mathbb{R}^n\setminus\{y\}.
$$
For a bounded Borel function $g$ on $\partial B$ the *Poisson integral* of $g$ is the function
$$
P[g](x)=\int_{\partial B}P(x,y)\,g(y)\,d\sigma(y)\qquad\text{for }x\in B.
$$
:::

:::{prf:lemma} Properties of the Poisson kernel
:label: lem-poisson-kernel

Let $B=B(z,R)$.

1. We have $P(x,y)>0$ for $x\in B$ and $y\in\partial B$. For fixed $y\in\partial B$ the function $P(\cdot,y)$ is harmonic in $\mathbb{R}^n\setminus\{y\}$.
1. We have $\int_{\partial B}P(x,y)\,d\sigma(y)=1$ for all $x\in B$.
1. Let $y_0\in\partial B$ and $\delta>0$. For $x\in B$, $x\to y_0$ the values $P(x,y)$ tend to $0$ uniformly for $y\in\partial B$ with $|y-y_0|\ge\delta$.

:::

:::{prf:proof}
We may assume $z=0$, by a translation.

(1) The first claim is clear. For $|y|=R$ we have $|x|^2=|x-y|^2+2y\cdot(x-y)+R^2$, so
$$
n\omega_nR\,P(x,y)=-|x-y|^{2-n}-2\,\frac{y\cdot(x-y)}{|x-y|^n}.
$$
The first term is harmonic in $x$ by {prf:ref}`lem-laplacian-radial`. The quotient in the second term is equal to $\frac1{2-n}\,y\cdot\nabla_x|x-y|^{2-n}$ if $n\ne2$, and to $y\cdot\nabla_x\log|x-y|$ if $n=2$. So it is a combination of derivatives of a harmonic function, and it is harmonic by {prf:ref}`cor-harmonic-smooth`.

(2) Let $p(x)$ be the integral. By (1) we may differentiate under the integral, so $p$ is harmonic in $B$. For an orthogonal matrix $A$ we have $P(Ax,y)=P(x,A^{-1}y)$, and $\sigma$ is invariant under $A$, so $p(Ax)=p(x)$. Hence $p(x)$ depends only on $|x|$. For $0<|x|<R$ the mean value property ({prf:ref}`thm-mean-value-property`) gives
$p(x)=M_p(0,|x|)=p(0)$, and $p(0)=\frac{R^2}{n\omega_nR^{n+1}}\,n\omega_nR^{n-1}=1$.

(3) If $|x-y_0|<\delta/2$ and $|y-y_0|\ge\delta$, then $|x-y|\ge\delta/2$, and $P(x,y)\le\frac{R^2-|x|^2}{n\omega_nR(\delta/2)^n}$. The right-hand side tends to $0$ as $x\to y_0$.
:::

:::{prf:theorem} Dirichlet problem on a ball
:label: thm-poisson-integral

Let $B=B(z,R)$, let $g$ be a bounded Borel function on $\partial B$, and let $u=P[g]$.

1. The function $u$ is harmonic in $B$, and $\inf g\le u\le\sup g$.
1. If $g$ is continuous at $y_0\in\partial B$, then $u(x)\to g(y_0)$ as $x\in B$ tends to $y_0$.
1. If $g$ is continuous, then the function that is equal to $u$ in $B$ and to $g$ on $\partial B$ is continuous on $\overline B$. It is the only function in $C(\overline B)$ that is harmonic in $B$ and equal to $g$ on $\partial B$.

:::

:::{prf:proof}
(1) For $x$ in a compact subset of $B$ the derivatives of $P(x,y)$ with respect to $x$ are bounded, uniformly in $y\in\partial B$. So we may differentiate under the integral, and $u$ is harmonic by {prf:ref}`lem-poisson-kernel`(1). The bounds follow from {prf:ref}`lem-poisson-kernel`(1) and (2).

(2) Let $\varepsilon>0$, and let $\delta>0$ be such that $|g(y)-g(y_0)|\le\varepsilon$ for all $y\in\partial B$ with $|y-y_0|<\delta$. By {prf:ref}`lem-poisson-kernel`(2)
$$
\begin{aligned}
|u(x)-g(y_0)|&=\Bigl|\int_{\partial B}P(x,y)\bigl(g(y)-g(y_0)\bigr)\,d\sigma(y)\Bigr|\\
&\le\varepsilon+2\sup|g|\int_{\{|y-y_0|\ge\delta\}}P(x,y)\,d\sigma(y),
\end{aligned}
$$
and the last integral tends to $0$ as $x\to y_0$ by {prf:ref}`lem-poisson-kernel`(3).

(3) The continuity at the points of $\partial B$ follows from (2) and from the continuity of $g$. The uniqueness is {prf:ref}`cor-classical-comparison` for the operator $-\Delta$.
:::

:::{prf:corollary} Poisson representation formula
:label: cor-poisson-representation

Let $B=B(z,R)$, and let $u\in C(\overline B)$ be harmonic in $B$. Then
$$
u(x)=\int_{\partial B}P(x,y)\,u(y)\,d\sigma(y)\qquad\text{for all }x\in B.
$$
:::

:::{prf:proof}
This is the uniqueness in {prf:ref}`thm-poisson-integral`(3) for the restriction $g$ of $u$ to $\partial B$.
:::

For $x=z$ the formula is the mean value property.

:::{prf:example} The unit disc
:label: ex-poisson-disc

Let $n=2$, and let $B$ be the unit disc. With $x=(r\cos\varphi,r\sin\varphi)$ and $y=(\cos\psi,\sin\psi)$ the formula is
$$
u(x)=\frac1{2\pi}\int_0^{2\pi}\frac{1-r^2}{1-2r\cos(\varphi-\psi)+r^2}\,u(y)\,d\psi.
$$
For a natural number $k$ the function $r^k\cos(k\varphi)$ is the real part of $(x_1+ix_2)^k$. So it is harmonic, and it is the Poisson integral of the function $\cos(k\psi)$ on the unit circle. If the series $g(\psi)=\sum_{k\ge0}c_k\cos(k\psi)$ converges uniformly, then $P[g]=\sum_{k\ge0}c_kr^k\cos(k\varphi)$. This function can have an infinite Dirichlet integral
although $g$ is continuous: the function $h$ of {prf:ref}`ex-hadamard` is of this form.
:::

## Consequences

:::{prf:theorem} Mean value property with small radii
:label: thm-mean-value-small-radii

Let $u$ be a continuous function on $\Omega$. For every $x\in\Omega$ and $\varepsilon>0$ let there be an $r\in(0,\varepsilon)$ with $\overline B(x,r)\subseteq\Omega$ such that $u(x)=A_u(x,r)$ or $u(x)=M_u(x,r)$. Then $u$ is harmonic in $\Omega$.
:::

:::{prf:proof}
Let $\overline B\subseteq\Omega$ for a ball $B=B(z,R)$. By {prf:ref}`thm-poisson-integral` there is a function $v\in C(\overline B)$ that is harmonic in $B$ and equal to $u$ on $\partial B$. We show $u=v$ in $B$. Let $w=u-v$, let $m$ be the maximum of $w$ on $\overline B$, and suppose $m>0$. The set $E=\{x\in\overline B:w(x)=m\}$ is compact and contained in
$B$. Let $x$ be a point of $E$ whose distance from $z$ is as large as possible, and let $r>0$ with $\overline B(x,r)\subseteq B$ be as in the hypothesis. By the mean value property of $v$ ({prf:ref}`thm-mean-value-property`) we have $m=w(x)=A_w(x,r)$ or $m=w(x)=M_w(x,r)$. As $w\le m$ and $w$ is continuous, we get $w=m$ on the sphere
$\partial B(x,r)$ in both cases. But this sphere contains points whose distance from $z$ is greater than $|x-z|$, a contradiction. So $w\le0$. The same argument for $-u$ gives $w\ge0$.
:::

The continuity of $u$ is needed. For example, the function on $\mathbb{R}^n$ that is equal to $1$ for $x_1>0$, to $0$ for $x_1=0$, and to $-1$ for $x_1<0$ is equal to its mean over all sufficiently small balls around each point.

:::{prf:proposition} Schwarz reflection principle
:label: prop-schwarz-reflection

For $x\in\mathbb{R}^n$ let $x^*=(x_1,\dots,x_{n-1},-x_n)$. Let $x^*\in\Omega$ for all $x\in\Omega$. Let $u$ be a continuous function on $\{x\in\Omega:x_n\ge0\}$ that is harmonic in $\{x\in\Omega:x_n>0\}$ and $0$ on $\{x\in\Omega:x_n=0\}$. If we set $u(x)=-u(x^*)$ for $x\in\Omega$ with $x_n<0$, then $u$ is harmonic in $\Omega$.
:::

:::{prf:proof}
The extended function is continuous, because $u=0$ where $x_n=0$. It is harmonic in $\{x\in\Omega:x_n\ne0\}$ by {prf:ref}`lem-laplacian-radial`(1), so it has the mean value property ({prf:ref}`thm-mean-value-property`) for small balls around the points of this set. If $x_n=0$, then $A_u(x,r)=0=u(x)$ for all small $r$ by symmetry. So {prf:ref}`thm-mean-value-small-radii` applies.
:::

:::{prf:theorem} Harnack's inequality with the best constants
:label: thm-harnack-sharp

Let $u\ge0$ be harmonic in the ball $B(z,R)$, and let $r=|x-z|<R$. Then
$$
\frac{R^{n-2}(R-r)}{(R+r)^{n-1}}\,u(z)\le u(x)\le\frac{R^{n-2}(R+r)}{(R-r)^{n-1}}\,u(z).
$$
For every $r\in[0,R)$ the two constants cannot be improved.
:::

:::{prf:proof}
Let $r<s<R$. For $y\in\partial B(z,s)$ we have $s-r\le|x-y|\le s+r$, so the Poisson kernel $P_s$ of $B(z,s)$ satisfies
$$
\frac{s-r}{n\omega_ns\,(s+r)^{n-1}}\le P_s(x,y)=\frac{(s-r)(s+r)}{n\omega_ns\,|x-y|^n}\le\frac{s+r}{n\omega_ns\,(s-r)^{n-1}}.
$$
We multiply by $u(y)\ge0$ and integrate over $\partial B(z,s)$. By {prf:ref}`cor-poisson-representation` the integral in the middle is $u(x)$, and $\int_{\partial B(z,s)}u\,d\sigma=n\omega_ns^{n-1}u(z)$ by {prf:ref}`thm-mean-value-property`. For $s\to R$ we get the claim.

Let $e$ be a unit vector, let $y=z+Re$, and let $u=P(\cdot,y)$ for the Poisson kernel $P$ of $B(z,R)$. It is positive and harmonic in $B(z,R)$ by {prf:ref}`lem-poisson-kernel`, and $u(z)=\frac1{n\omega_nR^{n-1}}$. For $x=z+re$ we have $|x-y|=R-r$ and $u(x)=\frac{R+r}{n\omega_nR(R-r)^{n-1}}$, so there is equality on the right. For $x=z-re$ there is
equality on the left.
:::

For fixed $r$ the constants tend to $1$ as $R\to\infty$. This is another proof of Liouville's theorem ({prf:ref}`thm-liouville-harmonic`).

:::{prf:theorem} Removable singularities
:label: thm-removable-singularity

Let $n\ge2$ and $x_0\in\Omega$. For $r>0$ let $\Phi(r)=r^{2-n}$ if $n\ge3$, and $\Phi(r)=\log\frac1r$ if $n=2$. Let $u$ be a harmonic function in $\Omega\setminus\{x_0\}$ such that
$$
\frac{u(x)}{\Phi(|x-x_0|)}\to0\qquad\text{as }x\to x_0.
$$
Then there is a harmonic function in $\Omega$ that is equal to $u$ on $\Omega\setminus\{x_0\}$. The condition holds in particular if $u$ is bounded near $x_0$.
:::

:::{prf:proof}
Let $R>0$ with $\overline B(x_0,R)\subseteq\Omega$, and let $B=B(x_0,R)$. By {prf:ref}`thm-poisson-integral` there is a function $v\in C(\overline B)$ that is harmonic in $B$ and equal to $u$ on $\partial B$. Let $w=u-v$ on $\overline B\setminus\{x_0\}$. As $v$ is bounded and $\Phi(r)\to\infty$ for $r\to0$, we have $w(x)/\Phi(|x-x_0|)\to0$ as $x\to x_0$.

For $\varepsilon>0$ let $h(x)=\varepsilon\bigl(\Phi(|x-x_0|)-\Phi(R)\bigr)$. This function is harmonic in $\mathbb{R}^n\setminus\{x_0\}$ by {prf:ref}`lem-laplacian-radial`, it is $0$ on $\partial B$, and $h(x)/\Phi(|x-x_0|)\to\varepsilon$ as $x\to x_0$. So there is a number $\rho_0\in(0,R)$ such that $|w|\le h$ on $\partial B(x_0,\rho)$ for all $\rho\in(0,\rho_0)$. The
functions $\pm w-h$ are harmonic in the set $\{x:\rho<|x-x_0|<R\}$, continuous on its closure, and at most $0$ on its boundary. By the weak maximum principle ({prf:ref}`thm-weak-maximum-principle`) we have $|w|\le h$ in this set. For $\rho\to0$ we get $|w|\le h$ in $B\setminus\{x_0\}$, and for $\varepsilon\to0$ we get $w=0$. So $u=v$ in $B\setminus\{x_0\}$, and
$v$ extends $u$ to $x_0$.
:::

The condition is sharp, because $\Phi(|x-x_0|)$ itself is harmonic in $\mathbb{R}^n\setminus\{x_0\}$ and has no continuous extension to $x_0$. For $n=1$ the theorem fails: $|x|$ is bounded near $0$ and harmonic in $\mathbb{R}\setminus\{0\}$, but not in $\mathbb{R}$.

## The half-space

Let $n\ge2$ and $H=\{x\in\mathbb{R}^n:x_n>0\}$. We write points of $\mathbb{R}^n$ as $x=(x',x_n)$ with $x'\in\mathbb{R}^{n-1}$, and we identify $\partial H$ with $\mathbb{R}^{n-1}$ and its surface measure with the Lebesgue measure.

:::{prf:definition} Poisson kernel of the half-space
:label: def-poisson-kernel-half-space

Let $n\ge2$. The *Poisson kernel* of the half-space $H$ is the function

$$
K(x,y)=\frac{2x_n}{n\omega_n\,|x-y|^n}\qquad\text{for }x\in H\text{ and }y\in\partial H.
$$

For a bounded Borel function $g$ on $\partial H$ the *Poisson integral* of $g$ is $K[g](x)=\int_{\partial H}K(x,y)\,g(y)\,dy$ for $x\in H$.
:::

:::{prf:lemma} Properties of the kernel
:label: lem-poisson-kernel-half-space

1. The kernel $K$ is positive, and for fixed $y\in\partial H$ the function $K(\cdot,y)$ is harmonic in $H$.
1. We have $\int_{\partial H}K(x,y)\,dy=1$ for all $x\in H$.
1. For $y_0\in\partial H$ and $\delta>0$ the integral of $K(x,y)$ over $\{y\in\partial H:|y-y_0|\ge\delta\}$ tends to $0$ as $x\in H$ tends to $y_0$.

:::

:::{prf:proof}
(1) As $y_n=0$, the function $x_n|x-y|^{-n}$ is equal to $\frac1{2-n}\,\partial_{x_n}|x-y|^{2-n}$ if $n\ge3$, and to $\partial_{x_n}\log|x-y|$ if $n=2$. So it is a derivative of a harmonic function.

(2) First we compute an integral. In the half ball $B(0,1)\cap H$, which has the volume $\omega_n/2$, we substitute $x'=x_nt$ with $t\in\mathbb{R}^{n-1}$. The condition $|x|<1$ says that $x_n<(1+|t|^2)^{-1/2}$, and hence
$$
\frac{\omega_n}2=\int_{\mathbb{R}^{n-1}}\int_0^{(1+|t|^2)^{-1/2}}s^{n-1}\,ds\,dt=\frac1n\int_{\mathbb{R}^{n-1}}\frac{dt}{(1+|t|^2)^{n/2}}.
$$
For $x\in H$ the substitution $y=x'+x_nt$ gives
$$
\int_{\partial H}K(x,y)\,dy=\int_{\mathbb{R}^{n-1}}\frac{2x_n\,x_n^{n-1}}{n\omega_n\,x_n^n(1+|t|^2)^{n/2}}\,dt=\frac2{n\omega_n}\cdot\frac{n\omega_n}2=1.
$$

(3) For $|x-y_0|<\delta/2$ and $|y-y_0|\ge\delta$ we have $|x-y|\ge|y-y_0|/2$, so $K(x,y)\le\frac{2^{n+1}x_n}{n\omega_n}|y-y_0|^{-n}$. This function of $y$ is integrable over $\{y\in\partial H:|y-y_0|\ge\delta\}$, because $\partial H$ has dimension $n-1$, and the integral is a constant multiple of $x_n$.
:::

:::{prf:theorem} Dirichlet problem on the half-space
:label: thm-poisson-half-space

Let $n\ge2$, let $g$ be a bounded Borel function on $\partial H$, and let $u=K[g]$.

1. The function $u$ is harmonic in $H$, and $\inf g\le u\le\sup g$.
1. If $g$ is continuous at $y_0\in\partial H$, then $u(x)\to g(y_0)$ as $x\in H$ tends to $y_0$.
1. If $g$ is continuous, then the function that is equal to $u$ in $H$ and to $g$ on $\partial H$ is the only bounded function in $C(\overline H)$ that is harmonic in $H$ and equal to $g$ on $\partial H$.

:::

:::{prf:proof}
(1) For $x$ in a compact subset of $H$ every derivative of $K(x,y)$ with respect to $x$ is at most $c(1+|y|)^{-n}$ in absolute value, with a constant $c$ that depends on the compact set and the order of the derivative. This bound is integrable over $\partial H$. So we may differentiate under the integral, and $u$ is harmonic by
{prf:ref}`lem-poisson-kernel-half-space`(1). The bounds follow from {prf:ref}`lem-poisson-kernel-half-space`(1) and (2).

(2) Let $\varepsilon>0$, and let $\delta>0$ be such that $|g(y)-g(y_0)|\le\varepsilon$ for $|y-y_0|<\delta$. As in the proof of {prf:ref}`thm-poisson-integral` we get that $|u(x)-g(y_0)|$ is at most $\varepsilon$ plus $2\sup|g|$ times the integral of $K(x,y)$ over $|y-y_0|\ge\delta$, and {prf:ref}`lem-poisson-kernel-half-space`(3) applies.

(3) By (1) and (2) the function has the claimed properties. Let $w$ be the difference of two functions with these properties. It is bounded and continuous on $\overline H$, harmonic in $H$, and $0$ on $\partial H$. By {prf:ref}`prop-schwarz-reflection` it extends to a bounded harmonic function on $\mathbb{R}^n$, which is constant by
{prf:ref}`thm-liouville-harmonic`. As $w=0$ on $\partial H$, we get $w=0$.
:::

Without the word *bounded* the uniqueness fails, because the function $x_n$ is harmonic in $H$ and $0$ on $\partial H$.

% history

The formula for a disc carries the name of Poisson. Schwarz stated in 1870 that for every
continuous function on the unit circle it gives a function that is continuous on the closed disc,
harmonic inside, and equal to the given function on the circle, and that there is only one such
function; his proof appeared in a journal of Zürich {cite:p}`Schwarz1870`. According to him, the
earlier treatments of this special case were not complete. In the same paper he noted that an
isolated singularity of a bounded harmonic function of two variables is removable. Bôcher proved
this in 1903 for any number of variables, as a consequence of his description of the harmonic
functions that tend to infinity at an isolated singular point {cite:p}`Bocher1903`. The book of
Kellogg treats both subjects for three variables {cite:p}`Kellogg1929`.

Harnack derived the inequality of {prf:ref}`thm-harnack-sharp` for the plane from the formula of
Poisson in his book of 1887 {cite:p}`Harnack1887`. Poincaré derived it for three variables in
1890, on the way to Harnack's theorem on series of positive harmonic functions
{cite:p}`Poincare1890`.

The statements about the ball follow the books of Gilbarg and Trudinger
{cite:p}`GilbargTrudinger2001` and of Axler, Bourdon, and Ramey {cite:p}`AxlerBourdonRamey2001`.
The proof that the kernel has integral $1$ uses its invariance under rotations and the mean value
property. The statements about the half-space and {prf:ref}`thm-mean-value-small-radii`, with its
proof, follow the second book.

% formalisation-note

The results are formalised in Tau Ceti, in the files `Ball.lean` and `HalfSpace.lean` of the folder `TauCeti/Analysis/PDE/PoissonIntegral`, in the file `TauCeti/Analysis/PDE/Harnack/PoissonKernel.lean`, and in the files `MeanValue/Converse.lean`, `Reflection.lean`, and `RemovableSingularity.lean` of the folder
`TauCeti/Analysis/InnerProductSpace/Harmonic` (by the Tau Ceti contributors). The Poisson integral formula for a disc is also in Mathlib, in the file `Mathlib/Analysis/Complex/Harmonic/Poisson.lean`.
