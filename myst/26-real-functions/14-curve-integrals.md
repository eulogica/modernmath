(sec-curve-integrals)=
# Integrals along curves and closed one-forms

A one-form on an open set assigns to every point $x$ a linear map $\omega(x)$, which is applied to vectors at $x$. Its integral along a
curve $\gamma$ is the integral of $\omega(\gamma(t))\gamma'(t)$ over the parameter interval. If $\omega$ is the derivative of a function,
then the integral is the difference of the values of this function at the two end points. So it does not depend on the curve between these
points, and this property characterises the derivatives of functions. For a differentiable one-form there is also a condition on the
derivatives of $\omega$, the condition that $\omega$ is closed. Locally the two conditions are the same, and on a whole open set the
difference between them depends on the topology of the set.

This page contains, as its main results, the characterisation of the one-forms that are derivatives by path independence
({prf:ref}`thm-path-independence`), the Poincaré lemma for one-forms on star-shaped open sets
({prf:ref}`thm-poincare-lemma-for-one-forms`), and the homotopy invariance of the integrals of closed one-forms
({prf:ref}`thm-homotopy-invariance-of-curve-integrals`). Its corollary for simply connected sets
({prf:ref}`cor-closed-one-forms-on-simply-connected-sets`) gives primitives of holomorphic functions and the homotopy form of
Cauchy's integral theorem ({prf:ref}`cor-homotopy-form-of-cauchy-theorem`).

It also contains the definition of the integral along a curve ({prf:ref}`def-curve-integral`) and its rules
({prf:ref}`prop-rules-for-curve-integrals`); the derivative of the integral along a segment
({prf:ref}`lem-derivative-of-the-segment-integral`); the definition of closed and exact one-forms ({prf:ref}`def-closed-one-form`)
with the relation between them ({prf:ref}`prop-criteria-for-closed-one-forms`); and the angular form on the punctured plane, which
is closed and not exact ({prf:ref}`ex-angular-form`).

**Conventions.** On this page $X$ is a real normed space, $E$ is a real Banach space, and $W\subseteq X$ is a nonempty open set.
The Banach space of the bounded linear operators from $X$ to $E$ is denoted by $B(X,E)$. Derivatives of maps between normed spaces are
those of {prf:ref}`def-differentiability-normed-spaces`, and a map of class $C^1$ is a differentiable map with a continuous
derivative. A *path* in a set $A\subseteq X$ is a continuous map $\gamma\colon[a,b]\to A$ on a compact interval with $a<b$ for which
there are $a=t_0<t_1<\dots<t_m=b$ such that $\gamma$ is continuously differentiable on every interval $[t_{j-1},t_j]$, with one-sided
derivatives at the end points. It is a path from $\gamma(a)$ to $\gamma(b)$, and it is *closed* if $\gamma(a)=\gamma(b)$. The segment
from $x$ to $y$ is the set $[x,y]=\{(1-t)x+ty:0\leq t\leq1\}$, and it also denotes the path $t\mapsto(1-t)x+ty$ on $[0,1]$. A set $W$ is
*star-shaped* with respect to $c\in W$ if $[c,x]\subseteq W$ for all $x\in W$.

(sec-cvi-definition)=
## The integral along a curve

:::{prf:definition} Integral of a one-form along a path
:label: def-curve-integral

A *one-form* on a set $A\subseteq X$ with values in $E$ is a map $\omega\colon A\to B(X,E)$. Let $\gamma\colon[a,b]\to A$ be a path,
and let $\omega$ be continuous on $\gamma([a,b])$. The *integral* of $\omega$ along $\gamma$ is

$$
\int_\gamma\omega=\int_a^b\omega(\gamma(t))\,\gamma'(t)\,dt .
$$

The function under the integral is defined and continuous outside a finite set, and it is bounded. The *length* of $\gamma$ is
$\int_a^b\|\gamma'(t)\|\,dt$.
:::

For $X=\mathbb{R}^n$ a one-form is $\omega=\sum_if_i\,dx_i$, where $f_i\colon A\to E$ are functions and $dx_i$ is the $i$-th coordinate.
So $\int_\gamma\omega=\sum_i\int_a^bf_i(\gamma(t))\,\gamma_i'(t)\,dt$. If $E$ is a complex Banach space, $X=\mathbb{C}$, and
$f\colon A\to E$ is continuous, then for the one-form $\omega(z)v=vf(z)$ the integral is the path integral $\int_\gamma f(z)\,dz$ of
{prf:ref}`def-path-integral`.

:::{prf:proposition} Rules for integrals along paths
:label: prop-rules-for-curve-integrals

Let $\gamma\colon[a,b]\to W$ be a path, and let $\omega$ and $\omega'$ be continuous one-forms on $W$ with values in $E$.

1. For $s,t\in\mathbb{R}$ we have $\int_\gamma(s\omega+t\omega')=s\int_\gamma\omega+t\int_\gamma\omega'$.
1. $\big\|\int_\gamma\omega\big\|\leq L\max_{t\in[a,b]}\|\omega(\gamma(t))\|$, where $L$ is the length of $\gamma$.
1. If $\bar\gamma(t)=\gamma(a+b-t)$ is the reversed path, then $\int_{\bar\gamma}\omega=-\int_\gamma\omega$. If $a<c<b$, then the
   integral of $\omega$ along $\gamma$ is the sum of its integrals along the restrictions of $\gamma$ to $[a,c]$ and to $[c,b]$.
1. Let $\varphi\colon[c,d]\to[a,b]$ be a nondecreasing function of class $C^1$ with $\varphi(c)=a$ and $\varphi(d)=b$. Then
   $\int_{\gamma\circ\varphi}\omega=\int_\gamma\omega$.
1. If $f\colon W\to E$ is of class $C^1$, then $\int_\gamma Df=f(\gamma(b))-f(\gamma(a))$. In particular this integral is $0$ if
   $\gamma$ is closed.
:::

:::{prf:proof}
(1), (2), and (3) follow from {prf:ref}`prop-rules-for-integrals-between-two-points`.

(4) Let $a=t_0<\dots<t_m=b$ be points such that $\gamma$ is of class $C^1$ on the intervals between them, and let $c=c_0<\dots<c_m=d$ be
points with $\varphi(c_j)=t_j$. By {prf:ref}`thm-substitution-rule-for-integrals` the integral of
$\varphi'(s)\,\omega(\gamma(\varphi(s)))\gamma'(\varphi(s))$ over $[c_{j-1},c_j]$ is the integral of $\omega(\gamma(t))\gamma'(t)$ over
$[t_{j-1},t_j]$, where $\gamma'$ is the derivative of the restriction of $\gamma$ to this interval. The claim is the sum of these
equations.

(5) By the chain rule ({prf:ref}`thm-chain-rule-normed`) the function $f\circ\gamma$ has the derivative $Df(\gamma(t))\gamma'(t)$
outside a finite set. Now use {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1).
:::

:::{prf:lemma} Derivative of the integral along a segment
:label: lem-derivative-of-the-segment-integral

Let $\omega$ be a continuous one-form on $W$ with values in $E$, let $x\in W$, and let $r>0$ be a number such that $W$ contains the ball
with centre $x$ and radius $r$. Then the function $y\mapsto\int_{[x,y]}\omega$ on this ball is differentiable at the point $x$, and its
derivative there is $\omega(x)$.
:::

:::{prf:proof}
Let $\varepsilon>0$, and let $\delta\in(0,r)$ be a number with $\|\omega(z)-\omega(x)\|\leq\varepsilon$ for all $z$ with $\|z-x\|<\delta$.
The integral of the constant one-form $\omega(x)$ along $[x,y]$ is $\omega(x)(y-x)$. So for $\|y-x\|<\delta$
{prf:ref}`prop-rules-for-curve-integrals`(2) gives

$$
\Big\|\int_{[x,y]}\omega-\omega(x)(y-x)\Big\|=\Big\|\int_{[x,y]}(\omega-\omega(x))\Big\|\leq\varepsilon\,\|y-x\| .
$$
:::

(sec-cvi-closed)=
## Exact and closed one-forms

:::{prf:definition} Exact and closed one-forms
:label: def-closed-one-form

Let $\omega$ be a one-form on $W$ with values in $E$.

1. The one-form $\omega$ is *exact* if there is a differentiable function $f\colon W\to E$ with $Df=\omega$. Such a function is a
   *primitive* of $\omega$.
1. The one-form $\omega$ is *closed* if it is differentiable at every point of $W$ and

   $$
   \big(D\omega(x)u\big)v=\big(D\omega(x)v\big)u\qquad\text{for all }x\in W\text{ and }u,v\in X .
   $$
:::

:::{prf:proposition} Criteria for closed one-forms
:label: prop-criteria-for-closed-one-forms

1. If $f\colon W\to E$ is twice differentiable, then the one-form $Df$ is closed. So every differentiable exact one-form is closed.
1. Let $X=\mathbb{R}^n$, and let $\omega=\sum_if_i\,dx_i$ with differentiable functions $f_i\colon W\to E$. Then $\omega$ is closed if
   and only if $\frac{\partial f_i}{\partial x_j}=\frac{\partial f_j}{\partial x_i}$ on $W$ for all $i$ and $j$.
1. Let $X=\mathbb{C}$, let $E$ be a complex Banach space, and let $f\colon W\to E$ be a function that is differentiable as a function
   of two real variables. Then the one-form $f(z)\,dz$ is closed if and only if $f$ is holomorphic.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-symmetric-second-derivative`(2).

(2) Let $e_1,\dots,e_n$ be the standard basis. We have $(D\omega(x)e_j)e_i=\frac{\partial f_i}{\partial x_j}(x)$. The condition in
{prf:ref}`def-closed-one-form`(2) is bilinear in $u$ and $v$, and so it is enough to have it for the vectors of the basis.

(3) With $z=x+iy$ the one-form is $f\,dx+if\,dy$. By (2) it is closed if and only if
$\frac{\partial f}{\partial y}=i\,\frac{\partial f}{\partial x}$ on $W$. This says that the real derivative $Df(z)$ is multiplication by
the vector $\frac{\partial f}{\partial x}(z)$, that is, that $f$ is complex differentiable at every point.
:::

:::{prf:theorem} Path independence
:label: thm-path-independence

Let $\omega$ be a continuous one-form on $W$ with values in $E$. The following are equivalent.

1. The one-form $\omega$ is exact.
1. If $\gamma$ and $\eta$ are paths in $W$ from $x$ to $y$, for points $x,y\in W$, then $\int_\gamma\omega=\int_\eta\omega$.
1. $\int_\gamma\omega=0$ for every closed path $\gamma$ in $W$.
:::

:::{prf:proof}
(1)$\Rightarrow$(3) is {prf:ref}`prop-rules-for-curve-integrals`(5).

(3)$\Rightarrow$(2) By {prf:ref}`prop-rules-for-curve-integrals`(4) we may assume that $\gamma$ is defined on $[0,1]$ and $\eta$ on
$[1,2]$. The path that is $\gamma$ on $[0,1]$ and $t\mapsto\eta(3-t)$ on $[1,2]$ is closed, and by
{prf:ref}`prop-rules-for-curve-integrals`(3) the integral of $\omega$ along it is $\int_\gamma\omega-\int_\eta\omega$.

(2)$\Rightarrow$(1) Call two points of $W$ equivalent if there is a path in $W$ from one to the other. This is an equivalence relation,
and its classes are open, because every ball in $W$ is contained in one class. Choose a point $c$ in every class. For $x$ in the class of
$c$ let $f(x)$ be the integral of $\omega$ along a path in $W$ from $c$ to $x$. By (2) it does not depend on the path. Let $x\in W$, and
let $B$ be a ball with centre $x$ that is contained in $W$. For $y\in B$ we have $f(y)=f(x)+\int_{[x,y]}\omega$. By
{prf:ref}`lem-derivative-of-the-segment-integral` the function $f$ is differentiable at $x$ with the derivative $\omega(x)$.
:::

:::{prf:theorem} Poincaré lemma for one-forms
:label: thm-poincare-lemma-for-one-forms

Let $W$ be star-shaped with respect to a point $c\in W$, and let $\omega$ be a closed one-form on $W$ with values in $E$. Then the
function

$$
f(x)=\int_{[c,x]}\omega=\int_0^1\omega(c+t(x-c))\,(x-c)\,dt
$$

is a primitive of $\omega$. So on a star-shaped open set every closed one-form is exact.
:::

:::{prf:proof}
Let $x\in W$, and let $B\subseteq W$ be a ball with centre $x$. Let $y\in B$. We show that

$$
\int_{[c,x]}\omega+\int_{[x,y]}\omega=\int_{[c,y]}\omega .
$$ (eq-integral-over-a-triangle)

Then $f(y)-f(x)=\int_{[x,y]}\omega$ for all $y\in B$, and the theorem follows from {prf:ref}`lem-derivative-of-the-segment-integral`.

Let $z(t)=x+t(y-x)$ and $h(s,t)=c+s(z(t)-c)$ for $s,t\in\mathbb{R}$. For $0\leq s,t\leq1$ we have $z(t)\in B$, and so $h(s,t)\in W$,
because $W$ is star-shaped. The map $h$ is continuously differentiable, with the partial derivatives $\partial_sh=z(t)-c$ and
$\partial_th=s(y-x)$. The functions

$$
p=\omega(h)\,\partial_sh\qquad\text{and}\qquad q=\omega(h)\,\partial_th
$$

are defined on an open set that contains $[0,1]^2$, and they are differentiable there. We have
$\frac{\partial}{\partial s}\partial_th=\frac{\partial}{\partial t}\partial_sh=y-x$. By the chain rule and the product rule
({prf:ref}`cor-product-rule`), and because $\omega$ is closed,

$$
\frac{\partial q}{\partial s}-\frac{\partial p}{\partial t}
=\big(D\omega(h)\,\partial_sh\big)\,\partial_th-\big(D\omega(h)\,\partial_th\big)\,\partial_sh=0 .
$$

So Green's theorem for the square $[0,1]^2$ ({prf:ref}`cor-green-theorem-for-rectangles`) gives

$$
\int_0^1p(s,0)\,ds+\int_0^1q(1,t)\,dt-\int_0^1p(s,1)\,ds-\int_0^1q(0,t)\,dt=0 .
$$

The first three integrals are the integrals of $\omega$ along $[c,x]$, $[x,y]$, and $[c,y]$, and the last one is $0$. This is
{eq}`eq-integral-over-a-triangle`.
:::

The derivative of $\omega$ need not be continuous in this theorem. This is important for holomorphic functions, whose derivative is only
known to be continuous after Cauchy's theorem has been proved.

(sec-cvi-homotopy)=
## Homotopic paths

:::{prf:theorem} Homotopy invariance
:label: thm-homotopy-invariance-of-curve-integrals

Let $\omega$ be a closed one-form on $W$ with values in $E$, and let $h\colon[0,1]\times[0,1]\to W$ be a continuous map such that
$\gamma_0(t)=h(t,0)$ and $\gamma_1(t)=h(t,1)$ are paths.

1. If $\sigma_0(s)=h(0,s)$ and $\sigma_1(s)=h(1,s)$ are also paths, then

   $$
   \int_{\gamma_0}\omega+\int_{\sigma_1}\omega=\int_{\gamma_1}\omega+\int_{\sigma_0}\omega .
   $$

1. If $h(0,s)=\gamma_0(0)$ and $h(1,s)=\gamma_0(1)$ for all $s\in[0,1]$, then $\int_{\gamma_0}\omega=\int_{\gamma_1}\omega$.
1. If $h(0,s)=h(1,s)$ for all $s\in[0,1]$, then $\int_{\gamma_0}\omega=\int_{\gamma_1}\omega$. Here all curves $t\mapsto h(t,s)$ are
   closed, and $\sigma_0$ is only assumed to be continuous.
:::

:::{prf:proof}
The preimages under $h$ of the open balls contained in $W$ form an open cover of the compact metric space $[0,1]^2$. By
{prf:ref}`thm-lebesgue-number` there is $n\geq1$ such that for all $i,j\in\{1,\dots,n\}$ the image of the square
$\big[\frac{i-1}n,\frac in\big]\times\big[\frac{j-1}n,\frac jn\big]$ is contained in a ball $B_{ij}\subseteq W$. Balls are convex. So
$\omega$ has a primitive on $B_{ij}$ by {prf:ref}`thm-poincare-lemma-for-one-forms`, and by
{prf:ref}`prop-rules-for-curve-integrals`(5) the integrals of $\omega$ along two paths in $B_{ij}$ with the same end points are
equal.

Let $x_{ij}=h\big(\frac in,\frac jn\big)$ for $0\leq i,j\leq n$. Let $a_{ij}$ be the integral of $\omega$ along $[x_{i-1,j},x_{ij}]$ for
$i\geq1$, and let $b_{ij}$ be the integral of $\omega$ along $[x_{i,j-1},x_{ij}]$ for $j\geq1$. The four points $x_{i-1,j-1}$,
$x_{i,j-1}$, $x_{i-1,j}$, and $x_{ij}$ belong to $B_{ij}$. The two ways from the first of them to the last one give
$a_{i,j-1}+b_{ij}=b_{i-1,j}+a_{ij}$. The sum over all $i$ and $j$ is

$$
\sum_{i=1}^na_{i0}+\sum_{j=1}^nb_{nj}=\sum_{i=1}^na_{in}+\sum_{j=1}^nb_{0j},
$$ (eq-sum-over-the-grid)

because the other terms cancel. The restriction of $\gamma_0$ to $\big[\frac{i-1}n,\frac in\big]$ and the segment $[x_{i-1,0},x_{i0}]$ are
paths in $B_{i1}$ with the same end points. So the first sum in {eq}`eq-sum-over-the-grid` is $\int_{\gamma_0}\omega$, and the third one
is $\int_{\gamma_1}\omega$. In (1) the other two sums are $\int_{\sigma_1}\omega$ and $\int_{\sigma_0}\omega$ for the same reason. In (2)
they are $0$, and in (3) they are equal, because $x_{0j}=x_{nj}$ for all $j$.
:::

:::{prf:corollary} Closed one-forms on simply connected sets
:label: cor-closed-one-forms-on-simply-connected-sets

Let $W$ be simply connected. Then every closed one-form on $W$ with values in $E$ is exact.
:::

:::{prf:proof}
Let $\gamma$ be a closed path in $W$. By {prf:ref}`prop-rules-for-curve-integrals`(4) we may assume that it is defined on $[0,1]$.
Since the fundamental group of $W$ at $\gamma(0)$ is trivial, there is a continuous map $h\colon[0,1]^2\to W$ with $h(t,0)=\gamma(t)$ and
with $h(t,1)=h(0,s)=h(1,s)=\gamma(0)$ for all $s$ and $t$. By {prf:ref}`thm-homotopy-invariance-of-curve-integrals`(2) the integral of
a closed one-form along $\gamma$ is $0$. Now use {prf:ref}`thm-path-independence`.
:::

:::{prf:corollary} Homotopy form of Cauchy's theorem
:label: cor-homotopy-form-of-cauchy-theorem

Let $U\subseteq\mathbb{C}$ be an open set, let $E$ be a complex Banach space, and let $f\colon U\to E$ be a holomorphic function.

1. Let $h\colon[0,1]^2\to U$ be continuous, and let $\gamma_0(t)=h(t,0)$ and $\gamma_1(t)=h(t,1)$ be paths. If $h(0,s)$ and $h(1,s)$ do
   not depend on $s$, or if $h(0,s)=h(1,s)$ for all $s\in[0,1]$, then $\int_{\gamma_0}f(z)\,dz=\int_{\gamma_1}f(z)\,dz$.
1. If $U$ is star-shaped or simply connected, then $f$ has a primitive on $U$, and $\int_\gamma f(z)\,dz=0$ for every closed path
   $\gamma$ in $U$.
:::

:::{prf:proof}
By {prf:ref}`prop-criteria-for-closed-one-forms`(3) the one-form $\omega=f(z)\,dz$ is closed. So (1) is
{prf:ref}`thm-homotopy-invariance-of-curve-integrals`. In (2) the one-form $\omega$ has a primitive $F$ by
{prf:ref}`thm-poincare-lemma-for-one-forms` or by {prf:ref}`cor-closed-one-forms-on-simply-connected-sets`. The real derivative of
$F$ at $z$ is $v\mapsto vf(z)$, and so $F$ is complex differentiable with $F'=f$. The integrals along closed paths are $0$ by
{prf:ref}`thm-path-independence`.
:::

:::{prf:example} Angular form
:label: ex-angular-form

Let $W=\mathbb{R}^2\setminus\{0\}$, and let

$$
\omega=\frac{x\,dy-y\,dx}{x^2+y^2} .
$$

This one-form on $W$ is closed. Its integral along the circle $\gamma(t)=(r\cos t,r\sin t)$ with $0\leq t\leq2\pi$ is $2\pi$ for every
$r>0$. So $\omega$ is not exact, and $W$ is not simply connected. The restriction of $\omega$ to the complement of a closed half-line that
begins at $0$ is exact.
:::

:::{prf:proof}
We have

$$
\frac{\partial}{\partial x}\,\frac x{x^2+y^2}=\frac{y^2-x^2}{(x^2+y^2)^2}=\frac{\partial}{\partial y}\,\frac{-y}{x^2+y^2},
$$

and so $\omega$ is closed by {prf:ref}`prop-criteria-for-closed-one-forms`(2). Along $\gamma$ the function under the integral is
$\frac1{r^2}(r\cos t\cdot r\cos t+r\sin t\cdot r\sin t)=1$. By {prf:ref}`thm-path-independence` the one-form is not exact, and by
{prf:ref}`cor-closed-one-forms-on-simply-connected-sets` the set $W$ is not simply connected. The complement of the half-line
$\{-tv:t\geq0\}$ with $v\neq0$ is star-shaped with respect to $v$. So the last claim follows from
{prf:ref}`thm-poincare-lemma-for-one-forms`.
:::

% history
Rudin's book proves for all $k\geq1$ that closed $k$-forms of class $C^1$ on convex open subsets of $\mathbb{R}^n$ are exact
(Theorem 10.39 of {cite}`Rudin1976`). In an exercise it indicates the shorter argument for one-forms, with integrals over triangles, which is
used in {prf:ref}`thm-poincare-lemma-for-one-forms` (Exercise 10.24 of {cite}`Rudin1976`). Loomis and Sternberg derive the homotopy
invariance for closed one-forms on manifolds from Stokes' theorem, for differentiable homotopies (pp. 449–451 of {cite}`LoomisSternberg1990`).
In complex analysis, Lebl proves the homotopy form of Cauchy's theorem by means of winding numbers (Section 4.5 of {cite}`Lebl2026`). The proof
on this page needs only primitives on balls, and it treats continuous homotopies directly. The idea to deduce Cauchy's theorem for
differentiable functions from a version of Green's theorem without continuous derivatives is in Bochner's paper of 1955
(pp. 230–231 of {cite}`Bochner1955`).

The text follows Mathlib in the choice of the assumptions on $\omega$. Mathlib proves the first formula of
{prf:ref}`thm-homotopy-invariance-of-curve-integrals` for homotopies of class $C^2$, and it treats the Poincaré lemma for convex sets
that need not be open, with derivatives relative to the set.

% formalisation-note

The formalisation links on this page point to Mathlib: to `MeasureTheory.Integral.CurveIntegral.Basic` and
`MeasureTheory.Integral.CurveIntegral.Poincare` (by Yury Kudryashov).
