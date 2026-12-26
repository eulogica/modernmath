(sec-harmonic-functions)=
# Harmonic functions

A function is harmonic if its Laplacian, the sum of its pure second derivatives, is zero. This condition can be said without derivatives: a continuous function on an open set is harmonic if and only if its value at the centre of each closed ball in the set is its mean over the ball. Most results of this page follow from this mean value property. Harmonic
functions are smooth and even real analytic, and their derivatives at a point are bounded by the size of the function near the point. A harmonic function on the whole space that is bounded from one side is constant. The values of a positive harmonic function at two points are comparable, with a constant that does not depend on the function. In the plane,
harmonic functions are locally the real parts of holomorphic functions.

This page contains:

* the definition of a harmonic function ({prf:ref}`def-harmonic-function`), the behaviour of the Laplacian under similarities and on radial functions ({prf:ref}`lem-laplacian-radial`), and examples ({prf:ref}`ex-harmonic-functions` and {prf:ref}`prop-harmonic-real-part`);
* the mean value property ({prf:ref}`thm-mean-value-property`) and its converse ({prf:ref}`thm-mean-value-converse`);
* the smoothness of harmonic functions ({prf:ref}`cor-harmonic-smooth`), bounds for their derivatives ({prf:ref}`thm-harmonic-derivative-bounds`), and their analyticity ({prf:ref}`thm-harmonic-analytic`);
* Liouville's theorem ({prf:ref}`thm-liouville-harmonic`), Harnack's inequality ({prf:ref}`thm-harnack-inequality`), and limits of harmonic functions ({prf:ref}`thm-harmonic-limits` and {prf:ref}`thm-harnack-monotone`);
* Weyl's lemma on locally integrable functions whose Laplacian vanishes in the weak sense ({prf:ref}`thm-weyl-lemma` and {prf:ref}`cor-weakly-harmonic-sobolev`);
* the Kelvin transform ({prf:ref}`prop-kelvin-transform`).

**Conventions.** The set $\Omega\subseteq\mathbb{R}^n$ is open and not empty, where $n\ge1$. Functions are real-valued unless something else is said. We write $C^2(\Omega)$ for the twice continuously differentiable functions on $\Omega$, and $D^2u$ for the matrix of the second derivatives $\partial_{ij}u$. The open ball with centre $x$ and radius $r$ is $B(x,r)$, the
closed ball is $\overline B(x,r)$, and the sphere is $\partial B(x,r)$. The volume of the unit ball is $\omega_n$, and $\sigma$ is the surface measure of a sphere ({prf:ref}`def-surface-measure`). For $n=1$ a sphere has two points, and $\sigma$ counts them. In polar coordinates
$$
\int_{B(x,R)}f\,dy=\int_0^Rr^{n-1}\int_{\partial B(0,1)}f(x+r\theta)\,d\sigma(\theta)\,dr,
$$
so $\sigma(\partial B(x,r))=n\omega_nr^{n-1}$. For a continuous function $u$ on $\partial B(x,r)$ and an integrable function $v$ on $B(x,r)$ let
$$
M_u(x,r)=\frac1{n\omega_nr^{n-1}}\int_{\partial B(x,r)}u\,d\sigma\qquad\text{and}\qquad A_v(x,r)=\frac1{\omega_nr^n}\int_{B(x,r)}v\,dy
$$
be the means of $u$ over the sphere and of $v$ over the ball. If $u$ is continuous on $\overline B(x,R)$, then
$$
A_u(x,R)=\frac n{R^n}\int_0^Rr^{n-1}M_u(x,r)\,dr.
$$
A test function is an infinitely differentiable function with compact support. We use the functions $\varrho_\varepsilon$ of [](#sec-sobolev-spaces) for a function $\varrho$ that depends only on $|x|$, such as the one given there. The operator $-\Delta$ is elliptic ({prf:ref}`def-elliptic-nondivergence`), so the maximum principles of
[](#sec-classical-maximum-principles) hold for harmonic functions.

## Definition and examples

:::{prf:definition} Harmonic function
:label: def-harmonic-function

The *Laplacian* of a function $u\in C^2(\Omega)$ is $\Delta u=\sum_{i=1}^n\partial_{ii}u$, the trace of $D^2u$. The function $u$ is *harmonic* in $\Omega$ if $\Delta u=0$ in $\Omega$.
:::

The harmonic functions on $\Omega$ form a vector space. A complex-valued function is called harmonic if its real part and its imaginary part are harmonic.

:::{prf:lemma} Laplacian of composed, radial, and product functions
:label: lem-laplacian-radial

1. Let $T(x)=rAx+b$ with an orthogonal matrix $A$, $r>0$, and $b\in\mathbb{R}^n$. For $u\in C^2(\Omega)$ we have $\Delta(u\circ T)=r^2(\Delta u)\circ T$ on $T^{-1}(\Omega)$. So $u\circ T$ is harmonic if $u$ is harmonic.
1. Let $f$ be a twice continuously differentiable function on an open interval $I\subseteq(0,\infty)$, and let $u(x)=f(|x|)$ for $|x|\in I$. Then
   $$
   \Delta u(x)=f''(|x|)+\frac{n-1}{|x|}f'(|x|).
   $$
   In particular $\Delta|x|^p=p(p+n-2)|x|^{p-2}$ for $p\in\mathbb{R}$ and $x\ne0$.
1. For $u,v\in C^2(\Omega)$ we have $\Delta(uv)=u\,\Delta v+2\,\nabla u\cdot\nabla v+v\,\Delta u$.

:::

:::{prf:proof}
(1) By the chain rule $D^2(u\circ T)=r^2A^{\mathsf T}\bigl((D^2u)\circ T\bigr)A$, and this matrix has the trace $r^2(\Delta u)\circ T$, because $AA^{\mathsf T}$ is the identity matrix.

(2) We have $\partial_iu(x)=f'(|x|)\frac{x_i}{|x|}$ and
$$
\partial_{ii}u(x)=f''(|x|)\frac{x_i^2}{|x|^2}+f'(|x|)\Bigl(\frac1{|x|}-\frac{x_i^2}{|x|^3}\Bigr).
$$
The sum over $i$ is the formula. For $f(s)=s^p$ it gives $p(p-1)|x|^{p-2}+(n-1)p|x|^{p-2}$.

(3) This is the sum of the identities $\partial_{ii}(uv)=u\,\partial_{ii}v+2\,\partial_iu\,\partial_iv+v\,\partial_{ii}u$.
:::

:::{prf:example} Harmonic functions
:label: ex-harmonic-functions

Affine functions are harmonic, and for $n=1$ the harmonic functions on an interval are exactly the affine ones. The functions $x_ix_j$ and $x_i^2-x_j^2$ with $i\ne j$ are harmonic on $\mathbb{R}^n$, but $|x|^2$ is not, because $\Delta|x|^2=2n$. By {prf:ref}`lem-laplacian-radial`(2) the function $|x|^{2-n}$ is harmonic on $\mathbb{R}^n\setminus\{0\}$, and so is $\log|x|$ for $n=2$.
Up to constant multiples and constants these are the only harmonic functions on $\mathbb{R}^n\setminus\{0\}$ that depend only on $|x|$ if $n\ge2$, because the equation $f''+\frac{n-1}sf'=0$ says that $s^{n-1}f'(s)$ is constant.
:::

:::{prf:proposition} Harmonic functions of two variables
:label: prop-harmonic-real-part

Let $\Omega\subseteq\mathbb{C}=\mathbb{R}^2$.

1. If $f\colon\Omega\to\mathbb{C}$ is holomorphic, then $\operatorname{Re}f$ and $\operatorname{Im}f$ are harmonic, and $\log|f|$ is harmonic on $\{z\in\Omega:f(z)\ne0\}$.
1. If $\Omega$ is a disc or the whole plane and $u$ is harmonic in $\Omega$, then there is a holomorphic function $f$ on $\Omega$ with $\operatorname{Re}f=u$. It is unique up to an imaginary constant.

:::

:::{prf:proof}
(1) Let $f=u+iv$. By the Cauchy–Riemann equations $\partial_1u=\partial_2v$ and $\partial_2u=-\partial_1v$, so $\Delta u=\partial_1\partial_2v-\partial_2\partial_1v=0$ and $\Delta v=-\partial_1\partial_2u+\partial_2\partial_1u=0$. If $f(z_0)\ne0$, there is a disc with centre $z_0$ on which $f$ has a holomorphic logarithm $g$, and $\log|f|=\operatorname{Re}g$ there.

(2) The function $g=\partial_1u-i\,\partial_2u$ is continuously differentiable. It satisfies the Cauchy–Riemann equations, because $\partial_1(\partial_1u)=\partial_2(-\partial_2u)$ and $\partial_2(\partial_1u)=-\partial_1(-\partial_2u)$. So $g$ is holomorphic, and it has a holomorphic primitive $F$ on $\Omega$. For $F=U+iV$ we have
$\partial_1U-i\,\partial_2U=F'=g$, so $\nabla U=\nabla u$, and $u-U$ is a constant $c$. Let $f=F+c$. If $f_1$ is another such function, then $f-f_1$ is holomorphic with real part $0$, so it is constant by the Cauchy–Riemann equations.
:::

## The mean value property

:::{prf:theorem} Mean value property
:label: thm-mean-value-property

Let $u$ be continuous on $\overline B(x,R)$ and twice continuously differentiable in $B(x,R)$.

1. The function $r\mapsto M_u(x,r)$ is continuous on $(0,R]$ and tends to $u(x)$ as $r\to0$. For $0<r<R$ it is differentiable, with
   $$
   \frac d{dr}M_u(x,r)=\frac1{n\omega_nr^{n-1}}\int_{B(x,r)}\Delta u\,dy=\frac rn\,A_{\Delta u}(x,r).
   $$
1. If $u$ is harmonic in $B(x,R)$, then $u(x)=M_u(x,R)=A_u(x,R)$.
1. If $\Delta u\ge0$ in $B(x,R)$, then $M_u(x,r)$ is increasing in $r$, and $u(x)\le A_u(x,R)\le M_u(x,R)$.

:::

:::{prf:proof}
(1) We have $M_u(x,r)=\frac1{n\omega_n}\int_{\partial B(0,1)}u(x+r\theta)\,d\sigma(\theta)$, and $u$ is uniformly continuous on $\overline B(x,R)$. This gives the continuity and the limit. For $r<R$ we may differentiate under the integral and get
$$
\frac d{dr}M_u(x,r)=\frac1{n\omega_n}\int_{\partial B(0,1)}\nabla u(x+r\theta)\cdot\theta\,d\sigma(\theta)=\frac1{n\omega_nr^{n-1}}\int_{\partial B(x,r)}\nabla u\cdot\nu\,d\sigma,
$$
where $\nu(y)=(y-x)/r$ is the outward unit normal of the ball. The field $\nabla u$ is continuously differentiable in $B(x,R)$. We multiply it by a test function on $B(x,R)$ that is $1$ near $\overline B(x,r)$, and apply the divergence formula of {prf:ref}`prop-surface-measure` to the ball $B(x,r)$. The last integral is
$\int_{B(x,r)}\Delta u\,dy$.

(2) and (3) By (1) the function $M_u(x,\cdot)$ is constant on $(0,R]$ if $\Delta u=0$, and increasing if $\Delta u\ge0$. Since it tends to $u(x)$ at $0$, we get $u(x)\le M_u(x,r)\le M_u(x,R)$ for $0<r\le R$ in the second case, and equalities in the first case. We multiply by $nr^{n-1}/R^n$ and integrate over $r\in(0,R)$. The integral of
$nr^{n-1}/R^n$ is $1$, and the integral of $nr^{n-1}M_u(x,r)/R^n$ is $A_u(x,R)$.
:::

For $\Delta u\le0$ the inequalities in (3) are reversed. For example $u(y)=|y-x|^2$ has $M_u(x,r)=r^2$ and $A_u(x,r)=\frac n{n+2}r^2$, in agreement with $\Delta u=2n$.

:::{prf:theorem} Converse of the mean value property
:label: thm-mean-value-converse

For a continuous function $u$ on $\Omega$ the following conditions are equivalent.

1. The function $u$ is twice continuously differentiable and harmonic in $\Omega$.
1. We have $u(x)=M_u(x,r)$ for all closed balls $\overline B(x,r)\subseteq\Omega$.
1. We have $u(x)=A_u(x,r)$ for all closed balls $\overline B(x,r)\subseteq\Omega$.

In this case $u$ is infinitely differentiable, and for $\varepsilon>0$ and $x\in\Omega$ with $\overline B(x,\varepsilon)\subseteq\Omega$ we have
$$
u(x)=\int_\Omega\varrho_\varepsilon(x-y)\,u(y)\,dy.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-mean-value-property` condition (1) implies (2). Condition (2) implies (3), because $A_u(x,r)=\frac n{r^n}\int_0^rs^{n-1}M_u(x,s)\,ds$. Conversely, (3) says that $r^nu(x)=n\int_0^rs^{n-1}M_u(x,s)\,ds$ for all $r>0$ with $\overline B(x,r)\subseteq\Omega$. The set of these $r$ is an open interval, and the integrand is continuous in $s$. So we may
differentiate and get $nr^{n-1}u(x)=nr^{n-1}M_u(x,r)$, which is (2).

Now let (2) hold, let $\varepsilon>0$, and let $\overline B(x,\varepsilon)\subseteq\Omega$. Since $\varrho_\varepsilon(z)$ depends only on $|z|$ and vanishes for $|z|\ge\varepsilon$, polar coordinates give
$$
\begin{aligned}
\int_\Omega\varrho_\varepsilon(x-y)\,u(y)\,dy&=\int_0^\varepsilon\varrho_\varepsilon(re_1)\,n\omega_nr^{n-1}M_u(x,r)\,dr\\
&=u(x)\int_0^\varepsilon\varrho_\varepsilon(re_1)\,n\omega_nr^{n-1}\,dr=u(x),
\end{aligned}
$$
where $e_1$ is the first unit vector. The points $x$ with $\overline B(x,\varepsilon)\subseteq\Omega$ form an open set, and near such a point the integral does not change if $u$ is replaced by $0$ outside a compact subset of $\Omega$. So $u$ is infinitely differentiable there by {prf:ref}`lem-mollification`(1). As $\varepsilon$ is arbitrary, $u$ is infinitely
differentiable in $\Omega$. By (2) the derivative of $M_u(x,r)$ with respect to $r$ is $0$, so $A_{\Delta u}(x,r)=0$ for all small $r$ by {prf:ref}`thm-mean-value-property`(1). For $r\to0$ we get $\Delta u(x)=0$.
:::

It is enough to ask in (3) that every point has arbitrarily small balls with this property ({prf:ref}`thm-mean-value-small-radii`).

:::{prf:corollary} Smoothness
:label: cor-harmonic-smooth

A harmonic function in $\Omega$ is infinitely differentiable, and all its partial derivatives are harmonic in $\Omega$.
:::

:::{prf:proof}
The function is infinitely differentiable by {prf:ref}`thm-mean-value-converse`. So $\Delta\partial_iu=\partial_i\Delta u=0$, and we can repeat this.
:::

## Derivatives

For a unit vector $e$ let $\partial_eu=e\cdot\nabla u$ be the derivative in the direction $e$.

:::{prf:theorem} Bounds for the derivatives
:label: thm-harmonic-derivative-bounds

Let $u$ be harmonic in $B(x,R)$, with $|u|\le M$ there. For all $k\ge1$ and all unit vectors $e_1,\dots,e_k$ we have
$$
|\partial_{e_1}\cdots\partial_{e_k}u(x)|\le\Bigl(\frac{nk}R\Bigr)^kM.
$$
:::

:::{prf:proof}
First let $k=1$, let $e=e_1$, and let $0<r<R$. The function $\partial_eu$ is harmonic by {prf:ref}`cor-harmonic-smooth`. The mean value property ({prf:ref}`thm-mean-value-property`) and the divergence formula ({prf:ref}`prop-surface-measure`) for the field $ue$, multiplied by a test function on $B(x,R)$ that is $1$ near $\overline B(x,r)$, give
$$
\partial_eu(x)=\frac1{\omega_nr^n}\int_{B(x,r)}\operatorname{div}(ue)\,dy=\frac1{\omega_nr^n}\int_{\partial B(x,r)}u\,e\cdot\nu\,d\sigma.
$$
The absolute value is at most $n\omega_nr^{n-1}M/(\omega_nr^n)=nM/r$. We let $r\to R$.

Now let $k\ge2$. We show by induction on $j$ that
$$
|\partial_{e_1}\cdots\partial_{e_j}u(y)|\le\Bigl(\frac{nk}R\Bigr)^jM\qquad\text{for }1\le j\le k\text{ and }|y-x|\le\Bigl(1-\frac jk\Bigr)R.
$$
If $|y-x|\le(1-\frac1k)R$, then $B(y,\frac Rk)\subseteq B(x,R)$, and the first case for this ball gives the claim for $j=1$. Let the claim hold for some $j<k$, and let $|y-x|\le(1-\frac{j+1}k)R$. In the ball $B(y,\frac Rk)$ the harmonic function $\partial_{e_1}\cdots\partial_{e_j}u$ is bounded by $(nk/R)^jM$, so the first case bounds its
derivative in the direction $e_{j+1}$ at $y$ by $\frac{nk}R(nk/R)^jM$. The order of the derivatives does not matter. For $j=k$ and $y=x$ the claim is the theorem.
:::

:::{prf:theorem} Analyticity, identity theorem
:label: thm-harmonic-analytic

Every harmonic function in $\Omega$ is real analytic: near each point $x\in\Omega$ it is the sum of its Taylor series at $x$, which converges absolutely there. If $\Omega$ is connected and two harmonic functions in $\Omega$ agree on a non-empty open subset of $\Omega$, then they are equal.
:::

:::{prf:proof}
Let $u$ be harmonic in $\Omega$, let $x\in\Omega$, let $\overline B(x,2R)\subseteq\Omega$, and let $M$ be the maximum of $|u|$ on $\overline B(x,2R)$. For $|y-x|\le R$ we have $B(y,R)\subseteq B(x,2R)$, so by {prf:ref}`thm-harmonic-derivative-bounds` every derivative of $u$ of order $k$ in the directions of unit vectors is at most $(nk/R)^kM$ in absolute value
at $y$. We also use $k^k\le e^kk!$, which holds because $k^k/k!$ is a term of the series for $e^k$.

Let $h\in\mathbb{R}^n$ with $|h|\le R$ and $k\ge1$. Taylor's formula on the segment from $x$ to $x+h$ gives a $t\in(0,1)$ with
$$
u(x+h)-\sum_{j<k}\frac1{j!}(h\cdot\nabla)^ju(x)=\frac1{k!}(h\cdot\nabla)^ku(x+th).
$$
The right-hand side is at most $\frac{|h|^k}{k!}(nk/R)^kM\le(en|h|/R)^kM$ in absolute value, and this tends to $0$ as $k\to\infty$ if $en|h|<R$. Moreover $\frac1{j!}(h\cdot\nabla)^ju(x)=\sum_{|\alpha|=j}\frac{h^\alpha}{\alpha!}\partial^\alpha u(x)$, and with $s=|h_1|+\dots+|h_n|$ we have for $j\ge1$
$$
\sum_{|\alpha|=j}\frac{|h^\alpha|}{\alpha!}|\partial^\alpha u(x)|\le\Bigl(\frac{nj}R\Bigr)^jM\sum_{|\alpha|=j}\frac{|h^\alpha|}{\alpha!}=\Bigl(\frac{nj}R\Bigr)^jM\,\frac{s^j}{j!}\le\Bigl(\frac{ens}R\Bigr)^jM.
$$
So the Taylor series converges absolutely if $ens<R$, and its sum is $u(x+h)$, because $|h|\le s$.

Let $\Omega$ be connected, let $w$ be the difference of the two harmonic functions, and let $W$ be the set of all points of $\Omega$ that have a neighbourhood on which $w=0$. It is open and not empty. Let $x\in\Omega$ be a limit of points of $W$. All derivatives of $w$ vanish on $W$, hence at $x$ by continuity. So the Taylor series of $w$ at $x$ is zero,
and $x\in W$. Hence $W$ is also closed in $\Omega$, and $W=\Omega$.
:::

## Liouville's theorem and Harnack's inequality

:::{prf:theorem} Liouville's theorem
:label: thm-liouville-harmonic

A harmonic function on $\mathbb{R}^n$ that is bounded from above or from below is constant.
:::

:::{prf:proof}
Let $u$ be such a function. We may replace it by $u+c$ or $c-u$ with a constant $c$, and so we may assume $u\ge0$. Let $x,y\in\mathbb{R}^n$, $d=|x-y|$, and $R>0$. Then $B(x,R)\subseteq B(y,R+d)$, and the mean value property gives
$$
u(x)=A_u(x,R)\le\Bigl(\frac{R+d}R\Bigr)^nA_u(y,R+d)=\Bigl(1+\frac dR\Bigr)^nu(y).
$$
For $R\to\infty$ we get $u(x)\le u(y)$. As $x$ and $y$ are arbitrary, $u$ is constant.
:::

For example, the graph of a harmonic function on $\mathbb{R}^n$ that is not constant meets every horizontal hyperplane.

:::{prf:theorem} Harnack's inequality
:label: thm-harnack-inequality

Let $u\ge0$ be harmonic in $\Omega$.

1. If $x,y\in\Omega$ and $r>0$ satisfy $B(y,r+|x-y|)\subseteq\Omega$, then $\displaystyle u(x)\le\Bigl(1+\frac{|x-y|}r\Bigr)^nu(y)$.
1. If $B(z,4R)\subseteq\Omega$, then $\sup_{B(z,R)}u\le3^n\inf_{B(z,R)}u$.
1. Let $\Omega$ be connected, and let $K\subseteq\Omega$ be compact and not empty. There is a constant $C$ that depends only on $\Omega$ and $K$ such that $\max_Ku\le C\min_Ku$ for all harmonic functions $u\ge0$ in $\Omega$.

:::

:::{prf:proof}
(1) Let $d=|x-y|$ and $0<s<r$. Then $\overline B(x,s)\subseteq\overline B(y,s+d)\subseteq\Omega$, and as $u\ge0$ the mean value property ({prf:ref}`thm-mean-value-property`) gives $u(x)=A_u(x,s)\le\bigl(\frac{s+d}s\bigr)^nA_u(y,s+d)=\bigl(1+\frac ds\bigr)^nu(y)$. We let $s\to r$.

(2) Let $x,y\in B(z,R)$ and $d=|x-y|<2R$. For $r=3R-d$ we have $B(y,r+d)=B(y,3R)\subseteq B(z,4R)\subseteq\Omega$, so (1) gives $u(x)\le(3R/r)^nu(y)\le3^nu(y)$, because $r\ge R$.

(3) We call two points $x$ and $y$ of $\Omega$ related if there is a constant $c$ with $u(x)\le c\,u(y)$ and $u(y)\le c\,u(x)$ for all harmonic functions $u\ge0$ in $\Omega$. This is an equivalence relation, and by (2) every point of $\Omega$ has a neighbourhood of points that are related to it. So its classes are open, and as $\Omega$ is connected, any two
points are related. We cover $K$ by finitely many balls $B(z_i,R_i)$ with $B(z_i,4R_i)\subseteq\Omega$, and let $c$ be a common constant for all pairs of the points $z_i$. Then $C=3^{2n}c$ has the claimed property by (2).
:::

The constants $3^n$ and $(1+|x-y|/r)^n$ are not the best ones. The best constant for a ball and its centre is found in {prf:ref}`thm-harnack-sharp`. The inequality fails for functions that change sign, as linear functions show.

## Limits of harmonic functions

:::{prf:theorem} Locally uniform limits
:label: thm-harmonic-limits

Let $(u_k)$ be a sequence of harmonic functions in $\Omega$ that converges uniformly on every compact subset of $\Omega$ to a function $u$. Then $u$ is harmonic, and for all $i_1,\dots,i_m\in\{1,\dots,n\}$ the derivatives $\partial_{i_1}\cdots\partial_{i_m}u_k$ converge to $\partial_{i_1}\cdots\partial_{i_m}u$ uniformly on every compact subset of $\Omega$.
:::

:::{prf:proof}
The function $u$ is continuous, and for every closed ball $\overline B(x,r)\subseteq\Omega$ the equalities $u_k(x)=A_{u_k}(x,r)$ give $u(x)=A_u(x,r)$. So $u$ is harmonic by {prf:ref}`thm-mean-value-converse`. Let $K\subseteq\Omega$ be compact, and let $R>0$ be so small that $K'=\{y:\operatorname{dist}(y,K)\le R\}$ is contained in $\Omega$. This set is compact. By
{prf:ref}`thm-harmonic-derivative-bounds` for the balls $B(x,R)$ with $x\in K$, the derivative of $u_k-u$ of order $m\ge1$ is at most $(nm/R)^m\max_{K'}|u_k-u|$ in absolute value on $K$, and this tends to $0$.
:::

:::{prf:theorem} Harnack's convergence theorem
:label: thm-harnack-monotone

Let $\Omega$ be connected, and let $u_1\le u_2\le\cdots$ be harmonic functions in $\Omega$. If the sequence $(u_k(x_0))$ is bounded for some $x_0\in\Omega$, then $(u_k)$ converges uniformly on every compact subset of $\Omega$, and the limit is harmonic. Otherwise $u_k\to\infty$ uniformly on every compact subset of $\Omega$.
:::

:::{prf:proof}
Let $K\subseteq\Omega$ be compact. We may assume $x_0\in K$ for a given point $x_0\in\Omega$. Let $C$ be the constant of {prf:ref}`thm-harnack-inequality`(3) for $K$. For $j\le k$ the function $u_k-u_j\ge0$ is harmonic, so
$$
\frac1C\bigl(u_k(x_0)-u_j(x_0)\bigr)\le u_k-u_j\le C\bigl(u_k(x_0)-u_j(x_0)\bigr)\qquad\text{on }K.
$$
If $(u_k(x_0))$ is bounded, it is a Cauchy sequence, and the second inequality shows that $(u_k)$ is uniformly Cauchy on $K$. The limit is harmonic by {prf:ref}`thm-harmonic-limits`. If $(u_k(x_0))$ is not bounded, it tends to $\infty$, and the first inequality with $j=1$ shows that $u_k\to\infty$ uniformly on $K$.
:::

## Weyl's lemma

:::{prf:theorem} Weyl's lemma
:label: thm-weyl-lemma

Let $u$ be a locally integrable function on $\Omega$. The following conditions are equivalent.

1. We have $\int_\Omega u\,\Delta\varphi\,dx=0$ for all test functions $\varphi$ on $\Omega$.
1. There is a harmonic function $v$ in $\Omega$ with $u=v$ almost everywhere.

If $u$ is continuous and satisfies (1), then $u$ is harmonic.
:::

:::{prf:proof}
Let $v$ be harmonic in $\Omega$ and $\varphi$ a test function on $\Omega$. We integrate by parts twice, which is allowed because $\varphi$ has compact support in $\Omega$, and get $\int v\,\Delta\varphi\,dx=\int\varphi\,\Delta v\,dx=0$. So (2) implies (1).

Let (1) hold. For $\varepsilon>0$ let $\Omega_\varepsilon$ be the open set of all $x\in\Omega$ with $\overline B(x,\varepsilon)\subseteq\Omega$, and let
$$
u_\varepsilon(x)=\int_\Omega\varrho_\varepsilon(x-y)\,u(y)\,dy\qquad\text{for }x\in\Omega_\varepsilon.
$$
Near each point of $\Omega_\varepsilon$ only the values of $u$ on a compact subset of $\Omega$ enter, so $u_\varepsilon$ is infinitely differentiable by {prf:ref}`lem-mollification`(1), and we may differentiate under the integral. For fixed $x\in\Omega_\varepsilon$ the function $\varphi(y)=\varrho_\varepsilon(x-y)$ is a test function on $\Omega$, and hence
$\Delta u_\varepsilon(x)=\int_\Omega\Delta\varphi(y)\,u(y)\,dy=0$. So $u_\varepsilon$ is harmonic in $\Omega_\varepsilon$.

Let $\delta>0$ and $x\in\Omega_{\varepsilon+\delta}$. Then $\overline B(x,\delta)\subseteq\Omega_\varepsilon$, so {prf:ref}`thm-mean-value-converse` for $u_\varepsilon$ and Fubini's theorem give
$$
u_\varepsilon(x)=\int\varrho_\delta(x-y)\,u_\varepsilon(y)\,dy=\iint\varrho_\delta(z)\,\varrho_\varepsilon(w)\,u(x-z-w)\,dw\,dz.
$$
The last expression does not change if $\varepsilon$ and $\delta$ are exchanged. Hence $u_\varepsilon=u_\delta$ on $\Omega_{\varepsilon+\delta}$. If $x\in\Omega_\varepsilon\cap\Omega_\delta$, then $x\in\Omega_{\varepsilon+\eta}\cap\Omega_{\delta+\eta}$ for small $\eta>0$, because $\overline B(x,\varepsilon)$ and $\overline B(x,\delta)$ are compact, and so
$u_\varepsilon(x)=u_\eta(x)=u_\delta(x)$. Therefore there is a function $v$ on $\Omega$ with $v=u_\varepsilon$ on $\Omega_\varepsilon$ for all $\varepsilon>0$. It is harmonic.

Let $K\subseteq\Omega$ be compact, and let $w$ be equal to $u$ on a compact neighbourhood of $K$ in $\Omega$ and to $0$ elsewhere. For small $\varepsilon$ we have $v=u_\varepsilon=\varrho_\varepsilon*w$ on $K$, and $\varrho_\varepsilon*w\to w$ in $L^1(\mathbb{R}^n)$ by {prf:ref}`lem-mollification`(3). So $u=v$ almost everywhere on $K$, and (2) holds. If $u$ is continuous,
then $u=v$ everywhere, because a set whose complement has measure zero is dense.
:::

:::{prf:corollary} Weak solutions of Laplace's equation
:label: cor-weakly-harmonic-sobolev

Let $1\le p\le\infty$, and let $u\in W^{1,p}(\Omega)$ satisfy $\int_\Omega\nabla u\cdot\nabla\varphi\,dx=0$ for all test functions $\varphi$ on $\Omega$. Then $u$ is equal almost everywhere to a harmonic function in $\Omega$.
:::

:::{prf:proof}
By the definition of the weak derivatives $\int_\Omega u\,\Delta\varphi\,dx=-\int_\Omega\nabla u\cdot\nabla\varphi\,dx=0$ for all test functions $\varphi$ on $\Omega$, and {prf:ref}`thm-weyl-lemma` applies.
:::

The same regularity for general equations in divergence form, with bounds for the derivatives, is the subject of [](#sec-interior-regularity).

## The Kelvin transform

:::{prf:proposition} Kelvin transform
:label: prop-kelvin-transform

Let $0\notin\Omega$, and let $\Omega^*=\{x\ne0:x/|x|^2\in\Omega\}$. For $u\in C^2(\Omega)$ the function
$$
v(x)=|x|^{2-n}\,u\bigl(x/|x|^2\bigr)\qquad\text{on }\Omega^*
$$
satisfies $\Delta v(x)=|x|^{-n-2}\,(\Delta u)(x/|x|^2)$. In particular $v$ is harmonic in $\Omega^*$ if and only if $u$ is harmonic in $\Omega$.
:::

:::{prf:proof}
Let $J(x)=x/|x|^2$ and $w=u\circ J$. The derivative of $J$ at $x$ is the matrix $|x|^{-2}S$ with $S=1-2|x|^{-2}xx^{\mathsf T}$, which is symmetric and orthogonal. Hence $\nabla w=|x|^{-2}S\,(\nabla u)\circ J$, and as $Sx=-x$,
$$
x\cdot\nabla w=-|x|^{-2}\,x\cdot(\nabla u)\circ J.
$$
By {prf:ref}`lem-laplacian-radial` the components $J_j=x_j|x|^{-2}$ satisfy
$$
\Delta J_j=x_j\,\Delta|x|^{-2}+2\,\partial_j|x|^{-2}=-2(n-4)x_j|x|^{-4}-4x_j|x|^{-4}=-2(n-2)x_j|x|^{-4}.
$$
The chain rule for the second derivatives gives
$$
\Delta w=|x|^{-4}(\Delta u)\circ J+\sum_{j=1}^n(\partial_ju)\circ J\;\Delta J_j=|x|^{-4}(\Delta u)\circ J+2(n-2)|x|^{-2}\,x\cdot\nabla w.
$$
Since $|x|^{2-n}$ is harmonic and has the gradient $(2-n)|x|^{-n}x$, {prf:ref}`lem-laplacian-radial`(3) gives
$$
\Delta v=|x|^{2-n}\Delta w+2(2-n)|x|^{-n}\,x\cdot\nabla w=|x|^{-n-2}(\Delta u)\circ J.
$$
As $x\mapsto J(x)$ is a bijection from $\Omega^*$ to $\Omega$, the last claim follows.
:::

For example, the Kelvin transform of the constant function $1$ is $|x|^{2-n}$.

% history

Harmonic functions first appeared as the potentials of gravitational and electric forces in
regions without masses. Gauss computed in 1840 the mean of such a potential over a sphere: if all
masses lie outside the ball, the mean is the value at the centre {cite:p}`Gauss1840`. He used this
to show that a potential that is constant in a part of a connected region without masses is
constant in the whole region. The transformation of harmonic functions by inversion in a sphere is
in a letter of William Thomson, later Lord Kelvin, that was printed in 1847 {cite:p}`Thomson1847`.
Liouville restated it in a note that follows the letter {cite:p}`Liouville1847`. The converse of
Gauss's theorem, that a continuous function with the mean value property is harmonic, was proved
by Koebe in 1906, as Kellogg reports {cite:p}`Kellogg1929`. In the same year Bôcher showed that in
the plane one can define harmonic functions without second derivatives, by the condition that the
integral of the normal derivative over every circle is $0$ {cite:p}`Bocher1906`.

Schwarz stated in 1870 that a bounded harmonic function in the whole plane is constant, and that
two harmonic functions which agree in a small part of a simply connected region agree everywhere
{cite:p}`Schwarz1870`. Bôcher noted in 1903 that in the first statement a bound from one side is
enough, in every dimension {cite:p}`Bocher1903`. The inequality of
{prf:ref}`thm-harnack-inequality` and the theorem on monotone sequences are due to Harnack, who
proved them in his book of 1887 on the logarithmic potential, for two variables
{cite:p}`Harnack1887`. Poincaré proved both in space in 1890, with the credit to Harnack
{cite:p}`Poincare1890`. The book also contains the theorem that a series of harmonic functions
converges uniformly in a region if it converges uniformly on its boundary.

The regularity of weakly harmonic functions carries the name of Weyl. A related result is in a
paper of Caccioppoli of 1938 on Riemann's existence theorems: a measure in a plane region that is
orthogonal to the Laplacians of certain functions with small support has a harmonic density. The proof goes through the mean value
property {cite:p}`Caccioppoli1938`. Weyl proved the result in 1940 for square integrable functions on open subsets of the
three-dimensional space (Lemma 2, p. 415 of {cite}`Weyl1940`).

The page follows the second chapter of the book of Gilbarg and Trudinger
{cite:p}`GilbargTrudinger2001`. The converse of the mean value property is proved there with the
Poisson integral. The proof given here, by convolution with a radial function, does not need it. The history of Harnack's
inequality and of its generalisations, beginning with the book of Harnack, is told in a survey of Kassmann (pp. 2–6 of
{cite}`Kassmann2007`).

% formalisation-note

The mean value property and its converse, the analyticity, the bounds for the derivatives, Liouville's theorem, Harnack's inequality, the convergence theorems, Weyl's lemma, and the Kelvin transform are formalised in Tau Ceti, in the folders `TauCeti/Analysis/InnerProductSpace/Harmonic` and `TauCeti/Analysis/PDE/Harnack` (by the Tau Ceti contributors).
The definition of harmonic functions and the results for two variables are formalised in Mathlib, in the folders `Mathlib/Analysis/InnerProductSpace/Harmonic` and `Mathlib/Analysis/Complex/Harmonic` (by Stefan Kebekus). There the functions are defined on a finite-dimensional inner product space.
