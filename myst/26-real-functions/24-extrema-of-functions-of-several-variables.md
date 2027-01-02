(sec-extrema-of-functions-of-several-variables)=
# Extrema of functions of several variables

At a maximum or a minimum inside its domain a differentiable function of several variables has the gradient $0$. The points with this property are the critical points. In order to decide what happens at a critical
point one compares the function with a quadratic form, whose coefficients are the second derivatives.

For example, the partial derivatives of $f(x,y)=x^3+y^3-3xy$ are $3x^2-3y$ and $3y^2-3x$. They vanish if $y=x^2$ and $x=y^2$, that is, at the points $(0,0)$ and $(1,1)$. Near $(1,1)$ we have
$$
f(1+u,1+v)=-1+3(u^2-uv+v^2)+u^3+v^3,
$$
and $u^2-uv+v^2\ge\frac12(u^2+v^2)$. So $f$ is greater than $-1$ at all points near $(1,1)$ except $(1,1)$ itself, which is a local minimum. Near $(0,0)$ the function takes both signs: $f(t,-t)=3t^2$ is positive, and $f(t,t)=2t^3-3t^2$ is
negative for small $t\ne0$. Such a point is called a saddle point.

This page contains the following statements.

* {prf:ref}`def-critical-point-and-saddle-point`: critical points and saddle points.
* {prf:ref}`prop-gradient-at-a-local-extremum`: the gradient vanishes at a local extremum.
* {prf:ref}`thm-taylor-formula-of-order-two`: Taylor's formula of order two, with three forms of the remainder.
* {prf:ref}`def-indefinite-matrix` and {prf:ref}`lem-quadratic-form-and-eigenvalues`: definite and indefinite quadratic forms, and their eigenvalues.
* {prf:ref}`thm-second-order-necessary-condition` and {prf:ref}`thm-second-derivative-test-several-variables`: necessary and sufficient conditions of the second order.
* {prf:ref}`cor-second-derivative-test-two-variables`: the test for functions of two variables.
* {prf:ref}`ex-degenerate-critical-points`: critical points that the test does not decide.
* {prf:ref}`thm-global-extrema-several-variables` and {prf:ref}`ex-global-extrema-computed`: greatest and least values.
* {prf:ref}`cor-lagrange-multipliers-on-a-level-set`: Lagrange multipliers for extrema under constraints.
* {prf:ref}`thm-second-order-conditions-on-a-level-set`: conditions of the second order for extrema under constraints.
* {prf:ref}`thm-bordered-hessian-test`: the test with the determinants of the bordered Hessian matrix.
* {prf:ref}`ex-extrema-with-constraints-computed` and {prf:ref}`ex-regression-line`: eigenvalues, products with a given sum, and the line of least squares.

**Conventions.** On this page $n\ge1$, and $U$ is an open subset of $\mathbb{R}^n$. We write $x\cdot y$ for the inner product and $|x|$ for the Euclidean norm. The gradient $\nabla f(a)$ and the Hessian matrix
$\nabla^2f(a)$ are those of {prf:ref}`def-gradient-on-a-hilbert-space`: their entries are the partial derivatives $\partial_if(a)$ and $\partial_i\partial_jf(a)$. Differentiability is that of
{prf:ref}`def-differentiability-normed-spaces`, and functions that are twice differentiable at a point and functions of class $C^k$ are those of {prf:ref}`def-higher-frechet-derivatives`. Local maxima and minima are those of
{prf:ref}`def-local-extremum`. Functions whose partial derivatives up to the order $k$ exist and are continuous are of class $C^k$, by {prf:ref}`thm-partial-derivatives`. Matrices are real. The existence of solutions of equations, and
multipliers for maps between Banach spaces, are on [](#sec-inverse-implicit-functions).

## Critical points

:::{prf:definition} Critical point, saddle point
:label: def-critical-point-and-saddle-point

Let $f\colon U\to\mathbb{R}$ be a function that is differentiable at $a\in U$. The point $a$ is a *critical point*, or *stationary point*, of $f$ if $\nabla f(a)=0$. A critical point $a$ is a *saddle point* of $f$ if every
neighbourhood of $a$ contains points $x,y\in U$ with $f(x)<f(a)<f(y)$.
:::

So a critical point is a saddle point if and only if $f$ has no local extremum there.

:::{prf:proposition} Gradient at a local extremum
:label: prop-gradient-at-a-local-extremum

Let $f\colon U\to\mathbb{R}$ have a local extremum at $a\in U$. If the partial derivative $\partial_if(a)$ exists for some $i$, then it is $0$. If $f$ is differentiable at $a$, then $a$ is a critical point of $f$.
:::

:::{prf:proof}
Let $e_i$ be the $i$-th vector of the standard basis. The function $t\mapsto f(a+te_i)$ is defined for small $|t|$ and has a local extremum at $0$. Its derivative there is $\partial_if(a)$, and it is $0$ by
{prf:ref}`prop-derivative-local-extremum`. If $f$ is differentiable at $a$, all partial derivatives exist, and they are the coordinates of $\nabla f(a)$.
:::

The function $|x|+|y|$ on $\mathbb{R}^2$ has its least value at $(0,0)$, where the partial derivatives do not exist. So one has to look for local extrema among the critical points and the points at which the function is not
differentiable.

:::{prf:theorem} Taylor's formula of order two
:label: thm-taylor-formula-of-order-two

Let $f\colon U\to\mathbb{R}$ be a function and $a\in U$.

1. (Peano's remainder) If $f$ is twice differentiable at $a$, then

   $$
   f(a+h)=f(a)+\nabla f(a)\cdot h+\tfrac12\,h\cdot\nabla^2f(a)h+r(h)\qquad\text{with}\quad\frac{r(h)}{|h|^2}\to0\quad\text{as }h\to0.
   $$

1. (Lagrange's remainder) Let $h\in\mathbb{R}^n$ be such that the segment from $a$ to $a+h$ is contained in $U$, and let $f$ be twice differentiable at all points of this segment. Then there is a number $\theta$ with $0<\theta<1$ and

   $$
   f(a+h)=f(a)+\nabla f(a)\cdot h+\tfrac12\,h\cdot\nabla^2f(a+\theta h)h.
   $$

1. (Integral remainder) If moreover $f$ is of class $C^2$, then

   $$
   f(a+h)=f(a)+\nabla f(a)\cdot h+\int_0^1(1-t)\,h\cdot\nabla^2f(a+th)h\,dt.
   $$
:::

:::{prf:proof}
(1) Let $q(x)=f(a)+\nabla f(a)\cdot(x-a)+\frac12(x-a)\cdot\nabla^2f(a)(x-a)$ and $g=f-q$. The matrix $\nabla^2f(a)$ is symmetric by {prf:ref}`thm-symmetric-second-derivative`(2), so $\nabla q(a+h)=\nabla f(a)+\nabla^2f(a)h$. Since $Df$ is
differentiable at $a$, for every $\varepsilon>0$ there is $\delta>0$ with
$$
|\nabla g(a+h)|=|\nabla f(a+h)-\nabla f(a)-\nabla^2f(a)h|\le\varepsilon|h|\qquad\text{for }|h|<\delta.
$$
On the segment from $a$ to $a+h$ with $|h|<\delta$ the norm of the derivative of $g$ is at most $\varepsilon|h|$. By {prf:ref}`thm-mean-value-inequality-normed`(3) we have $|g(a+h)-g(a)|\le\varepsilon|h|^2$. Here $g(a)=0$ and $g(a+h)=r(h)$.

(2) Let $\varphi(t)=f(a+th)$ for $0\le t\le1$. By the chain rule $\varphi'(t)=\nabla f(a+th)\cdot h$ and $\varphi''(t)=h\cdot\nabla^2f(a+th)h$. By {prf:ref}`thm-taylor-lagrange`(1) with $n=1$ there is $\theta\in(0,1)$ with
$\varphi(1)=\varphi(0)+\varphi'(0)+\frac12\varphi''(\theta)$.

(3) Now $\varphi''$ is continuous. By {prf:ref}`thm-second-fundamental-theorem-of-calculus`, and integration by parts with the function $t-1$, whose derivative is $1$,
$$
\varphi(1)-\varphi(0)=\int_0^1\varphi'(t)\,dt=\Bigl[(t-1)\varphi'(t)\Bigr]_0^1-\int_0^1(t-1)\varphi''(t)\,dt=\varphi'(0)+\int_0^1(1-t)\varphi''(t)\,dt.
$$
:::

## The second derivative

:::{prf:definition} Negative definite and indefinite matrices
:label: def-indefinite-matrix

Let $A$ be a symmetric $n\times n$ matrix. It is *negative definite*, or *negative semidefinite*, if $-A$ is positive definite, or positive semidefinite, in the sense of {prf:ref}`def-positive-definite-matrix`. It is
*indefinite* if there are $h,k\in\mathbb{R}^n$ with $h\cdot Ah>0$ and $k\cdot Ak<0$.
:::

:::{prf:lemma} Quadratic forms and eigenvalues
:label: lem-quadratic-form-and-eigenvalues

Let $A$ be a symmetric $n\times n$ matrix, and let $\lambda$ be its least and $\Lambda$ its greatest eigenvalue. Then
$$
\lambda|h|^2\le h\cdot Ah\le\Lambda|h|^2\qquad\text{for all }h\in\mathbb{R}^n,
$$
with equality on the left if $Ah=\lambda h$, and on the right if $Ah=\Lambda h$. So $A$ is positive definite if and only if $\lambda>0$, negative definite if and only if $\Lambda<0$, and indefinite if and only if $\lambda<0<\Lambda$. If $\det A\ne0$, then $A$ has exactly one of these
three properties.
:::

:::{prf:proof}
By {prf:ref}`thm-finite-dimensional-spectral-theorem` there is an orthonormal basis $e_1,\dots,e_n$ of $\mathbb{R}^n$ with $Ae_i=\lambda_ie_i$, and $\lambda_1,\dots,\lambda_n$ are the eigenvalues. For $h=\sum_ic_ie_i$ we have
$h\cdot Ah=\sum_i\lambda_ic_i^2$ and $|h|^2=\sum_ic_i^2$, and the inequalities follow. The cases of equality are clear. They imply the statements on definite and indefinite matrices. If $\det A\neq0$, no eigenvalue is $0$, so either all
eigenvalues are positive, or all are negative, or there are eigenvalues of both signs.
:::

Sylvester's criterion ({prf:ref}`thm-sylvester-criterion`) describes the positive definite matrices by determinants, without the eigenvalues.

:::{prf:theorem} Necessary condition of the second order
:label: thm-second-order-necessary-condition

Let $f\colon U\to\mathbb{R}$ be twice differentiable at $a\in U$. If $f$ has a local minimum at $a$, then $\nabla f(a)=0$ and $\nabla^2f(a)$ is positive semidefinite. If $f$ has a local maximum at $a$, then $\nabla f(a)=0$ and $\nabla^2f(a)$ is
negative semidefinite.
:::

:::{prf:proof}
The gradient is $0$ by {prf:ref}`prop-gradient-at-a-local-extremum`. Let $f$ have a local minimum at $a$, and let $h\in\mathbb{R}^n$. The function $\varphi(t)=f(a+th)$ has a local minimum at $0$. It is differentiable near $0$ with
$\varphi'(t)=\nabla f(a+th)\cdot h$, and $\varphi''(0)=h\cdot\nabla^2f(a)h$. By {prf:ref}`thm-higher-derivative-test`(3) we have $\varphi''(0)\ge0$. For a local maximum we apply this to $-f$.
:::

:::{prf:theorem} Second derivative test
:label: thm-second-derivative-test-several-variables

Let $f\colon U\to\mathbb{R}$ be twice differentiable at a critical point $a\in U$, and let $A=\nabla^2f(a)$.

1. If $A$ is positive definite, then $f$ has a strict local minimum at $a$. More precisely, if $\lambda$ is the least eigenvalue of $A$ and $\mu<\lambda$, then $f(x)\ge f(a)+\frac\mu2|x-a|^2$ for all $x$ in a neighbourhood of $a$.
1. If $A$ is negative definite, then $f$ has a strict local maximum at $a$.
1. If $A$ is indefinite, then $a$ is a saddle point of $f$.
:::

:::{prf:proof}
Since $\nabla f(a)=0$, {prf:ref}`thm-taylor-formula-of-order-two`(1) gives $f(a+h)-f(a)=\frac12h\cdot Ah+r(h)$ with $r(h)/|h|^2\to0$.

(1) Let $\mu<\lambda$. There is $\delta>0$ with $|r(h)|\le\frac{\lambda-\mu}2|h|^2$ for $|h|<\delta$. By {prf:ref}`lem-quadratic-form-and-eigenvalues`, $f(a+h)-f(a)\ge\frac\lambda2|h|^2-\frac{\lambda-\mu}2|h|^2=\frac\mu2|h|^2$ for these $h$. If $A$ is
positive definite, we can choose $\mu$ with $0<\mu<\lambda$, and then the minimum is strict.

(2) Apply (1) to $-f$.

(3) Let $h\cdot Ah>0$. For $t\neq0$ we have $\frac{f(a+th)-f(a)}{t^2}=\frac12h\cdot Ah+\frac{r(th)}{t^2}$, and the last term tends to $0$ as $t\to0$. So $f(a+th)>f(a)$ for all small $t\ne0$. In the same way $f(a+tk)<f(a)$ for all small $t\neq0$ if
$k\cdot Ak<0$.
:::

If $\det\nabla^2f(a)\ne0$ at a critical point $a$, then one of the three cases applies, by {prf:ref}`lem-quadratic-form-and-eigenvalues`. If $\det\nabla^2f(a)=0$ and the matrix is semidefinite, the second derivatives alone do not decide
whether there is an extremum ({prf:ref}`ex-degenerate-critical-points`).

:::{prf:corollary} Test for two variables
:label: cor-second-derivative-test-two-variables

Let $U\subseteq\mathbb{R}^2$ be open, let $f\colon U\to\mathbb{R}$ be twice differentiable at a critical point $a\in U$, and let
$$
A=\partial_1^2f(a),\qquad B=\partial_1\partial_2f(a),\qquad C=\partial_2^2f(a),\qquad\Delta=AC-B^2.
$$

1. If $\Delta>0$ and $A>0$, then $f$ has a strict local minimum at $a$.
1. If $\Delta>0$ and $A<0$, then $f$ has a strict local maximum at $a$.
1. If $\Delta<0$, then $a$ is a saddle point of $f$.

If $\Delta>0$, then $A\neq0$, so these are all cases with $\Delta\ne0$.
:::

:::{prf:proof}
Let $q(u,v)=Au^2+2Buv+Cv^2$ be the quadratic form of the Hessian matrix. Then
$$
A\,q(u,v)=(Au+Bv)^2+\Delta v^2.
$$
If $\Delta>0$, then $AC>B^2\ge0$, so $A\ne0$. The right side is positive for $(u,v)\ne(0,0)$, so $q(u,v)$ has the sign of $A$, and (1) and (2) follow from {prf:ref}`thm-second-derivative-test-several-variables`.

Let $\Delta<0$. If $A\ne0$, then $A\,q$ is positive at $(1,0)$ and negative at $(-B,A)$, so $q$ takes both signs. If $A=0$, then $B\neq0$, and $q(u,1)=2Bu+C$ takes both signs. So the Hessian matrix is indefinite, and (3) follows from the same theorem.
:::

For the function $f(x,y)=x^3+y^3-3xy$ we have $A=6x$, $B=-3$, $C=6y$, and $\Delta=36xy-9$. So $\Delta=-9$ at $(0,0)$, and $\Delta=27$ and $A=6$ at $(1,1)$, in accordance with the computation at the beginning.

:::{prf:example} Critical points that the test does not decide
:label: ex-degenerate-critical-points

1. The functions $x^2+y^4$, $x^2$, $x^2-y^4$, and $x^2+y^3$ have the critical point $(0,0)$, and the same Hessian matrix there, with $A=2$ and $B=C=0$. The first one has a strict local minimum at $(0,0)$, the second one a local minimum that is not strict, and for the third
   and the fourth one $(0,0)$ is a saddle point, because their values on the $y$-axis are $-y^4$ and $y^3$, and the values on the $x$-axis are $x^2$.
1. (A minimum on every line, but no minimum.) Let $f(x,y)=(y-x^2)(y-2x^2)=y^2-3x^2y+2x^4$. On the line of the points $(ut,vt)$ with $(u,v)\neq(0,0)$ we have

   $$
   f(ut,vt)=v^2t^2-3u^2v\,t^3+2u^4t^4.
   $$

   This is positive for all small $t\ne0$, because of the first term if $v\ne0$, and because it is $2u^4t^4$ if $v=0$. So the restriction of $f$ to every line through $(0,0)$ has a strict local minimum at this point. But $f(x,\frac32x^2)=-\frac14x^4$ is
   negative for $x\ne0$. So $(0,0)$ is a saddle point. Hence it is not enough to study a function on the lines through a critical point.
1. The function $x^3-3xy^2$ is the real part of $(x+iy)^3$. At $(0,0)$ its Hessian matrix is $0$, and $(0,0)$ is a saddle point, because the function is odd and not $0$ on the $x$-axis.
:::

## Greatest and least values

:::{prf:theorem} Greatest and least values
:label: thm-global-extrema-several-variables

Let $S\subseteq\mathbb{R}^n$ be a nonempty set and $f\colon S\to\mathbb{R}$ a function.

1. Let $S$ be closed and $f$ continuous. If $S$ is bounded, or if $f(x)\to\infty$ as $|x|\to\infty$ with $x\in S$, then $f$ has a least value. More generally this holds if for some $x_0\in S$ the set $\{x\in S:f(x)\le f(x_0)\}$ is bounded.
1. If $f$ takes its least value, or its greatest value, at an interior point $a$ of $S$, then either $f$ is not differentiable at $a$, or $a$ is a critical point of $f$. So if $f$ has a least value, this is the least one among the values of $f$ at
   the critical points in the interior of $S$, at the interior points of $S$ at which $f$ is not differentiable, and at the points of $S$ that are not interior points.
1. Let $S$ be open and convex, and let $f$ be convex and differentiable. Then $f$ takes its least value at every critical point. If $f$ is strictly convex, it has at most one critical point.
:::

:::{prf:proof}
(1) If $S$ is bounded, the set $K=\{x\in S:f(x)\le f(x_0)\}$ is bounded for every $x_0\in S$. If $f(x)\to\infty$ as $|x|\to\infty$, there is $r$ with $f(x)>f(x_0)$ for all $x\in S$ with $|x|>r$, and $K$ is bounded too. So let $K$ be
bounded. It is closed in $\mathbb{R}^n$, because $S$ is closed and $f$ is continuous, and it contains $x_0$. So $K$ is compact by {prf:ref}`thm-heine-borel`, and $f$ takes a least value on $K$ at some $a\in K$ by {prf:ref}`thm-extreme-values`. For
$x\in S\setminus K$ we have $f(x)>f(x_0)\ge f(a)$. So $f(a)$ is the least value of $f$ on $S$.

(2) The first statement is {prf:ref}`prop-gradient-at-a-local-extremum` for the restriction of $f$ to the interior of $S$, and it implies the second one.

(3) If $\nabla f(a)=0$, then $f(y)\ge f(a)+\nabla f(a)\cdot(y-a)=f(a)$ for all $y\in S$ by {prf:ref}`thm-first-order-criterion-for-convexity`. If $f$ is strictly convex, this inequality is strict for $y\ne a$, so $a$ is the only point with the
least value, and there is no other critical point.
:::

For greatest values one applies the theorem to $-f$. A function of class $C^2$ on an open convex set is convex if and only if its Hessian matrices are positive semidefinite ({prf:ref}`thm-second-order-criterion-for-convexity`).

:::{prf:example} Greatest and least values that can be computed
:label: ex-global-extrema-computed

1. Let $f(x,y)=x^2+xy+y^2$ on the closed unit disc. The gradient $(2x+y,x+2y)$ vanishes only at $(0,0)$, with $f(0,0)=0$. On the boundary circle we have $f(\cos t,\sin t)=1+\frac12\sin2t$, with the least value $\frac12$ and the greatest value
   $\frac32$. So by {prf:ref}`thm-global-extrema-several-variables`(1) and (2) the least value of $f$ on the disc is $0$, and the greatest value is $\frac32$. It is taken at the points $\pm\frac1{\sqrt2}(1,1)$.
1. Let $f(x,y)=x^4+y^4-4xy$ on $\mathbb{R}^2$. The gradient vanishes if $x^3=y$ and $y^3=x$, so $x^9=x$, and the critical points are $(0,0)$, $(1,1)$, and $(-1,-1)$, with the values $0$, $-2$, and $-2$. By $4xy\le2x^2+2y^2$ we have
   $f(x,y)\ge x^2(x^2-2)+y^2(y^2-2)$, which tends to $\infty$ as $|(x,y)|\to\infty$. So $f$ has the least value $-2$. In {prf:ref}`cor-second-derivative-test-two-variables` we have $\Delta=144x^2y^2-16$. This is negative at $(0,0)$, which is a saddle
   point.
1. (One critical point, and no least value.) Let $f(x,y)=x^2+y^2(1-x)^3$ on $\mathbb{R}^2$. The partial derivatives are $2x-3y^2(1-x)^2$ and $2y(1-x)^3$. If both are $0$, then $x\neq1$, because $2x\ne0$ for $x=1$. So $y=0$ and $x=0$. At the only critical point $(0,0)$
   we have $A=C=2$ and $B=0$, so $f$ has a strict local minimum there. But $f(2,y)=4-y^2$ is not bounded below. For functions of one variable this does not happen: a differentiable function on an
   interval with a local minimum at $a$ and a smaller value at $b$ has another critical point between $a$ and $b$. For if it takes its greatest value on the closed interval between $a$ and $b$ at a point strictly between them, the derivative is $0$ there. Otherwise this value is $f(a)$, and the
   function is constant on this interval near $a$.
:::

## Extrema under constraints

Now the variables are bound by equations, and a function is compared only with its values at the other solutions of these equations. At an extremum its gradient need not be $0$. It is a combination of the gradients of the
functions in the equations.

:::{prf:corollary} Lagrange multipliers in $\mathbb{R}^n$
:label: cor-lagrange-multipliers-on-a-level-set

Let $1\le m<n$, and let $f$ and $g_1,\dots,g_m$ be functions of class $C^1$ from $U$ to $\mathbb{R}$. Let $M$ be the set of the points $x\in U$ with $g_1(x)=\dots=g_m(x)=0$, and let $a\in M$ be a point at which the gradients $\nabla g_1(a),\dots,\nabla g_m(a)$ are linearly independent.
If the restriction of $f$ to $M$ has a local extremum at $a$, then there are numbers $\lambda_1,\dots,\lambda_m\in\mathbb{R}$ with

$$
\nabla f(a)=\lambda_1\nabla g_1(a)+\dots+\lambda_m\nabla g_m(a),
$$ (eq-multipliers-for-a-level-set)

and they are unique. In other words, $a$ is a critical point of $f-\sum_j\lambda_jg_j$.
:::

:::{prf:proof}
The functions $f$ and $g_j$ are strictly differentiable at $a$ by {prf:ref}`thm-continuous-derivatives`(2), and so is the map $g=(g_1,\dots,g_m)\colon U\to\mathbb{R}^m$ by {prf:ref}`prop-derivative-linear-bilinear`(3). The derivatives
$h\mapsto\nabla g_j(a)\cdot h$ are linearly independent, because the gradients are. So {prf:ref}`thm-lagrange-multipliers`(2), applied to the map $g$ and the function $f$, shows that the derivative $h\mapsto\nabla f(a)\cdot h$ is a linear
combination of them. This is {eq}`eq-multipliers-for-a-level-set`. The numbers $\lambda_j$ are unique, again because the gradients are linearly independent.
:::

To find the points $a$, one solves the $n+m$ equations {eq}`eq-multipliers-for-a-level-set` and $g_1(a)=\dots=g_m(a)=0$ for the $n+m$ unknown coordinates of $a$ and numbers $\lambda_j$. The second derivatives of the function $f-\sum_j\lambda_jg_j$
often decide whether there is an extremum at such a point.

:::{prf:theorem} Conditions of the second order on a level set
:label: thm-second-order-conditions-on-a-level-set

Let $1\le m<n$, let $f,g_1,\dots,g_m\colon U\to\mathbb{R}$ be of class $C^2$, let $M=\{x\in U:g_1(x)=\dots=g_m(x)=0\}$, and let $a\in M$ be a point at which $\nabla g_1(a),\dots,\nabla g_m(a)$ are linearly independent. Let
$\lambda_1,\dots,\lambda_m$ be numbers with $\nabla f(a)=\lambda_1\nabla g_1(a)+\dots+\lambda_m\nabla g_m(a)$, and let
$$
A=\nabla^2f(a)-\sum_{j=1}^m\lambda_j\nabla^2g_j(a),\qquad T=\{h\in\mathbb{R}^n:\nabla g_j(a)\cdot h=0\text{ for }1\le j\le m\}.
$$

1. If the restriction of $f$ to $M$ has a local minimum at $a$, then $h\cdot Ah\ge0$ for all $h\in T$. If it has a local maximum, then $h\cdot Ah\le0$ for all $h\in T$.
1. If $h\cdot Ah>0$ for all $h\ne0$ in $T$, then the restriction of $f$ to $M$ has a strict local minimum at $a$. If $h\cdot Ah<0$ for all $h\neq0$ in $T$, it has a strict local maximum at $a$.
1. If there are $h,k\in T$ with $h\cdot Ah>0$ and $k\cdot Ak<0$, then the restriction of $f$ to $M$ has no local extremum at $a$.
:::

:::{prf:proof}
Let $L=f-\sum_j\lambda_jg_j$. Then $\nabla L(a)=0$, $\nabla^2L(a)=A$, and $L=f$ on $M$. For statements on maxima we replace $f$ and $\lambda_j$ by $-f$ and $-\lambda_j$.

(1) Let $h\in T$. By {prf:ref}`lem-curves-in-a-level-set` there is a curve $\gamma\colon(-\varepsilon,\varepsilon)\to U$ of class $C^2$ with $\gamma(0)=a$, $\gamma'(0)=h$, and $\gamma(t)\in M$ for all $t$. The function $\varphi(t)=L(\gamma(t))=f(\gamma(t))$ has a local
minimum at $0$, so $\varphi''(0)\ge0$ by {prf:ref}`thm-higher-derivative-test`(3). We have $\varphi'(t)=\nabla L(\gamma(t))\cdot\gamma'(t)$, and so $\varphi''(0)=h\cdot Ah+\nabla L(a)\cdot\gamma''(0)=h\cdot Ah$.

(2) Suppose that $f$ has no strict local minimum on $M$ at $a$. Then there are points $x_k\in M\setminus\{a\}$ with $x_k\to a$ and $f(x_k)\le f(a)$. Let $s_k=|x_k-a|$ and $u_k=(x_k-a)/s_k$. The unit sphere is compact, so we may assume, after passing to a
subsequence, that $u_k\to u$ with $|u|=1$. Since $g_j$ is differentiable at $a$,
$$
0=\frac{g_j(x_k)-g_j(a)}{s_k}\longrightarrow\nabla g_j(a)\cdot u,
$$
so $u\in T$. By {prf:ref}`thm-taylor-formula-of-order-two`(1) for $L$,
$$
0\ge\frac{f(x_k)-f(a)}{s_k^2}=\frac{L(x_k)-L(a)}{s_k^2}=\frac12u_k\cdot Au_k+\frac{r(x_k-a)}{s_k^2}\longrightarrow\frac12u\cdot Au.
$$
So $u\cdot Au\le0$ with $u\ne0$ in $T$, and the assumption of (2) does not hold.

(3) This follows from (1).
:::

The matrix $A$ contains the second derivatives of the functions $g_j$. It is not enough to consider the Hessian matrix of $f$ on $T$. The theorem is the case without inequalities of {prf:ref}`thm-second-order-kkt-conditions`, where
the multipliers have the opposite sign.

The condition in (2) can be tested with determinants. In the next theorem $B$ is the matrix with the rows $\nabla g_1(a),\dots,\nabla g_m(a)$, and $T$ is the set of the $h$ with $Bh=0$. The rows are linearly independent, so one can number the
variables in such a way that the first $m$ columns of $B$ are linearly independent.

:::{prf:theorem} Bordered Hessian matrix
:label: thm-bordered-hessian-test

Let $1\le m<n$, let $A$ be a symmetric $n\times n$ matrix, and let $B$ be an $m\times n$ matrix whose first $m$ columns are linearly independent. For $m<r\le n$ let $A_r$ consist of the first $r$ rows and columns of $A$, let $B_r$ consist of the first $r$ columns of
$B$, and let
$$
H_r=\begin{pmatrix}0&B_r\\B_r^{\mathsf T}&A_r\end{pmatrix},
$$
which is a symmetric matrix with $m+r$ rows.

1. We have $h\cdot Ah>0$ for all $h\ne0$ with $Bh=0$ if and only if $(-1)^m\det H_r>0$ for $r=m+1,\dots,n$.
1. We have $h\cdot Ah<0$ for all $h\neq0$ with $Bh=0$ if and only if $(-1)^r\det H_r>0$ for $r=m+1,\dots,n$.
1. If $\det H_n\ne0$ and the conditions in (1) and (2) do not hold, then $h\cdot Ah$ takes positive and negative values on the set of the $h$ with $Bh=0$.
:::

:::{prf:proof}
Let $B_m$ and $A_m$ consist of the first $m$ columns of $B$ and of the first $m$ rows and columns of $A$. So $B_m$ is invertible. Let $B'$ be the matrix of the last $n-m$ columns of $B$, and let $S=-B_m^{-1}B'$. The solutions of $Bh=0$ are the vectors
$h=\binom{Su}u$ with $u\in\mathbb{R}^{n-m}$. Let $E$ be the symmetric matrix with $n-m$ rows such that $\binom{Su}u\cdot A\binom{Su}u=u\cdot Eu$ for all $u$.

Let $m<r\le n$, and let $E_r$ consist of the first $r-m$ rows and columns of $E$. We show that

$$
\det H_r=(-1)^m(\det B_m)^2\det E_r.
$$ (eq-bordered-determinant)

Let $S_r$ consist of the first $r-m$ columns of $S$, and let $P=\begin{pmatrix}1_m&S_r\\0&1_{r-m}\end{pmatrix}$. Then $B_rP=(B_m\ \ 0)$, and
$$
P^{\mathsf T}A_rP=\begin{pmatrix}A_m&C\\C^{\mathsf T}&E_r\end{pmatrix}
$$
with some matrix $C$. Let $Q$ be the block matrix with the diagonal blocks $1_m$ and $P$ and zeros elsewhere. Since $\det Q=1$,
$$
\det H_r=\det(Q^{\mathsf T}H_rQ)=\det\begin{pmatrix}0&B_m&0\\B_m^{\mathsf T}&A_m&C\\0&C^{\mathsf T}&E_r\end{pmatrix}.
$$
In this matrix we multiply the first block of columns on the right by $(B_m^{\mathsf T})^{-1}C$ and subtract the result from the last block of columns. Then the block $C$ becomes $0$, and the other blocks of the last column do not change. So
$$
\det H_r=\det\begin{pmatrix}0&B_m\\B_m^{\mathsf T}&A_m\end{pmatrix}\det E_r.
$$
When the first $m$ columns of the remaining matrix are exchanged with the last $m$ ones, the determinant is multiplied by $(-1)^m$, and the new matrix has the blocks $B_m$ and $B_m^{\mathsf T}$ on the diagonal and the block $0$ above it. This proves
{eq}`eq-bordered-determinant`.

(1) The condition says that $E$ is positive definite. By {prf:ref}`thm-sylvester-criterion`(1) this holds if and only if $\det E_r>0$ for $r=m+1,\dots,n$, and the claim follows from {eq}`eq-bordered-determinant`.

(2) The condition says that $-E$ is positive definite, that is, $(-1)^{r-m}\det E_r>0$ for $r=m+1,\dots,n$. By {eq}`eq-bordered-determinant` the number $(-1)^{r-m}\det E_r$ has the sign of $(-1)^{r-m}(-1)^m\det H_r=(-1)^r\det H_r$.

(3) If $\det H_n\ne0$, then $\det E\ne0$. So $E$ is positive definite, negative definite, or indefinite by {prf:ref}`lem-quadratic-form-and-eigenvalues`.
:::

For two variables and one constraint $g=0$ there is only one determinant. Let $f$ and $g$ be of class $C^2$, and let $a$ be a point with $g(a)=0$, $\nabla g(a)\ne0$, and $\nabla f(a)=\lambda\nabla g(a)$. With $L=f-\lambda g$ the determinant is
$$
D=\det\begin{pmatrix}0&\partial_1g&\partial_2g\\\partial_1g&\partial_1^2L&\partial_1\partial_2L\\\partial_2g&\partial_1\partial_2L&\partial_2^2L\end{pmatrix},
$$
taken at the point $a$. If $D<0$, then $f$ has a strict local minimum on the curve $g=0$ at $a$, and if $D>0$, a strict local maximum. It does not matter which one of the numbers $\partial_1g(a)$ and $\partial_2g(a)$ is different from $0$,
because $D$ does not change when the variables are exchanged.

:::{prf:example} Extrema under constraints
:label: ex-extrema-with-constraints-computed

1. Let $f(x,y)=x+2y$ and $g(x,y)=x^2+y^2-5$. The equations $1=2\lambda x$, $2=2\lambda y$, and $x^2+y^2=5$ have the solutions $(1,2)$ with $\lambda=\frac12$, and $(-1,-2)$ with $\lambda=-\frac12$. At $(1,2)$ we have

   $$
   D=\det\begin{pmatrix}0&2&4\\2&-1&0\\4&0&-1\end{pmatrix}=20>0,
   $$

   so $f$ has a strict local maximum on the circle there. At $(-1,-2)$ we get $D=-20$, and a strict local minimum. The circle is compact, so the greatest and the least value of $f$ on it are $5$ and $-5$.
1. Let $A$ be a symmetric $n\times n$ matrix with $n\ge2$, let $f(x)=x\cdot Ax$, and let $g(x)=|x|^2-1$. The equation $\nabla f(a)=\lambda\nabla g(a)$ says that $Aa=\lambda a$. So the points to consider on the unit sphere are the eigenvectors $a$ of norm $1$, the multiplier is the
   eigenvalue, and $f(a)=\lambda$. The Hessian matrix of $f-\lambda g$ is $2(A-\lambda1_n)$, and $T$ is the set of the vectors orthogonal to $a$. It is spanned by eigenvectors of $A$. So if $\lambda$ is neither the least nor the greatest eigenvalue, then $f$ has no
   local extremum on the sphere at $a$. If $\lambda$ is the least eigenvalue and the space of its eigenvectors has dimension $1$, then $f$ has a strict local minimum on the sphere at $a$.
1. Let $s>0$, and let $f(x)=x_1x_2\cdots x_n$ on the set $K$ of the points $x$ with $x_i\ge0$ for all $i$ and $x_1+\dots+x_n=s$, where $n\geq2$. The set $K$ is compact, so $f$ has a greatest value on it. It is positive, so it is taken at a point $a$ with
   $a_i>0$ for all $i$. By {prf:ref}`cor-lagrange-multipliers-on-a-level-set` with $g(x)=x_1+\dots+x_n-s$ we have $\frac{f(a)}{a_i}=\lambda$ for all $i$. So all $a_i$ are equal to $\frac sn$, and the greatest value is $(\frac sn)^n$. This is the inequality
   $(x_1\cdots x_n)^{1/n}\le\frac1n(x_1+\dots+x_n)$ between the geometric and the arithmetic mean.
:::

:::{prf:example} The line of least squares
:label: ex-regression-line

Let $(x_1,y_1),\dots,(x_N,y_N)$ be points of the plane with $N\ge2$, and suppose that the numbers $x_1,\dots,x_N$ are not all equal. We look for the line $y=\alpha x+\beta$ for which
$$
F(\alpha,\beta)=\sum_{i=1}^N(y_i-\alpha x_i-\beta)^2
$$
is as small as possible. Let $\bar x$ and $\bar y$ be the means of the numbers $x_i$ and $y_i$. The equation $\partial_\beta F=0$ says that $\bar y=\alpha\bar x+\beta$. The equation $\partial_\alpha F=0$ says that
$\sum_ix_i(y_i-\alpha x_i-\beta)=0$. We insert $\beta=\bar y-\alpha\bar x$ and subtract the sum $\bar x\sum_i(y_i-\alpha x_i-\beta)=0$. This gives
$$
\alpha=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},\qquad\beta=\bar y-\alpha\bar x.
$$
So there is exactly one critical point. The Hessian matrix of $F$ is the same at all points, with $\partial_\alpha^2F=2\sum_ix_i^2>0$ and
$$
\Delta=4\Bigl(N\sum_ix_i^2-\bigl(\textstyle\sum_ix_i\bigr)^2\Bigr)=4N\sum_i(x_i-\bar x)^2>0.
$$
So it is positive definite by {prf:ref}`thm-sylvester-criterion`, $F$ is strictly convex by {prf:ref}`thm-second-order-criterion-for-convexity`, and $F$ takes its least value at the critical point and only there. The general problem of least squares, for linear maps between Hilbert spaces, is in {prf:ref}`prop-least-squares`.
:::

% history

The treatise of Genocchi on the differential calculus, which Peano published in 1884 with many
additions, gives proofs of the necessary and of the sufficient conditions for several variables
(nos. 133–136, pp. 195–199 of {cite}`GenocchiPeano1884`). Peano introduces there definite and
indefinite forms of any degree and proves that the remainder in Taylor's formula is small in
comparison with a definite form (no. 130, pp. 185–190 of {cite}`GenocchiPeano1884`). In the
annotations he criticises the rules in several textbooks of his time, and refutes one of them with
the function $(y^2-2px)(y^2-2qx)$ (Annotations to nos. 133–136 of {cite}`GenocchiPeano1884`). The
method of multipliers for extrema under constraints is in the same book (no. 138, pp. 202–203 of
{cite}`GenocchiPeano1884`).

De la Vallée Poussin points out in his *Cours d'analyse* that the test needs the second
derivatives only at the point itself, if the first derivatives are differentiable there (no. 166,
pp. 160–162 of {cite}`ValleePoussin1914`). For extrema under constraints he shows that the second
differential of $f$ can be computed with the function $f-\sum_j\lambda_jg_j$ (no. 176, pp. 177–178
of {cite}`ValleePoussin1914`). Hancock's book of 1917 reduces the question for extrema under
constraints to the sign of a quadratic form on the solutions of linear equations. It decides this
by the signs of the roots of an equation with a determinant, and gives an argument of Weierstrass
that all its roots are real (Chapter VI, pp. 96–117 of {cite}`Hancock1917`).

The second derivative test, {prf:ref}`ex-degenerate-critical-points`(2), and
{prf:ref}`cor-lagrange-multipliers-on-a-level-set` are in the textbook of Apostol (Sections 13.6
and 13.7 of {cite}`Apostol1974`). Taylor's formula with the integral remainder is in the one of Knapp (Theorem 3.11 of {cite}`Knapp2016c`).

% formalisation-note

In Mathlib, the vanishing of the derivative at a local extremum is in `Mathlib/Analysis/Calculus/LocalExtr/Basic.lean`, for partial derivatives in `LineDeriv.lean` of the same directory, and the multipliers are in `Mathlib/Analysis/Calculus/LagrangeMultipliers.lean` (all by Yury Kudryashov). Taylor's
formula with the integral remainder is in `Mathlib/Analysis/Calculus/TaylorIntegral.lean` (by Moritz Doll), and the least value of a continuous function that tends to infinity in `Mathlib/Topology/Order/Compact.lean` (by Patrick
Massot and Yury Kudryashov). The second derivative test in Mathlib is for functions of one variable; for several variables it was not found there at this commit. Tau Ceti has the necessary and the sufficient condition of the second order on normed spaces in
`TauCeti/Analysis/Calculus/DerivativeTest.lean`, Peano's remainder in `TauCeti/Analysis/Calculus/SecondOrderExpansion.lean`, and the sufficient condition on a set in
`TauCeti/Analysis/Calculus/LocalExtr/QuadraticGrowth.lean`. The bounds for a quadratic form by the eigenvalues are in `TauCeti/Analysis/Matrix/Eigenvalues/Basic.lean`, and the least value of a convex function at a critical point in
`TauCeti/Analysis/Variational/FirstVariation.lean` (all by the Tau Ceti contributors). The criterion with the bordered Hessian matrix was not found in Mathlib or Tau Ceti at these commits.
