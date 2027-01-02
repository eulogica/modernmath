(sec-one-step-methods)=
# One-step methods for differential equations

A one-step method computes approximate values of the solution of a differential equation at the points of a grid, one after the other, and each value
only from the value before it. The simplest example is Euler's method: one follows the tangent for a short time, computes the new slope, and repeats
this. The error of the method is controlled by the error that a single step makes and by the growth of earlier errors.

For example, the solution of $x'=x$ with $x(0)=1$ is $e^t$. Euler's method with the step $h$ replaces the value $x_n$ by $x_{n+1}=x_n+hx_n$, and so
$x_n=(1+h)^n$. At the time $1$ it gives $(1.1)^{10}=2.5937$ with ten steps of the length $0.1$, and $(1.05)^{20}=2.6533$ with twenty steps of the length
$0.05$. The exact value is $e=2.7183$. So the error is $0.1245$ in the first case and $0.0650$ in the second one: it is almost halved if the
step is halved.

This page contains:

* one-step methods, their local truncation error, consistency, and order ({prf:ref}`def-one-step-method` and {prf:ref}`def-consistency-and-order`
  and {prf:ref}`prop-consistency-criterion`);
* the stability and the convergence of one-step methods ({prf:ref}`lem-discrete-gronwall-steps`, {prf:ref}`thm-convergence-of-one-step-methods`, and
  {prf:ref}`cor-convergence-near-a-solution`), and the influence of rounding errors ({prf:ref}`prop-rounding-errors-in-one-step-methods`);
* Euler's method: the bound for its error ({prf:ref}`thm-euler-method`), an example ({prf:ref}`ex-euler-method`), and Peano's existence theorem,
  which is proved with it ({prf:ref}`thm-peano-existence`);
* the implicit Euler method and the trapezoidal method
  ({prf:ref}`prop-implicit-euler-and-trapezoidal-methods`);
* the main term of the error of Euler's method, and a better method that comes from it ({prf:ref}`thm-asymptotic-error-of-euler-method` and
  {prf:ref}`cor-extrapolation-of-euler-method`).

**Conventions.** On this page $E$ is a real Banach space, for example $\mathbb{R}$ or $\mathbb{R}^d$ with any norm, $t_0<T$ are real numbers, and
$f\colon[t_0,T]\times E\to E$ is continuous. A *solution* of the equation $x'=f(t,x)$ on $[t_0,T]$ is a differentiable map $x\colon[t_0,T]\to E$ with
$x'(t)=f(t,x(t))$ for all $t$, where the derivatives at the end points are one-sided. Then $x'$ is continuous. A map into $E$ with a variable $y\in E$ is
*Lipschitz in $y$ with the constant* $L\ge0$ if $\|F(\dots,y,\dots)-F(\dots,z,\dots)\|\le L\|y-z\|$ for all $y,z\in E$ and all values of the other variables. For
$\delta,\varepsilon,L,s\ge0$ let $G(\delta,L,\varepsilon,s)$ be the Grönwall bound of {prf:ref}`def-gronwall-bound`:

$$
G(\delta,L,\varepsilon,s)=\delta e^{Ls}+\frac\varepsilon L\bigl(e^{Ls}-1\bigr)\ \text{ for }L>0,\qquad G(\delta,0,\varepsilon,s)=\delta+\varepsilon s.
$$

It increases with $\delta$, $\varepsilon$, and $s$.

(sec-consistency-stability-convergence)=
## Consistency, stability, and convergence

:::{prf:definition} One-step method
:label: def-one-step-method

A *grid* on $[t_0,T]$ is a finite sequence $t_0<t_1<\dots<t_N=T$. The numbers $h_n=t_{n+1}-t_n$ for $0\le n<N$ are its *steps*, and their maximum $H$ is its *mesh*.
The grid is *equidistant* if all steps are equal.

Let $h_*>0$, and let $\Omega$ be the set of all $(t,y,h)$ with $y\in E$, $0<h\le h_*$, and $t_0\le t\le T-h$. A *one-step method* is a map
$F\colon\Omega\to E$, which is also called its *increment function*. For a grid with the mesh $H\le h_*$ and a start value $x_0\in E$ it gives the points
$x_0,x_1,\dots,x_N$ with

$$
x_{n+1}=x_n+h_n\,F(t_n,x_n,h_n)\qquad(0\le n<N).
$$

Let $x\colon[t_0,T]\to E$ be a solution of $x'=f(t,x)$. The *local truncation error* of the method for $x$ at the time $t$ with the step $h$ is

$$
\tau(t,h)=\frac{x(t+h)-x(t)}h-F(t,x(t),h).
$$
:::

So $h\,\tau(t,h)$ is the error at the time $t+h$ of one step that starts at the exact value $x(t)$. This vector is also called the local truncation error. The
point $x_n$ is meant as an approximation of $x(t_n)$. For example, Euler's method is the one-step method with $F(t,y,h)=f(t,y)$.

:::{prf:definition} Consistency and order
:label: def-consistency-and-order

Let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$. A one-step method is *consistent* for $x$ if

$$
\sup_{t_0\le t\le T-h}\|\tau(t,h)\|\to0\qquad\text{for }h\to0.
$$

Let $p\ge1$ be an integer. The method has *order* at least $p$ for $x$ if there are $C\ge0$ and $h_0>0$ with $\|\tau(t,h)\|\le Ch^p$ for all $0<h\le h_0$ and
$t_0\le t\le T-h$.
:::

:::{prf:proposition} Criterion for consistency
:label: prop-consistency-criterion

Let $F$ be the restriction of a continuous map, also denoted by $F$, on the set of all $(t,y,h)$ with $y\in E$, $0\le h\le h_*$, and $t_0\le t\le T-h$. The method $F$
is consistent for a solution $x$ of $x'=f(t,x)$ if and only if $F(t,x(t),0)=f(t,x(t))$ for all $t\in[t_0,T]$.
:::

:::{prf:proof}
Let $\omega(h)$ be the supremum of $\|x'(s)-x'(t)\|$ for $|s-t|\le h$. The map $x'$ is uniformly continuous on $[t_0,T]$ ({prf:ref}`thm-heine-cantor`), so
$\omega(h)\to0$ for $h\to0$. By the mean value inequality ({prf:ref}`thm-mean-value-inequality`(2)) we have $\|\frac1h(x(t+h)-x(t))-x'(t)\|\le\omega(h)$.
The set of all $(t,x(t),h)$ with $0\le h\le h_*$ and $t_0\le t\le T-h$ is compact, so $F$ is uniformly continuous on it, and
$F(t,x(t),h)-F(t,x(t),0)\to0$ for $h\to0$ uniformly in $t$. Hence

$$
\tau(t,h)-\bigl(f(t,x(t))-F(t,x(t),0)\bigr)\to0\qquad\text{for }h\to0,
$$

uniformly in $t\in[t_0,T-h]$. So if the two functions are equal, then the method is consistent. Conversely, if it is consistent, then $f(t,x(t))=F(t,x(t),0)$ for
all $t<T$, and by continuity also for $t=T$.
:::

:::{prf:lemma} Discrete Grönwall inequality
:label: lem-discrete-gronwall-steps

Let $L,\delta\ge0$, let $h_0,\dots,h_{N-1}\ge0$, and let $s_n=h_0+\dots+h_{n-1}$ for $0\le n\le N$. Let $e_0,\dots,e_N$ be real numbers with $e_0\ge0$ and

$$
e_{n+1}\le(1+h_nL)\,e_n+h_n\delta\qquad(0\le n<N).
$$

Then $e_n\le G(e_0,L,\delta,s_n)$ for $0\le n\le N$.
:::

:::{prf:proof}
Let $g(s)=G(e_0,L,\delta,s)$ for $s\ge0$. Then $g(0)=e_0$ and $g'=Lg+\delta$. The function $g$ is convex: for $L=0$ it is affine, and for $L>0$ it is
$\bigl(e_0+\frac\delta L\bigr)e^{Ls}-\frac\delta L$. So $g(s+h)\ge g(s)+hg'(s)=(1+hL)\,g(s)+h\delta$ for $s,h\ge0$. If $e_n\le g(s_n)$, then

$$
e_{n+1}\le(1+h_nL)\,g(s_n)+h_n\delta\le g(s_n+h_n)=g(s_{n+1}).
$$

Since $e_0=g(0)$, the claim follows by induction.
:::

:::{prf:theorem} Stability and convergence of one-step methods
:label: thm-convergence-of-one-step-methods

Let $F$ be a one-step method that is Lipschitz in $y$ with the constant $L$, and let $x_0,\dots,x_N$ be the points that it gives for a grid with the mesh $H\le h_*$.

1. (Stability.) Let $\delta\ge0$, and let $y_0,\dots,y_N\in E$ with $y_{n+1}=y_n+h_n\bigl(F(t_n,y_n,h_n)+\delta_n\bigr)$ and $\|\delta_n\|\le\delta$ for $0\le n<N$. Then

   $$
   \|y_n-x_n\|\le G\bigl(\|y_0-x_0\|,L,\delta,t_n-t_0\bigr)\qquad(0\le n\le N).
   $$

1. (Error.) Let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$, and let $\tau_*$ be the maximum of the numbers $\|\tau(t_k,h_k)\|$ for $0\le k<N$. Then

   $$
   \|x(t_n)-x_n\|\le G\bigl(\|x(t_0)-x_0\|,L,\tau_*,t_n-t_0\bigr)\qquad(0\le n\le N).
   $$

1. (Convergence.) If the method is consistent for $x$, then $\max_n\|x(t_n)-x_n\|\to0$ for $H\to0$ and $x_0\to x(t_0)$. If it has order at least $p$ for $x$, then there are
   $C\ge0$ and $h_0>0$ such that for all grids with $H\le h_0$ and for $x_0=x(t_0)$

   $$
   \max_{0\le n\le N}\|x(t_n)-x_n\|\le CH^p .
   $$
:::

:::{prf:proof}
(1) Let $e_n=\|y_n-x_n\|$. Subtraction of the two recursions and the Lipschitz condition give

$$
\begin{aligned}
e_{n+1}&\le\|y_n-x_n\|+h_n\|F(t_n,y_n,h_n)-F(t_n,x_n,h_n)\|+h_n\|\delta_n\|\\
&\le(1+h_nL)\,e_n+h_n\delta .
\end{aligned}
$$

So the claim is {prf:ref}`lem-discrete-gronwall-steps`.

(2) By the definition of the local truncation error, $x(t_{n+1})=x(t_n)+h_n\bigl(F(t_n,x(t_n),h_n)+\tau(t_n,h_n)\bigr)$. So (1) applies to $y_n=x(t_n)$ with
$\delta=\tau_*$.

(3) Let $s=T-t_0$. By (2) the error is at most $G(\|x(t_0)-x_0\|,L,\tau_*,s)$. If the method is consistent, then $\tau_*\to0$ for $H\to0$, and the bound tends to
$G(0,L,0,s)=0$. If it has order at least $p$, then $\tau_*\le C_1H^p$ for small $H$ with a constant $C_1$. The bound for $x_0=x(t_0)$ is $\tau_*\,G(0,L,1,s)$, so we can take
$C=C_1\,G(0,L,1,s)$.
:::

In short, consistency and stability together imply convergence. Many right-hand sides, for example $f(t,y)=y^2$, are Lipschitz only on bounded sets. Then the
following version can be used.

:::{prf:corollary} Convergence near a solution
:label: cor-convergence-near-a-solution

Let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$, and let $r>0$. Let $F(t,y,h)\in E$ be defined for $0<h\le h_*$, $t_0\le t\le T-h$, and $y\in E$ with
$\|y-x(t)\|\le r$, and suppose that $\|F(t,y,h)-F(t,z,h)\|\le L\|y-z\|$ for all these $t$, $h$, $y$, and $z$. Let a grid with the mesh $H\le h_*$ and a start value $x_0$ be
given, and let $\tau_*$ be the maximum of the numbers $\|\tau(t_k,h_k)\|$. If

$$
G\bigl(\|x(t_0)-x_0\|,L,\tau_*,T-t_0\bigr)\le r,
$$

then the points $x_1,\dots,x_N$ are defined, and the bound of {prf:ref}`thm-convergence-of-one-step-methods`(2) holds. If the method is consistent for
$x$, then the condition is satisfied for all sufficiently small $H$ and $\|x(t_0)-x_0\|$.
:::

:::{prf:proof}
Let $e_n=\|x(t_n)-x_n\|$. Suppose that $x_0,\dots,x_n$ are defined and that $e_k\le G(e_0,L,\tau_*,t_k-t_0)$ for $k\le n$. Then $e_n\le r$, because $G$ increases with its last
argument. So $F(t_n,x_n,h_n)$ and $x_{n+1}$ are defined, and $e_{k+1}\le(1+h_kL)e_k+h_k\tau_*$ for $k\le n$ as in the proof of
{prf:ref}`thm-convergence-of-one-step-methods`. {prf:ref}`lem-discrete-gronwall-steps` gives the bound for $e_{n+1}$. The last claim holds because
$\tau_*\to0$ for $H\to0$.
:::

:::{prf:proposition} Rounding errors
:label: prop-rounding-errors-in-one-step-methods

Let $F$ be a one-step method that is Lipschitz in $y$ with the constant $L$, let $x$ be a solution of $x'=f(t,x)$, and let $\|\tau(t,h)\|\le Ch^p$ for $0<h\le h_*$ and $t_0\le t\le T-h$, where
$C>0$ and $p\ge1$. Let $\varepsilon>0$, and let an equidistant grid with the step $h\le h_*$ be given. Let $y_0=x(t_0)$, and let $y_0,\dots,y_N\in E$ satisfy

$$
\bigl\|y_{n+1}-y_n-h\,F(t_n,y_n,h)\bigr\|\le\varepsilon\qquad(0\le n<N).
$$

Then $\|x(t_n)-y_n\|\le G\bigl(0,L,Ch^p+\frac\varepsilon h,t_n-t_0\bigr)$ for $0\le n\le N$. The number $Ch^p+\frac\varepsilon h$ is smallest for
$h=\bigl(\frac\varepsilon{pC}\bigr)^{1/(p+1)}$.
:::

:::{prf:proof}
We have $y_{n+1}=y_n+h\bigl(F(t_n,y_n,h)+\rho_n\bigr)$ with $\|\rho_n\|\le\frac\varepsilon h$. The exact solution satisfies the same recursion with $\tau(t_n,h)$ in place of
$\rho_n$. So $e_n=\|x(t_n)-y_n\|$ satisfies $e_{n+1}\le(1+hL)e_n+h\bigl(Ch^p+\frac\varepsilon h\bigr)$, and {prf:ref}`lem-discrete-gronwall-steps` gives the bound. The
derivative $pCh^{p-1}-\varepsilon h^{-2}$ of $Ch^p+\frac\varepsilon h$ is negative for $h^{p+1}<\frac\varepsilon{pC}$ and positive for $h^{p+1}>\frac\varepsilon{pC}$.
:::

Here $\varepsilon$ stands for the rounding error of one step. So very small steps are of no use. For Euler's method, where $p=1$, the best step has the order of
magnitude $\sqrt\varepsilon$, and so has the error that can be reached.

(sec-euler-method)=
## Euler's method

:::{prf:theorem} Error of Euler's method
:label: thm-euler-method

Let $f$ be Lipschitz in $y$ with the constant $L$, and let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$. For a grid with the mesh $H$ let $x_0=x(t_0)$ and

$$
x_{n+1}=x_n+h_n\,f(t_n,x_n)\qquad(0\le n<N).
$$

1. We have $\max_n\|x(t_n)-x_n\|\to0$ for $H\to0$.
1. Let $x$ be twice differentiable on $[t_0,T]$ with $\|x''(t)\|\le M$ for all $t$. Then $\|\tau(t,h)\|\le\frac{Mh}2$, so Euler's method has order at least $1$ for $x$, and for $L>0$ and $0\le n\le N$

   $$
   \|x(t_n)-x_n\|\le\frac{HM}{2L}\,\bigl(e^{L(t_n-t_0)}-1\bigr).
   $$

   For $L=0$ the bound is $\frac{HM}2(t_n-t_0)$.
:::

:::{prf:proof}
(1) The increment function $F(t,y,h)=f(t,y)$ satisfies the condition of {prf:ref}`prop-consistency-criterion`, so the method is consistent, and
{prf:ref}`thm-convergence-of-one-step-methods`(3) applies.

(2) We have $h\,\tau(t,h)=x(t+h)-x(t)-h\,x'(t)$, and the norm of this vector is at most $\frac{Mh^2}2$ by Taylor's theorem ({prf:ref}`thm-taylor-bound`(1)). So the bound
follows from {prf:ref}`thm-convergence-of-one-step-methods`(2) with $\tau_*\le\frac{MH}2$.
:::

:::{prf:example} The size of the error
:label: ex-euler-method

1. For $x'=x$ with $x(0)=1$ on $[0,1]$ we have $L=1$ and $M=e$. With $h=\frac1{10}$ the bound of {prf:ref}`thm-euler-method` at the time $1$ is
   $\frac e{20}(e-1)=0.2335$, and the actual error is $e-(1.1)^{10}=0.1245$.
1. Let $x'=2t$ with $x(0)=0$, so that $x(t)=t^2$. Euler's method with the step $h=\frac TN$ gives $x_N=\sum_{n<N}h\cdot2nh=h^2N(N-1)=T^2-hT$. So the error at the time $T$ is exactly
   $hT$, and the order of the method for this solution is not larger than $1$. Here $L=0$ and $M=2$, and the bound of the theorem is the error.
1. For $x'=\lambda x$ with $x(0)=1$ and a real number $\lambda<0$ the values are $x_n=(1+h\lambda)^n$. The solution $e^{\lambda t}$ tends to $0$, but for
   $h>\frac2{|\lambda|}$ we have $|1+h\lambda|>1$, and the numbers $|x_n|$ tend to $\infty$ for $n\to\infty$. This does not contradict the convergence on a fixed interval for $h\to0$. For a large
   number $|\lambda|$ it means that very small steps are necessary. This is the subject of [](#sec-absolute-stability).
:::

The next theorem needs no Lipschitz condition. It is a statement about the differential equation itself, and its proof uses Euler's method. For a continuous right-hand side
on a rectangle let the *Euler polygon* of a grid $t_0<\dots<t_N$ with the start value $y_0$ be the continuous map $u$ with $u(t_0)=y_0$ and

$$
u(t)=u(t_n)+(t-t_n)\,f(t_n,u(t_n))\qquad(t_n\le t\le t_{n+1},\ 0\le n<N).
$$

:::{prf:theorem} Peano's existence theorem
:label: thm-peano-existence

Let $E$ be finite-dimensional, let $y_0\in E$ and $a,b>0$, let $B$ be the closed ball with the centre $y_0$ and the radius $b$, and let
$f\colon[t_0,t_0+a]\times B\to E$ be continuous with $\|f\|\le M$, where $M>0$. Let $\alpha=\min\bigl(a,\frac bM\bigr)$ and $J=[t_0,t_0+\alpha]$.

1. The Euler polygon with the start value $y_0$ is defined on $J$, with values in $B$, for every grid on $J$.
1. For every sequence of grids on $J$ whose meshes tend to $0$, the Euler polygons have a subsequence that converges uniformly to a solution $x\colon J\to B$ of
   $x'=f(t,x)$ with $x(t_0)=y_0$. In particular such a solution exists.
1. If there is only one solution $x\colon J\to B$ with $x(t_0)=y_0$, then the Euler polygons converge uniformly to $x$ for every sequence of grids on $J$ whose meshes tend
   to $0$.
:::

:::{prf:proof}
(1) Suppose that $u$ is defined on $[t_0,t_n]$ with values in $B$. Then $u$ is defined on $[t_n,t_{n+1}]$, its slopes have norm at most $M$, and so $\|u(t)-y_0\|\le M(t-t_0)\le M\alpha\le b$.

(2) Let $u_k$ be the Euler polygon of the $k$th grid, and let $H_k$ be its mesh. For $s\in J$, $s<t_0+\alpha$, let $\lfloor s\rfloor_k$ be the largest point of the grid with
$\lfloor s\rfloor_k\le s$. Then

$$
u_k(t)=y_0+\int_{t_0}^tf\bigl(\lfloor s\rfloor_k,u_k(\lfloor s\rfloor_k)\bigr)\,ds\qquad(t\in J),
$$

where the integrand is constant on each interval of the grid. The maps $u_k$ satisfy $\|u_k(s)-u_k(t)\|\le M|s-t|$ and have values in the compact set $B$. By
{prf:ref}`cor-arzela-ascoli-sequences`(1) a subsequence converges uniformly to a continuous map $x\colon J\to B$. We write again $u_k$ for this subsequence. For
$s\in J$ with $s<t_0+\alpha$ we have $|s-\lfloor s\rfloor_k|\le H_k$ and

$$
\bigl\|u_k(\lfloor s\rfloor_k)-x(s)\bigr\|\le MH_k+\sup_J\|u_k-x\|\to0 .
$$

As $f$ is uniformly continuous ({prf:ref}`thm-heine-cantor`), the integrands converge to $f(s,x(s))$ uniformly. So $x(t)=y_0+\int_{t_0}^tf(s,x(s))\,ds$, and $x$ is a solution with $x(t_0)=y_0$
({prf:ref}`lem-continuous-curves`(2)).

(3) Otherwise there are $\varepsilon>0$ and a sequence of grids with meshes tending to $0$ whose Euler polygons $u_k$ satisfy $\sup_J\|u_k-x\|\ge\varepsilon$. By (2) a subsequence converges
uniformly to a solution with the value $y_0$ at $t_0$. This is $x$, a contradiction.
:::

Without a Lipschitz condition there can be several solutions. For $E=\mathbb{R}$, $f(t,y)=2\sqrt{|y|}$, and $y_0=0$ all Euler polygons are $0$, but $x(t)=(t-t_0)^2$ is also a solution. So
not every solution is a limit of Euler polygons. For Lipschitz right-hand sides, existence is proved in {prf:ref}`thm-picard-lindelof` and uniqueness in {prf:ref}`thm-ode-uniqueness`.

(sec-implicit-euler)=
## Two implicit methods

In the following two methods the new value $x_{n+1}$ is the solution of an equation.

:::{prf:proposition} Implicit Euler method and trapezoidal method
:label: prop-implicit-euler-and-trapezoidal-methods

Let $f$ be Lipschitz in $y$ with the constant $L$. Consider the equations

$$
z=y+h\,f(t+h,z),\qquad z=y+\frac h2\bigl(f(t,y)+f(t+h,z)\bigr)
$$

for $z\in E$, where $y\in E$, $h>0$, and $t_0\le t\le T-h$.

1. If $hL<1$, then the first equation has exactly one solution $z$. The increment function $F(t,y,h)=\frac1h(z-y)$ defines the *implicit Euler method*, and it is Lipschitz in $y$ with the
   constant $L/(1-hL)$. If $x$ is a solution of $x'=f(t,x)$ with $\|x''\|\le M$ on $[t_0,T]$, then

   $$
   \|\tau(t,h)\|\le\frac{Mh}{2(1-hL)} .
   $$

1. If $hL<2$, then the second equation has exactly one solution $z$. The increment function $F(t,y,h)=\frac1h(z-y)$ defines the *trapezoidal method*, and it is Lipschitz in $y$ with the
   constant $L/(1-\frac{hL}2)$. If $x$ is a solution of $x'=f(t,x)$ with $\|x'''\|\le M$ on $[t_0,T]$, then

   $$
   \|\tau(t,h)\|\le\frac{Mh^2}{12\,(1-\frac{hL}2)} .
   $$

So for solutions with enough derivatives the orders are at least $1$ and $2$, and if $h_*L<1$ or $h_*L<2$, {prf:ref}`thm-convergence-of-one-step-methods` applies.
:::

:::{prf:proof}
(1) The map $z\mapsto y+h\,f(t+h,z)$ is a contraction of $E$ with the constant $hL<1$, so it has exactly one fixed point ({prf:ref}`thm-banach-fixed-point`). If $z$ and $z'$ belong to
$y$ and $y'$, then $\|z-z'\|\le\|y-y'\|+hL\|z-z'\|$, and so $\|z-z'\|\le\frac1{1-hL}\|y-y'\|$. As $F(t,y,h)=f(t+h,z)$, this gives the constant $L/(1-hL)$.

Let $y=x(t)$ and $w=x(t+h)$. Then $w=x(t)+h\,f(t+h,w)+\rho$ with $\rho=x(t+h)-x(t)-h\,x'(t+h)$, and $\|\rho\|\le\frac{Mh^2}2$ by {prf:ref}`thm-taylor-bound`(1) at the
point $t+h$. So $w-z=h\bigl(f(t+h,w)-f(t+h,z)\bigr)+\rho$, and hence $\|w-z\|\le\frac{\|\rho\|}{1-hL}$. By definition $h\,\tau(t,h)=w-z$.

(2) Here the constant of the contraction is $\frac{hL}2$. Let $q=\frac{hL}2$. As in (1) we get $\|z-z'\|\le\frac{1+q}{1-q}\|y-y'\|$. Since $F(t,y,h)=\frac12\bigl(f(t,y)+f(t+h,z)\bigr)$, the map $F$
is Lipschitz with the constant $\frac L2\bigl(1+\frac{1+q}{1-q}\bigr)=\frac L{1-q}$. Let $w=x(t+h)$. Now

$$
\rho=x(t+h)-x(t)-\frac h2\bigl(x'(t)+x'(t+h)\bigr)
$$

is the error of the trapezoidal rule with one part for the integral of $x'$ over $[t,t+h]$. So $\|\rho\|\le\frac{h^3}{12}M$ by
{prf:ref}`thm-error-of-the-trapezoidal-rule`(2), and $h\,\tau(t,h)=w-z$ has norm at most $\frac{\|\rho\|}{1-q}$.
:::

For $x'=\lambda x$ one step of the implicit Euler method multiplies the value by $\frac1{1-h\lambda}$, and one step of the trapezoidal method by $\frac{1+h\lambda/2}{1-h\lambda/2}$. For $\lambda=1$ and ten steps of
the length $0.1$ the values at the time $1$ are $2.8680$ and $2.7206$, where $e=2.7183$. For $\lambda<0$ the absolute values of these numbers are less than $1$ for every $h>0$, in contrast to
{prf:ref}`ex-euler-method`(3).

(sec-main-term-of-the-error)=
## The main term of the error

:::{prf:theorem} Asymptotic error of Euler's method
:label: thm-asymptotic-error-of-euler-method

Let $J\subseteq\mathbb{R}$ be an open interval with $[t_0,T]\subseteq J$, let $f\colon J\times E\to E$ be of class $C^2$ and Lipschitz in $y$, and let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$. Let $A(t)$ be the
derivative of the map $y\mapsto f(t,y)$ at the point $x(t)$, and let $e\colon[t_0,T]\to E$ be the solution of the linear equation

$$
e'(t)=A(t)\,e(t)-\tfrac12\,x''(t),\qquad e(t_0)=0 .
$$

There is $C\ge0$ such that for every $N\ge1$ the values $x_n$ of Euler's method with $x_0=x(t_0)$ and the step $h=\frac{T-t_0}N$ satisfy

$$
\bigl\|x_n-x(t_n)-h\,e(t_n)\bigr\|\le C\,h^2\qquad(0\le n\le N).
$$
:::

:::{prf:proof}
Since $f$ is of class $C^2$, the map $x'=f(t,x)$ is of class $C^2$, so $x$ is of class $C^3$, and $A$ is of class $C^1$. The linear equation has a unique solution $e$ on $[t_0,T]$
({prf:ref}`thm-linear-ode-global-solutions`), and $e$ is of class $C^2$. In this proof $O(h^k)$ is a vector of norm at most $C'h^k$ with a constant $C'$ that does not depend on $N$ and
$n$. Let $y_n=x(t_n)+h\,e(t_n)$. By {prf:ref}`thm-taylor-bound`(1), for $0\le n<N$,

$$
\begin{aligned}
y_{n+1}&=y_n+h\,x'(t_n)+\tfrac{h^2}2x''(t_n)+h^2e'(t_n)+O(h^3)\\
&=y_n+h\,x'(t_n)+h^2A(t_n)\,e(t_n)+O(h^3).
\end{aligned}
$$

The points $(t,x(t)+s\,e(t))$ with $t\in[t_0,T]$ and $0\le s\le T-t_0$ form a compact set, on which the second derivative of $f$ is bounded. So

$$
f(t_n,y_n)=f(t_n,x(t_n))+h\,A(t_n)\,e(t_n)+O(h^2)
$$

by {prf:ref}`thm-taylor-bound`(1) for the function $s\mapsto f(t_n,x(t_n)+s\,e(t_n))$ on $[0,h]$. Since $x'(t_n)=f(t_n,x(t_n))$, we get
$y_{n+1}=y_n+h\bigl(f(t_n,y_n)+O(h^2)\bigr)$. As $y_0=x_0$, {prf:ref}`thm-convergence-of-one-step-methods`(1) gives $\|y_n-x_n\|\le C\,h^2$ with a constant $C$.
:::

:::{prf:corollary} Extrapolation
:label: cor-extrapolation-of-euler-method

In the situation of {prf:ref}`thm-asymptotic-error-of-euler-method` let $x_n$ be the values of Euler's method with the step $h=\frac{T-t_0}N$, and let $\tilde x_n$ be those with the step
$\frac h2$. There is $C\ge0$ that does not depend on $N$ such that for $0\le n\le N$

$$
\bigl\|2\tilde x_{2n}-x_n-x(t_n)\bigr\|\le C\,h^2,\qquad\bigl\|(x(t_n)-\tilde x_{2n})-(\tilde x_{2n}-x_n)\bigr\|\le C\,h^2 .
$$
:::

:::{prf:proof}
Both $x_n$ and $\tilde x_{2n}$ belong to the time $t_n$. By the theorem $x_n=x(t_n)+h\,e(t_n)+O(h^2)$ and $\tilde x_{2n}=x(t_n)+\frac h2e(t_n)+O(h^2)$. So $2\tilde x_{2n}-x_n=x(t_n)+O(h^2)$. This
is the first inequality, and the second one is the same inequality in another form.
:::

The first inequality gives a method of order $2$ from two computations of order $1$. The second one estimates the error of $\tilde x_{2n}$ by a number that can be computed. For $x'=x$ and $x(0)=1$ we
have $e'=e-\frac12e^t$ with $e(0)=0$, so $e(t)=-\frac t2e^t$. The predicted error of Euler's method at the time $1$ with $h=\frac15$ is $\frac{e}{10}=0.2718$, and the actual error is
$e-(1.2)^5=0.2300$. The extrapolated value for $h=\frac15$ is $2\,(1.1)^{10}-(1.2)^5=2.6992$, with the error $0.0191$.

% history

Runge's paper of 1895 on the numerical solution of differential equations begins with Euler's
method, for which it refers to a book of Euler, and it names Cauchy for the proof that the method
converges (p. 167 of {cite}`Runge1895`). It then derives methods of higher order.

{prf:ref}`thm-peano-existence` is called Peano's theorem in the textbooks. Teschl proves it with
Euler polygons for equal steps (Theorem 2.19, pp. 54–56 of {cite}`Teschl2012`). Hubbard and West
use the convergence of the Euler polygons for Lipschitz right-hand sides to prove the existence of
solutions (Theorems 4.5.5 and 4.5.6, pp. 177–179 of {cite}`HubbardWest1991`).

The terms consistency, stability, and convergence are those of the textbooks of Atkinson (Sections
6.2, 6.3, 6.5, and 6.10 of {cite}`Atkinson1989`) and of Quarteroni, Sacco, and Saleri (Sections
11.2 and 11.3 of {cite}`QuarteroniSaccoSaleri2000`), who treat scalar equations and equal steps.
Atkinson also analyses the effect of rounding errors on Euler's method and gives the main term of
its error. Quarteroni, Sacco, and Saleri define the two implicit methods of
{prf:ref}`prop-implicit-euler-and-trapezoidal-methods`, and they also call the trapezoidal method
the Crank–Nicolson method ((11.8) and (11.9), p. 473 of {cite}`QuarteroniSaccoSaleri2000`).

% formalisation-note

One-step methods, the discrete Grönwall inequality for them, their stability, their consistency, and their convergence are in the folder `TauCeti/Analysis/ODE/OneStep` and in the file
`TauCeti/Analysis/ODE/Gronwall/Discrete.lean`, for grids with arbitrary steps. Euler's method and its error are in `TauCeti/Analysis/ODE/RungeKutta/ExplicitEuler.lean`, and the first part of
{prf:ref}`thm-peano-existence` and the convergence of the Euler polygons for a Lipschitz right-hand side are in `TauCeti/Analysis/ODE/OneStep/EulerPolygon.lean`. The estimates behind the local errors of the
implicit Euler method and of the trapezoidal method are in `TauCeti/Analysis/Calculus/Taylor/LipschitzDeriv.lean`. These files are by the Tau Ceti contributors. Mathlib has other discrete
Grönwall inequalities in `Mathlib/Analysis/ODE/DiscreteGronwall.lean`. No declaration was found for the existence of a solution for a continuous right-hand side, for the solvability, the order, and the
convergence of the trapezoidal method, or for the main term of the error of Euler's method.
