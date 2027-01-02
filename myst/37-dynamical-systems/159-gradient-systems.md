(sec-gradient-systems)=
# Gradient systems

A gradient system is the differential equation $x'=-\nabla V(x)$ for a function $V$ of several variables. Its solutions always move in the
direction in which $V$ decreases fastest, like water that runs down a hillside.

Along a solution the function $V$ decreases, and the speed of the decrease is $|\nabla V|^2$. So a solution cannot come back to a point
that it has left, and there are no oscillations. A bounded solution can only approach critical points of $V$. In this sense gradient
systems are the opposite of Hamiltonian systems ([](#sec-hamiltonian-systems)), which keep their energy.

One expects that a bounded solution tends to one critical point, and that the stable equilibria are the minima of $V$. Both are true if the
critical points are isolated, but there are smooth functions for which they are false. The Łojasiewicz inequality is a condition on $V$ that
makes them true.

This page contains the following statements.

* {prf:ref}`def-gradient-system` and {prf:ref}`prop-which-fields-are-gradients`: gradient systems, and the vector fields that are
  gradients.
* {prf:ref}`thm-descent-along-gradient-systems` and {prf:ref}`thm-limit-sets-of-gradient-systems`: the decrease of $V$, and the limit sets.
* {prf:ref}`prop-linear-part-of-a-gradient-system`, {prf:ref}`thm-stability-of-critical-points`, and {prf:ref}`ex-minima-and-stability`:
  the stability of critical points.
* {prf:ref}`thm-basins-of-minima`: the basins of the minima, and critical points between them.
* {prf:ref}`thm-gradient-systems-of-convex-functions`: convex functions.
* {prf:ref}`def-lojasiewicz-inequality`, {prf:ref}`prop-lojasiewicz-at-nondegenerate-points`, {prf:ref}`thm-lojasiewicz-convergence`, and
  {prf:ref}`cor-stable-if-and-only-if-minimum`: the Łojasiewicz inequality, the convergence of the solutions, and its speed.
* {prf:ref}`ex-gradient-orbit-without-limit`, {prf:ref}`ex-double-well-gradient`, and {prf:ref}`ex-least-squares-gradient`: a bounded
  solution without a limit, the double well, and least squares.

**Conventions.** On this page $O\subseteq\mathbb{R}^n$ is nonempty and open with $n\ge1$, and $V\colon O\to\mathbb{R}$ is of class $C^2$.
The gradient $\nabla V$ and the Hessian matrix $\nabla^2V$ are those of {prf:ref}`def-gradient-on-a-hilbert-space` for the Euclidean scalar
product $\langle\cdot,\cdot\rangle$ of $\mathbb{R}^n$. For $x\in O$ let $t\mapsto\varphi_t(x)$ be the maximal solution of $x'=-\nabla V(x)$
with the value $x$ at the time $0$, and let $J(x)$ be its interval ({prf:ref}`cor-flow-of-an-autonomous-equation`). If
$[0,\infty)\subseteq J(x)$, then $\omega(x)$ is the set of all limits in $O$ of sequences $\varphi_{t_k}(x)$ with $t_k\to\infty$
({prf:ref}`def-limit-set`). A point $a\in O$ with $\nabla V(a)=0$ is a *critical point* of $V$. It is *isolated* if it has a neighbourhood
without other critical points. A *local minimum* is a point $a\in O$ with $V\ge V(a)$ near $a$, and it is *strict* if $V(x)>V(a)$ for all
$x\ne a$ near $a$. Stable equilibria and basins of attraction are those of {prf:ref}`def-stability-of-equilibria`.

(sec-descent-along-gradient-systems)=
## Descent

:::{prf:definition} Gradient system
:label: def-gradient-system

The *gradient system* of the function $V$ is the differential equation

$$
x'=-\nabla V(x),\qquad\text{that is,}\qquad x_i'=-\frac{\partial V}{\partial x_i}(x)\quad(1\le i\le n).
$$ (eq-gradient-system)

The function $V$ is called a *potential* of the system. The equilibria of the system are the critical points of $V$.
:::

:::{prf:proposition} Which fields are gradients
:label: prop-which-fields-are-gradients

Let $f\colon O\to\mathbb{R}^n$ be of class $C^1$.

1. If $f=-\nabla V$, then the matrix $Df(x)$ is symmetric for every $x\in O$.
1. If $O$ is star-shaped with respect to a point and $Df(x)$ is symmetric for every $x\in O$, then $f=-\nabla V$ for a function $V$ of
   class $C^2$, which is unique up to a constant.

In particular every equation $x'=f(x)$ on an open interval is a gradient system.
:::

:::{prf:proof}
(1) We have $Df(x)=-\nabla^2V(x)$, and the second derivative is symmetric by {prf:ref}`thm-symmetric-second-derivative`.

(2) By {prf:ref}`prop-criteria-for-closed-one-forms`(2) the one-form $\sum_if_i\,dx_i$ is closed. So it has a primitive $W$ by the Poincaré
lemma ({prf:ref}`thm-poincare-lemma-for-one-forms`), that is, $\nabla W=f$. Let $V=-W$. Since $f$ is of class $C^1$, $V$ is of class $C^2$.
The difference of two such functions has the derivative $0$ on the connected set $O$, and so it is constant.
:::

:::{prf:theorem} Descent
:label: thm-descent-along-gradient-systems

Let $x\colon J\to O$ be a solution of {eq}`eq-gradient-system` on an interval $J$.

1. For all $t\in J$ we have $\frac{d}{dt}V(x(t))=-|\nabla V(x(t))|^2=-|x'(t)|^2$. For all $r\le s$ in $J$

   $$
   \int_r^s|x'(t)|^2\,dt=V(x(r))-V(x(s)),
   $$

   and $|x(s)-x(r)|^2\le(s-r)\bigl(V(x(r))-V(x(s))\bigr)$.
1. If $x$ is not constant, then $V\circ x$ is strictly decreasing. So there are no periodic solutions other than the constant ones, and
   there are no homoclinic orbits. If $x(t)\to a$ as $t\to-\infty$ and $x(t)\to b$ as $t\to\infty$ for a solution that is not constant, and
   $a,b\in O$, then $V(a)>V(b)$.
1. The solution is orthogonal to the level sets of $V$: if $c$ is a differentiable curve in a level set of $V$ with $c(0)=x(t)$, then
   $\langle c'(0),x'(t)\rangle=0$.
1. Let $O=\mathbb{R}^n$, and let $V$ be bounded below. Then every maximal solution is defined for all $t\ge0$, and
   $\int_0^\infty|\nabla V(x(t))|^2\,dt<\infty$.
:::

:::{prf:proof}
(1) By the chain rule $\frac{d}{dt}V(x(t))=\langle\nabla V(x(t)),x'(t)\rangle=-|\nabla V(x(t))|^2$. Integration gives the second formula.
By the Cauchy–Schwarz inequality

$$
|x(s)-x(r)|^2\le\Bigl(\int_r^s|x'(t)|\,dt\Bigr)^2\le(s-r)\int_r^s|x'(t)|^2\,dt .
$$

(2) If $\nabla V(x(t))=0$ for one $t$, then $x(t)$ is an equilibrium, and the solution is constant. Otherwise the derivative of $V\circ x$
is negative everywhere. So $V\circ x$ is strictly decreasing, and the solution does not take the same value twice. In the last claim
$V(a)=\lim_{t\to-\infty}V(x(t))>\lim_{t\to\infty}V(x(t))=V(b)$, and this excludes $a=b$.

(3) The function $s\mapsto V(c(s))$ is constant. So $0=\langle\nabla V(c(0)),c'(0)\rangle=-\langle x'(t),c'(0)\rangle$.

(4) Let $m$ be a lower bound of $V$, and let $\beta$ be the right end of the interval of the maximal solution with $x(0)=x_0$. If
$\beta<\infty$, then $|x(t)-x_0|^2\le\beta(V(x_0)-m)$ for $0\le t<\beta$ by (1), in contradiction to
{prf:ref}`cor-bounded-solutions-ode`(2). So $\beta=\infty$. The integral of $|\nabla V(x(t))|^2$ over $[0,s]$ is at most $V(x_0)-m$ for all
$s$.
:::

:::{prf:theorem} Limit sets
:label: thm-limit-sets-of-gradient-systems

Let $x\in O$ with $[0,\infty)\subseteq J(x)$.

1. All points of $\omega(x)$ are critical points of $V$, and $V$ has the same value $\inf_{t\ge0}V(\varphi_t(x))$ at all of them.
1. Suppose that $\varphi_t(x)\in K$ for all $t\ge0$ and a compact set $K\subseteq O$. Then $\omega(x)$ is nonempty, compact, and connected.
   The distance of $\varphi_t(x)$ from $\omega(x)$ and the velocity $\nabla V(\varphi_t(x))$ tend to $0$ as $t\to\infty$.
1. If moreover all critical points in $K$ are isolated, then $\varphi_t(x)$ tends to a critical point as $t\to\infty$.
:::

:::{prf:proof}
(1) The function $t\mapsto V(\varphi_t(x))$ is nonincreasing. Let $c\in[-\infty,\infty)$ be its limit for $t\to\infty$, which is its
infimum. Let $y\in\omega(x)$ and $\varphi_{t_k}(x)\to y$ with $t_k\to\infty$. Then $V(y)=c$. For small $s>0$ we have
$\varphi_{t_k+s}(x)=\varphi_s(\varphi_{t_k}(x))\to\varphi_s(y)$, and so $V(\varphi_s(y))=c$ as well. By
{prf:ref}`thm-descent-along-gradient-systems`(2) the solution through $y$ is constant.

(2) The closure $S$ of $\{\varphi_t(x):t\ge0\}$ is a compact subset of $K$, and it is forward invariant by the continuity of the solutions
in the initial values and by {prf:ref}`thm-solutions-leave-compact-sets`(3). So $\varphi$ is a semiflow on $S$, and the claims on
$\omega(x)$ follow from {prf:ref}`thm-limit-set-of-a-trajectory-in-a-compact-set`. The function $|\nabla V|$ is uniformly continuous on
$K$, and it is $0$ on $\omega(x)$. So it tends to $0$ along the solution.

(3) The set of the critical points in $K$ is compact and discrete. So it is finite. A connected nonempty finite set has one point, and (2)
gives the claim.
:::

In (3) it suffices that the critical points in $K$ with the value $\inf_tV(\varphi_t(x))$ are isolated. Without such a condition the limit
need not exist, see {prf:ref}`ex-gradient-orbit-without-limit`.

(sec-stability-of-critical-points)=
## Stability of critical points

:::{prf:proposition} Linear part
:label: prop-linear-part-of-a-gradient-system

Let $a$ be a critical point of $V$.

1. The linear part of the system at $a$ is the symmetric matrix $-\nabla^2V(a)$. All its eigenvalues are real. So for $n=2$ it is neither a
   focus nor a centre.
1. The equilibrium $a$ is exponentially stable if and only if $\nabla^2V(a)$ is positive definite. It is unstable if $\nabla^2V(a)$ has a
   negative eigenvalue.
1. If $\nabla^2V(a)$ is invertible, then $a$ is an isolated critical point.
:::

:::{prf:proof}
(1) The derivative of $-\nabla V$ at $a$ is $-\nabla^2V(a)$. It is symmetric, and symmetric real matrices have real eigenvalues by
{prf:ref}`thm-finite-dimensional-spectral-theorem`. The eigenvalues of a focus and of a centre are not real.

(2) A symmetric matrix is positive definite if and only if all its eigenvalues are positive. So the claims are those of
{prf:ref}`thm-stability-by-linearisation`.

(3) By the inverse function theorem $\nabla V$ is injective near $a$.
:::

:::{prf:theorem} Stability of critical points
:label: thm-stability-of-critical-points

Let $a\in O$ be a critical point of $V$.

1. If $a$ is a strict local minimum of $V$, then $a$ is stable.
1. The point $a$ is asymptotically stable if and only if it is a local minimum of $V$ and an isolated critical point. In this case the
   local minimum is strict.
1. If $a$ is an isolated critical point and not a local minimum of $V$, then $a$ is unstable.
:::

:::{prf:proof}
(1) The derivative of $V$ along the solutions is $-|\nabla V|^2\le0$. So $V$ is a Lyapunov function for $a$ on a neighbourhood of $a$, and
{prf:ref}`thm-lyapunov-stability-theorem`(1) applies.

(2) Let $a$ be a local minimum and an isolated critical point, and let $B$ be an open ball about $a$ in which $V\ge V(a)$ and which
contains no other critical point. If $b\in B$ and $V(b)=V(a)$, then $b$ is a local minimum and hence a critical point, so that $b=a$. So
the local minimum is strict, and $V$ is a strict Lyapunov function for $a$ on $B$. Hence $a$ is asymptotically stable by
{prf:ref}`thm-lyapunov-stability-theorem`(2).

Conversely, let $a$ be asymptotically stable, and let $x\ne a$ be a point of its basin. Then $x$ is not critical, because the constant
solution $x$ does not tend to $a$. So $V(\varphi_t(x))$ is strictly decreasing with the limit $V(a)$, and $V(x)>V(a)$. Since the basin is a
neighbourhood of $a$, $a$ is a strict local minimum and an isolated critical point.

(3) Let $B\subseteq O$ be a closed ball about $a$ that contains no other critical point. Suppose that $a$ is stable. Then there is a
neighbourhood $N$ of $a$ such that the forward orbits of its points are contained in $B$. Since $a$ is not a local minimum, there is
$x\in N$ with $V(x)<V(a)$. By {prf:ref}`thm-limit-sets-of-gradient-systems` the set $\omega(x)$ is nonempty and consists of critical points
in $B$. So $\omega(x)=\{a\}$, and $V(a)=\inf_tV(\varphi_t(x))\le V(x)$, a contradiction.
:::

:::{prf:example} Minima and stability
:label: ex-minima-and-stability

Let $w(s)=s^6(2+\sin\frac1s)$ and $v(s)=s^6\sin\frac1s$ for $s\ne0$, and $w(0)=v(0)=0$. These functions are of class $C^2$ on $\mathbb{R}$.

1. For the function $V=w$ on $\mathbb{R}$ the point $0$ is a strict local minimum, and it is stable but not asymptotically stable.
1. For the function $V=v$ on $\mathbb{R}$ the point $0$ is stable, but it is not a local minimum.
1. For the function $V(x,y)=e^{-x}w(y)$ on $\mathbb{R}^2$ the point $(0,0)$ is a local minimum, but it is unstable.
:::

:::{prf:proof}
For $s\ne0$

$$
v'(s)=6s^5\sin\tfrac1s-s^4\cos\tfrac1s,\qquad w'(s)=12s^5+v'(s),
$$

and $v''(s)$ is the sum of $-s^2\sin\frac1s$ and of terms with the factors $s^3$ and $s^4$. So these functions have the limit $0$ at $0$,
and $v$ and $w$ are of class $C^2$. At the points $s=\frac1{k\pi}$ with $k\in\mathbb{Z}$ and large $|k|$ the sign of $v'(s)$ and of $w'(s)$
is the sign of $-\cos k\pi$. So both functions have critical points $s>0$ and $s<0$ that are arbitrarily near to $0$.

(1) and (2) Let $V$ be one of the two functions. A solution on $\mathbb{R}$ that starts between two critical points stays between them.
Since there are critical points near $0$ on both sides, $0$ is stable. It is not asymptotically stable, because it is not isolated as a
critical point. We have $w(s)\ge s^6>0$ for $s\ne0$, and $v$ has positive and negative values near $0$.

(3) We have $V\ge0=V(0,0)$. The system is $x'=e^{-x}w(y)$, $y'=-e^{-x}w'(y)$. Let $y_k\to0$ be critical points of $w$ with $y_k\ne0$. The
solution with the initial value $(0,y_k)$ is $y(t)=y_k$, $x(t)=\log(1+w(y_k)t)$, and it is unbounded, since $w(y_k)>0$. The initial values
tend to $(0,0)$. So $(0,0)$ is unstable.
:::

By {prf:ref}`thm-stability-of-critical-points`(2) and (3) the critical points near the given one are essential in these examples. For real
analytic functions the stable critical points are the local minima, see {prf:ref}`cor-stable-if-and-only-if-minimum`.

:::{prf:theorem} Basins of the minima
:label: thm-basins-of-minima

Let $V\colon\mathbb{R}^n\to\mathbb{R}$ be a function of class $C^2$ with $V(x)\to\infty$ as $|x|\to\infty$, and suppose that all critical
points of $V$ are isolated.

1. Every maximal solution is defined for all $t\ge0$ and tends to a critical point as $t\to\infty$.
1. If $V$ has more than one local minimum, then $V$ has a critical point that is not a local minimum.
1. Let $a$ be a local minimum with the basin of attraction $B$. Then $B$ is open, and every point of the boundary of $B$ belongs to a
   solution that tends to a critical point that is not a local minimum.
:::

:::{prf:proof}
(1) The set $K=\{V\le V(x)\}$ is closed and bounded, and the solution of $x$ stays in it for $t\ge0$. The function $V$ has a minimum on
$K$, which is a lower bound of $V$. So the claim follows from {prf:ref}`thm-descent-along-gradient-systems`(4) and
{prf:ref}`thm-limit-sets-of-gradient-systems`(3).

(2) and (3) By {prf:ref}`thm-stability-of-critical-points`(2) every local minimum is asymptotically stable. So its basin is open by
{prf:ref}`prop-basin-of-attraction`, and basins of different critical points are disjoint. Let $x$ be a boundary point of $B$. By (1) $x$
tends to a critical point $c$. If $c$ were a local minimum, then its basin would be an open neighbourhood of $x$. It would contain points
of $B$, and so $c=a$ and $x\in B$. But $B$ is open and contains none of its boundary points. This proves (3). If $V$ has a second local
minimum, then $B\ne\mathbb{R}^n$. Since $\mathbb{R}^n$ is connected, $B$ has a boundary point, and (2) follows from (3).
:::

So between two valleys there is a pass. Without the condition at infinity this is false. Let $V(x,y)=(x^2y-x-1)^2+(x^2-1)^2$. If
$\frac{\partial V}{\partial y}=2x^2(x^2y-x-1)=0$, then $x=0$ and $\frac{\partial V}{\partial x}=2$, or $x^2y-x-1=0$ and
$\frac{\partial V}{\partial x}=4x(x^2-1)$. So the critical points of $V$ are $(1,2)$ and $(-1,0)$ only, and both are minima.

(sec-gradient-systems-of-convex-functions)=
## Convex functions

:::{prf:theorem} Gradient systems of convex functions
:label: thm-gradient-systems-of-convex-functions

Let $V\colon\mathbb{R}^n\to\mathbb{R}$ be convex and of class $C^2$, and suppose that $V$ has a minimum $m$. Let
$M=\{a\in\mathbb{R}^n:V(a)=m\}$.

1. All maximal solutions are defined for all $t\ge0$. For all $x,y\in\mathbb{R}^n$ the distance $|\varphi_t(x)-\varphi_t(y)|$ is
   nonincreasing for $t\ge0$.
1. For all $x\in\mathbb{R}^n$, $a\in M$, and $t>0$

   $$
   V(\varphi_t(x))-m\le\frac{|x-a|^2}{2t} .
   $$

1. For every $x\in\mathbb{R}^n$ the solution $\varphi_t(x)$ tends to a point of $M$ as $t\to\infty$.
1. Let $V$ be $\mu$-strongly convex with $\mu>0$. Then $M$ has only one point, and for all $x,y\in\mathbb{R}^n$ and $t\ge0$

   $$
   |\varphi_t(x)-\varphi_t(y)|\le e^{-\mu t}|x-y|,\qquad V(\varphi_t(x))-m\le e^{-2\mu t}\,(V(x)-m) .
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`thm-descent-along-gradient-systems`(4) the solutions are defined for $t\ge0$. Let $u(t)=\varphi_t(x)$ and
$v(t)=\varphi_t(y)$. By {prf:ref}`thm-first-order-criterion-for-convexity`(c)

$$
\frac{d}{dt}|u-v|^2=-2\langle\nabla V(u)-\nabla V(v),u-v\rangle\le0 .
$$

(2) Let $u(t)=\varphi_t(x)$ and $E(t)=t(V(u(t))-m)+\frac12|u(t)-a|^2$. By {prf:ref}`thm-first-order-criterion-for-convexity`(b) we have
$m=V(a)\ge V(u)+\langle\nabla V(u),a-u\rangle$. So

$$
E'(t)=V(u)-m-t|\nabla V(u)|^2-\langle\nabla V(u),u-a\rangle\le0,
$$

and $t(V(u(t))-m)\le E(t)\le E(0)=\frac12|x-a|^2$.

(3) The points of $M$ are equilibria. By (1) with $y=a\in M$ the solution is bounded. So there are $t_k\to\infty$ such that
$\varphi_{t_k}(x)$ has a limit $b$, and $V(b)=m$ by (2). By (1) with $y=b$ the distance $|\varphi_t(x)-b|$ is nonincreasing, and it tends
to $0$ along the sequence $t_k$. So it tends to $0$.

(4) By {prf:ref}`thm-criteria-for-strong-convexity`(2) the scalar product in (1) is at least $\mu|u-v|^2$. So the derivative of
$e^{2\mu t}|u(t)-v(t)|^2$ is at most $0$, and this gives the first inequality. For two points of $M$ the left-hand side is constant, and so
they are equal. By {prf:ref}`thm-criteria-for-strong-convexity`(4) $V(u)-m\le\frac1{2\mu}|\nabla V(u)|^2$. So the function $h(t)=V(u(t))-m$
satisfies $h'=-|\nabla V(u)|^2\le-2\mu h$, and the derivative of $e^{2\mu t}h(t)$ is at most $0$.
:::

For small $h>0$ the iteration $x_{k+1}=x_k-h\nabla V(x_k)$ approximates the equation $x'=-\nabla V(x)$. This is the method of steepest
descent for the computation of a minimum.

(sec-lojasiewicz-inequality)=
## The Łojasiewicz inequality

:::{prf:definition} Łojasiewicz inequality
:label: def-lojasiewicz-inequality

Let $a\in O$ be a critical point of $V$, and let $0<\theta<1$. The function $V$ satisfies the *Łojasiewicz inequality* at $a$ with the
exponent $\theta$ if there are $C>0$ and $r>0$ with

$$
|V(x)-V(a)|^\theta\le C|\nabla V(x)|\qquad\text{for all }x\in O\text{ with }|x-a|<r .
$$ (eq-lojasiewicz-inequality)
:::

If the inequality holds with the exponent $\theta$, then it holds with every larger exponent below $1$, for a smaller $r$. It implies that
near $a$ all critical points of $V$ have the value $V(a)$. Every real analytic function satisfies the inequality at each of its critical
points (see the History). The proof of this fact uses the geometry of the zero sets of analytic functions, and it is not given here. The
function $v$ in {prf:ref}`ex-minima-and-stability` does not satisfy the inequality at $0$ for any exponent.

:::{prf:proposition} Nondegenerate critical points
:label: prop-lojasiewicz-at-nondegenerate-points

Let $a\in O$ be a critical point of $V$.

1. If the matrix $\nabla^2V(a)$ is invertible, then $V$ satisfies the Łojasiewicz inequality at $a$ with the exponent $\frac12$.
1. Let $n=1$, and let $V$ be $k$ times differentiable at $a$ with $k\ge2$, $V^{(j)}(a)=0$ for $1\le j<k$, and $V^{(k)}(a)\ne0$. Then $V$
   satisfies the Łojasiewicz inequality at $a$ with the exponent $1-\frac1k$, and with no smaller exponent.
:::

:::{prf:proof}
(1) Let $A=\nabla^2V(a)$ and $c=|A^{-1}|^{-1}$, so that $|Ah|\ge c|h|$. Since $\nabla V(x)=A(x-a)+o(|x-a|)$, we have
$|\nabla V(x)|\ge\frac c2|x-a|$ near $a$. By Taylor's formula $|V(x)-V(a)|\le(|A|+1)|x-a|^2$ near $a$. So $|V(x)-V(a)|^{1/2}$ is at most
$\frac2c(|A|+1)^{1/2}|\nabla V(x)|$.

(2) Let $b=V^{(k)}(a)$. Taylor's formula for $V$ and for $V'$ gives

$$
V(x)-V(a)=\frac b{k!}(x-a)^k(1+o(1)),\qquad V'(x)=\frac b{(k-1)!}(x-a)^{k-1}(1+o(1)) .
$$

So the quotient $|V(x)-V(a)|^\theta/|V'(x)|$ is $|x-a|^{k\theta-k+1}$ times a function with a positive limit for $x\to a$. It is bounded
near $a$ if and only if $k\theta\ge k-1$.
:::

:::{prf:theorem} Convergence under the Łojasiewicz inequality
:label: thm-lojasiewicz-convergence

Let $a\in O$ be a critical point of $V$ at which $V$ satisfies {eq}`eq-lojasiewicz-inequality` with the exponent $\theta$ and the constants
$C$ and $r$.

1. Let $x\colon[t_0,t_1]\to O$ be a solution of {eq}`eq-gradient-system` with $|x(t)-a|<r$ and $V(x(t))\ge V(a)$ for all $t$. Its length
   satisfies

   $$
   \int_{t_0}^{t_1}|x'(t)|\,dt\le\frac C{1-\theta}\,\bigl(V(x(t_0))-V(a)\bigr)^{1-\theta} .
   $$

1. Let $x\in O$ with $[0,\infty)\subseteq J(x)$ and $a\in\omega(x)$. Then $\varphi_t(x)\to a$ as $t\to\infty$, and the length of the
   forward orbit of $x$ is finite.
1. In (2) there are constants $c,\delta>0$ with

   $$
   |\varphi_t(x)-a|\le ce^{-\delta t}\ \text{ if }\theta\le\tfrac12,\qquad|\varphi_t(x)-a|\le ct^{-(1-\theta)/(2\theta-1)}\ \text{ if }\theta>\tfrac12,
   $$

   for all $t\ge1$.
:::

:::{prf:proof}
(1) Let $h(t)=V(x(t))-V(a)\ge0$. If $h(t)=0$ for some $t<t_1$, then $h=0$ on $[t,t_1]$, and the solution is constant by
{prf:ref}`thm-descent-along-gradient-systems`(2). So we may suppose that $h>0$ on $[t_0,t_1)$. There
$h'=-|\nabla V(x)|^2=-|\nabla V(x)||x'|\le-C^{-1}h^\theta|x'|$, and hence

$$
\frac{d}{dt}h^{1-\theta}=(1-\theta)h^{-\theta}h'\le-\frac{1-\theta}C\,|x'| .
$$

We integrate this inequality from $t_0$ to $s<t_1$ and let $s$ tend to $t_1$.

(2) Let $u(t)=\varphi_t(x)$ and $h(t)=V(u(t))-V(a)$. By {prf:ref}`thm-limit-sets-of-gradient-systems`(1) $h\ge0$, and $h(t)\to0$ as
$t\to\infty$. Since $a\in\omega(x)$, there is $t_0$ with $|u(t_0)-a|<\frac r2$ and $\frac C{1-\theta}h(t_0)^{1-\theta}<\frac r2$. If the
solution left the ball $|y-a|<r$ after $t_0$, then it would have a length of more than $\frac r2$ before the first time at which
$|u(t)-a|=r$, in contradiction to (1). So it stays in the ball, and its length on $[t_0,\infty)$ is finite by (1). Hence $u(t)$ has a
limit, and the limit is $a$.

(3) If $\theta<\frac12$, then the inequality holds also with the exponent $\frac12$ and other constants. So let $\theta\ge\frac12$. If the
solution is constant, there is nothing to prove. Otherwise $h>0$. By (1) and (2) there is $t_0$ with

$$
|u(t)-a|\le\int_t^\infty|u'(s)|\,ds\le\frac C{1-\theta}\,h(t)^{1-\theta}\qquad(t\ge t_0),
$$

and $h'=-|\nabla V(u)|^2\le-C^{-2}h^{2\theta}$ for $t\ge t_0$. If $\theta=\frac12$, then $h(t)\le h(t_0)e^{-(t-t_0)/C^2}$. If
$\theta>\frac12$, then the derivative of $h^{1-2\theta}$ is $(1-2\theta)h^{-2\theta}h'\ge(2\theta-1)C^{-2}$. So
$h(t)^{1-2\theta}\ge(2\theta-1)C^{-2}(t-t_0)$, and $h(t)$ is at most a constant times $t^{-1/(2\theta-1)}$ for $t\ge2t_0+1$. In both cases
we obtain the claim for large $t$, and with a larger $c$ for all $t\ge1$.
:::

For $V(x)=\frac14x^4$ on $\mathbb{R}$ the exponent is $\theta=\frac34$, and the solution with $x(0)=1$ is $x(t)=(1+2t)^{-1/2}$. So the
exponent $-(1-\theta)/(2\theta-1)=-\frac12$ in (3) cannot be improved.

:::{prf:corollary} Stable points and minima
:label: cor-stable-if-and-only-if-minimum

Let $a\in O$ be a critical point of $V$ at which $V$ satisfies the Łojasiewicz inequality. Then $a$ is a stable equilibrium of the gradient
system of $V$ if and only if $a$ is a local minimum of $V$. In this case all solutions that start near $a$ tend to critical points with the
value $V(a)$.
:::

:::{prf:proof}
Let $C$, $\theta$, and $r$ be as in {eq}`eq-lojasiewicz-inequality`, where $r$ is so small that the closed ball $B$ with the radius $r$
about $a$ is contained in $O$.

Let $a$ be a local minimum. Let $0<\varrho\le r$ be such that $V\ge V(a)$ on the ball $|y-a|<\varrho$. There is $\delta<\frac\varrho2$ with
$\frac C{1-\theta}(V(x)-V(a))^{1-\theta}<\frac\varrho2$ for $|x-a|<\delta$. As in the proof of {prf:ref}`thm-lojasiewicz-convergence`(2)
the solution of such a point $x$ stays in the ball $|y-a|<\varrho$ for all $t\ge0$. So $a$ is stable. The length of the solution is finite
by {prf:ref}`thm-lojasiewicz-convergence`(1), and so the solution has a limit $b$ with $|b-a|\le\varrho$. If $\varrho<r$, then $b$ is a
critical point in the ball $|y-a|<r$, and $V(b)=V(a)$ by {eq}`eq-lojasiewicz-inequality`.

Let $a$ be stable, and suppose that it is not a local minimum. There is a neighbourhood $N$ of $a$ such that the solutions with initial
values in $N$ stay in the ball $|y-a|\le\frac r2$. Let $x\in N$ with $V(x)<V(a)$. By {prf:ref}`thm-limit-sets-of-gradient-systems` there is
a critical point $b\in\omega(x)$ with $|b-a|\le\frac r2$ and $V(b)\le V(x)<V(a)$. This contradicts {eq}`eq-lojasiewicz-inequality`.
:::

(sec-examples-of-gradient-systems)=
## Examples

:::{prf:example} A bounded solution without a limit
:label: ex-gradient-orbit-without-limit

In polar coordinates let $s=\frac1{1-r^2}$ for $0\le r<1$ and

$$
V(r,\theta)=\chi(r)\,e^{-s}\bigl(1-k(r)\sin(\theta-s)\bigr)\quad(r<1),\qquad k(r)=\frac{4r^4}{4r^4+(1-r^2)^4},
$$

and let $V=0$ for $r\ge1$. Here $\chi\colon[0,1]\to[0,1]$ is a function of class $C^\infty$ with $\chi=0$ on $[0,\frac14]$ and $\chi=1$ on
$[\frac12,1]$. Then $V$ is a function of class $C^\infty$ on $\mathbb{R}^2$, and its gradient system has a bounded solution whose
omega-limit set is the unit circle.
:::

:::{prf:proof}
The function is of class $C^\infty$ in the open disc. Its partial derivatives for $\frac12<r<1$ are $e^{-s}$ times finite sums of products
of powers of $s$ and of bounded functions. So they tend to $0$ for $r\to1$, and $V$ is of class $C^\infty$ on the plane.

In polar coordinates the gradient system is $r'=-\frac{\partial V}{\partial r}$, $\theta'=-\frac1{r^2}\frac{\partial V}{\partial\theta}$.
Let $\frac12<r<1$ and $s'=\frac{ds}{dr}=\frac{2r}{(1-r^2)^2}$. On the spiral $\theta=s(r)$ we have $\sin(\theta-s)=0$ and
$\cos(\theta-s)=1$. So there

$$
\frac{\partial V}{\partial r}=-e^{-s}s'(1-k),\qquad\frac{\partial V}{\partial\theta}=-e^{-s}k .
$$

Since $(rs')^2=4r^4/(1-r^2)^4$, we have $k/(1-k)=(rs')^2$. Let $r(t)$ be the solution of

$$
r'=e^{-s}s'(1-k)=\frac{e^{-s}s'}{1+(rs')^2},\qquad r(0)=\tfrac34 .
$$

The right-hand side is positive for $\frac12<r<1$, and with the value $0$ at $r=1$ it is of class $C^1$ up to $1$. So $r(t)$ is defined for
all $t\ge0$, increases, and tends to $1$, which is not reached. Let $\theta(t)=s(r(t))$. Then $\theta'=s'r'=e^{-s}(s')^2(1-k)=e^{-s}k/r^2$.
So $(r(t),\theta(t))$ is a solution of the gradient system.

As $t\to\infty$ we have $r(t)\to1$, and $\theta(t)=s(r(t))$ is continuous and tends to $\infty$. So the solution comes near to every point
of the unit circle again and again, and the circle is its omega-limit set.
:::

:::{prf:example} The double well
:label: ex-double-well-gradient

Let $V(x,y)=\frac14(x^2-1)^2+\frac12y^2$. The gradient system is

$$
x'=x-x^3,\qquad y'=-y .
$$

Its solution with the initial value $(x_0,y_0)$ is

$$
x(t)=\frac{x_0e^t}{\sqrt{1-x_0^2+x_0^2e^{2t}}},\qquad y(t)=y_0e^{-t}\qquad(t\ge0).
$$

The function $V$ has the minima $(1,0)$ and $(-1,0)$ and the saddle $(0,0)$. The basins of the minima are the half-planes $x>0$ and $x<0$,
and the solutions on the line $x=0$ between them tend to the saddle. The intervals from $(0,0)$ to $(\pm1,0)$ are heteroclinic orbits.
:::

:::{prf:proof}
We have $\frac{\partial V}{\partial x}=x^3-x$ and $\frac{\partial V}{\partial y}=y$. So the critical points are $(0,0)$ and $(\pm1,0)$. The
Hessian matrix is diagonal with the entries $3x^2-1$ and $1$. It is positive definite at $(\pm1,0)$ and has the eigenvalues $-1$ and $1$ at
$(0,0)$.

For $x_0\ne0$ the function $q=x^{-2}$ satisfies $q'=-2x^{-3}x'=-2(q-1)$. So $q(t)=1+(x_0^{-2}-1)e^{-2t}$, and this is the formula for
$x(t)$. As $t\to\infty$, $q(t)\to1$, and $x(t)$ tends to $1$ if $x_0>0$ and to $-1$ if $x_0<0$. For $0<|x_0|<1$ the solution is defined for
all $t\in\mathbb{R}$, and $x(t)\to0$ as $t\to-\infty$.
:::

For $x_0=\frac12$, $y_0=1$ the formula gives $x(1)=\frac{e/2}{\sqrt{(3+e^2)/4}}=\frac e{\sqrt{3+e^2}}\approx0.843$ and $y(1)\approx0.368$.
The same potential in $x$ gives Duffing's equation $x''=x-x^3$ of {prf:ref}`ex-duffing-equation`. There the solutions near the minima
oscillate about them, and here they tend to them.

:::{prf:example} Least squares
:label: ex-least-squares-gradient

Let $A$ be a real matrix with $m$ rows and $n$ columns, let $b\in\mathbb{R}^m$, and let $V(x)=\frac12|Ax-b|^2$ on $\mathbb{R}^n$. The
gradient system is

$$
x'=-A^{\mathsf T}(Ax-b) .
$$

The solution with the initial value $x_0$ tends to the point of the set $M$ of the minima of $V$ that is nearest to $x_0$. For $x_0=0$ this
is the solution of the least-squares problem with the smallest norm.
:::

:::{prf:proof}
Let $N=A^{\mathsf T}A$. Then $\nabla V(x)=Nx-A^{\mathsf T}b$, and the Hessian matrix $N$ is positive semidefinite. So $V$ is convex. Let
$p$ be the orthogonal projection of $b$ to the range of $A$, and let $a\in\mathbb{R}^n$ with $Aa=p$. Then $|Ax-b|^2=|Ax-p|^2+|p-b|^2$. So
$M$ is the set of all $x$ with $Ax=p$, that is, $M=a+\ker A$. By {prf:ref}`thm-gradient-systems-of-convex-functions`(3) the solution tends
to a point $x_\infty\in M$.

The velocity $-A^{\mathsf T}(Ax-b)$ is orthogonal to $\ker A$. So $x(t)-x_0$ is orthogonal to $\ker A$ for all $t$, and $x_\infty-x_0$ is,
too. Hence for $y\in M$ we have $|y-x_0|^2=|y-x_\infty|^2+|x_\infty-x_0|^2$, and $x_\infty$ is the point of $M$ nearest to $x_0$.
:::

% history

The facts in {prf:ref}`thm-descent-along-gradient-systems` and {prf:ref}`thm-limit-sets-of-gradient-systems` are in many textbooks. Hirsch,
Smale, and Devaney treat gradient systems in $\mathbb{R}^n$ as an example for Lyapunov functions (Section 9.3 of
{cite}`HirschSmaleDevaney2004`). Katok and Hasselblatt treat them on compact Riemannian manifolds, where they use the field $\nabla V$
(Section 1.6 of {cite}`KatokHasselblatt1995`). The critical point between two minima is the mountain pass of their Proposition 9.1.2 (pp.
337–338 of {cite}`KatokHasselblatt1995`), and they use the argument to find a second periodic orbit of a twist map (p. 360 of
{cite}`KatokHasselblatt1995`). Haraux and Jendoubi study the question of convergence, also for equations of the second order and in
infinite dimensions ({cite}`HarauxJendoubi2015`). Their result for nondegenerate critical points is also in infinite dimensions
(Proposition 11.2.1 of {cite}`HarauxJendoubi2015`).

That a bounded solution need not have a limit was conjectured by Curry, and proved by Palis and de Melo, according to Haraux and Jendoubi
(Remark 7.3.2 of {cite}`HarauxJendoubi2015`). The function in {prf:ref}`ex-gradient-orbit-without-limit` is in their book, also with a
factor like $\chi$ (Theorem 10.1.1 and p. 103 of {cite}`HarauxJendoubi2015`). That real analytic functions satisfy the inequality of
{prf:ref}`def-lojasiewicz-inequality` is a theorem of Łojasiewicz. Haraux and Jendoubi state it without a proof (Theorem 10.1.3 of
{cite}`HarauxJendoubi2015`), and Absil and Kurdyka refer to three proofs (Lemma 4 of {cite}`AbsilKurdyka2006`). Łojasiewicz also proved
that for such a function every solution with a limit point has a finite length. Kurdyka, Mostowski, and Parusiński give his argument, which
is the proof of {prf:ref}`thm-lojasiewicz-convergence`(1) and (2), and prove that the secants from the limit to the solution have a limit
direction ({cite}`KurdykaMostowskiParusinski2000`). This had been conjectured by Thom. Haraux and Jendoubi give the speed of the
convergence (Theorem 10.1.6 of {cite}`HarauxJendoubi2015`). They write the inequality with $1-\theta$ in the place of $\theta$.

Absil and Kurdyka compare the minima of a function with the stable points of its gradient system ({cite}`AbsilKurdyka2006`). They prove
that for real analytic functions these are the same points, and give functions of class $C^\infty$ for which both implications fail. They
also remark that an isolated minimum is asymptotically stable only if it is isolated as a critical point, and that a corollary in a
textbook of Hirsch and Smale can be misunderstood here. The later book of Hirsch, Smale, and Devaney also speaks of an isolated minimum (p.
205 of {cite}`HirschSmaleDevaney2004`). The numbers refer to the version of the article that Absil has posted.

% formalisation-note

The linked results are formalised in Tau Ceti, by the Tau Ceti contributors, except for the symmetry of the second derivative, which is in
Mathlib. The Poincaré lemma for star-shaped sets is in the file `Analysis/Calculus/DifferentialForm/Gradient.lean`. Most of the other
results are in the folder `Analysis/Calculus/Morse`, which prepares Morse theory: the decrease along the solutions in `GradientFlow.lean`, the
convergence in `Convergence.lean`, and the Łojasiewicz inequality in `Linearization.lean`, `Lojasiewicz.lean`, and
`ExponentialConvergence.lean`. The functions are on a complete real inner product space, which can have infinite dimension. Results for
functions on manifolds are in the folder `Geometry/Manifold/Morse`, and the solutions of $x'=x-x^3$ with $|x|\le1$ in the folder
`Analysis/Calculus/Morse/IntervalBase`. {prf:ref}`thm-stability-of-critical-points`, the converse in
{prf:ref}`cor-stable-if-and-only-if-minimum`, and the examples with functions that are not analytic were not found there.
