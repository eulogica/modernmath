(sec-differential-equations-solved-by-integration)=
# Differential equations solved by integration

Some differential equations can be solved by computing integrals. The simplest ones have the form $x'=a(t)g(x)$. One divides by $g(x)$ and integrates both sides.

For example, let $x'=2t\,x^2$ with $x(0)=x_0$. If $x_0=0$, the constant function $0$ is a solution. If $x_0\ne0$, then as long as $x(t)\ne0$ we have
$$
\frac{x'(t)}{x(t)^2}=2t,\qquad\text{so}\qquad\frac1{x_0}-\frac1{x(t)}=t^2,\qquad x(t)=\frac{x_0}{1-x_0t^2}.
$$
One checks that this function solves the equation. For $x_0<0$ it is defined for all $t$. For $x_0>0$ the solution is defined only for $|t|<1/\sqrt{x_0}$, and it tends to $\infty$ at both ends of this interval. So the computation also gives the time at which the
solution ends.

This page contains the following statements.

* {prf:ref}`thm-linear-equation-of-first-order`: linear equations of the first order.
* {prf:ref}`thm-separable-differential-equations`: equations with separated variables.
* {prf:ref}`thm-autonomous-equations-on-the-line`: autonomous equations on the line, and the time at which a solution ends.
* {prf:ref}`ex-model-equations-of-first-order`: decay, cooling, fall with friction, and the emptying of a vessel.
* {prf:ref}`prop-bernoulli-homogeneous-riccati` and {prf:ref}`ex-equations-solved-by-substitution`: Bernoulli equations, homogeneous equations, and Riccati equations.
* {prf:ref}`def-exact-differential-equation`, {prf:ref}`thm-exact-differential-equations`, and {prf:ref}`ex-exact-differential-equations`: exact equations and integrating factors.
* {prf:ref}`thm-undetermined-coefficients`: linear equations with constant coefficients and a right-hand side made of polynomials and exponential functions.
* {prf:ref}`ex-forced-oscillator`: the oscillator with a periodic force, and resonance.
* {prf:ref}`prop-euler-differential-equation`: linear equations with the terms $t^kx^{(k)}$.
* {prf:ref}`prop-reduction-of-order`: reduction of the order of a linear equation.

**Conventions.** An *interval* is a connected subset of $\mathbb{R}$ with more than one point. A *solution* of a differential equation on an interval is a function that is differentiable there as often as the equation
requires and satisfies the equation at every point. At an end point that belongs to the interval the derivative is the one-sided one. If nothing else is said, the functions are real. For continuous functions the integral is
that of {prf:ref}`def-integral-between-two-points`. The general theorems on existence and uniqueness are on [](#sec-picard-lindelof) and [](#sec-maximal-solutions), and systems of linear equations are on
[](#sec-linear-differential-systems).

## Linear and separable equations

:::{prf:theorem} Linear equation of the first order
:label: thm-linear-equation-of-first-order

Let $I$ be an interval, let $a,b\colon I\to\mathbb{K}$ be continuous, where $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$, and let $t_0\in I$ and $x_0\in\mathbb{K}$. Let $A(t)=\int_{t_0}^ta(s)\,ds$. The equation $x'=a(t)x+b(t)$ has exactly one solution $x\colon I\to\mathbb{K}$
with $x(t_0)=x_0$, namely
$$
x(t)=e^{A(t)}\Bigl(x_0+\int_{t_0}^te^{-A(s)}b(s)\,ds\Bigr)\qquad(t\in I).
$$
:::

:::{prf:proof}
By {prf:ref}`thm-first-fundamental-theorem-of-calculus` we have $A'=a$. Let $x\colon I\to\mathbb{K}$ be differentiable. Then
$$
\bigl(e^{-A(t)}x(t)\bigr)'=e^{-A(t)}\bigl(x'(t)-a(t)x(t)\bigr).
$$
So $x$ solves the equation if and only if $e^{-A}x$ has the derivative $e^{-A}b$. This function is continuous. By {prf:ref}`thm-first-fundamental-theorem-of-calculus` and {prf:ref}`thm-second-fundamental-theorem-of-calculus` this holds
together with $x(t_0)=x_0$ if and only if $e^{-A(t)}x(t)=x_0+\int_{t_0}^te^{-A(s)}b(s)\,ds$ for all $t\in I$.
:::

The function $e^{-A}$ with which the equation is multiplied is called an integrating factor. The theorem is the scalar case of the variation of constants in {prf:ref}`thm-variation-of-constants-linear`. For example, the solutions of $x'=-\frac xt+t$ on
$(0,\infty)$ are $x(t)=\frac ct+\frac{t^2}3$ with $c\in\mathbb{R}$, because $(tx)'=t^2$.

:::{prf:theorem} Separable equations
:label: thm-separable-differential-equations

Let $I$ be an interval and $J$ an open interval, let $a\colon I\to\mathbb{R}$ and $g\colon J\to\mathbb{R}$ be continuous, and let $t_0\in I$ and $x_0\in J$. Let $A(t)=\int_{t_0}^ta(s)\,ds$. Consider the solutions $x$ of the equation
$$
x'=a(t)\,g(x)
$$
with values in $J$, on intervals contained in $I$.

1. If $g(x_0)=0$, the constant function $x_0$ is a solution on $I$.
1. Let $g(x_0)\neq0$. Let $J_0$ be the largest interval with $x_0\in J_0\subseteq J$ on which $g$ has no zero, let $G(x)=\int_{x_0}^x\frac{dr}{g(r)}$ for $x\in J_0$, and let $I_0$ be the largest interval with $t_0\in I_0\subseteq I$ and
   $A(I_0)\subseteq G(J_0)$. Then $G$ is strictly monotone, and $x(t)=G^{-1}(A(t))$, that is,

   $$
   \int_{x_0}^{x(t)}\frac{dr}{g(r)}=\int_{t_0}^ta(s)\,ds\qquad(t\in I_0),
   $$

   is a solution on $I_0$ with $x(t_0)=x_0$. Every solution $y$ with $y(t_0)=x_0$ on an interval $I_1$ agrees with $x$ on $I_0\cap I_1$.
1. Let $g(x_0)\neq0$, and let $g$ be locally Lipschitz, that is, every point of $J$ has a neighbourhood on which $g$ is Lipschitz. Then the solutions $y$ with $y(t_0)=x_0$ are the restrictions of $x$ to the intervals $I_1\subseteq I_0$ with $t_0\in I_1$. If an end point $t_1$ of $I_0$ belongs to $I$ but not to
   $I_0$, then $x(t)$ tends to one of the two ends of $J$ as $t\to t_1$. This is a real number outside $J$, or $\pm\infty$.
:::

:::{prf:proof}
(1) Both sides of the equation are $0$.

(2) Since $g$ is continuous, $J_0$ is open and $g$ has a constant sign on it. So $G'=\frac1g$ has no zero and a constant sign, $G$ is strictly monotone, $G(J_0)$ is an open interval that contains $0$, and $G^{-1}$ is
differentiable on it with $(G^{-1})'(u)=g(G^{-1}(u))$ by {prf:ref}`thm-derivative-inverse-function`. By the chain rule $x=G^{-1}\circ A$ has the derivative $g(x(t))\,a(t)$ on $I_0$, and $x(t_0)=G^{-1}(0)=x_0$.

Let $y\colon I_1\to J$ be a solution with $y(t_0)=x_0$. We show that $y=x$ on $I_0\cap I_1\cap[t_0,\infty)$. The argument for $t\le t_0$ is the same. If $y([t_0,t])\subseteq J_0$ for some $t$ in this set, then $(G\circ y)'=\frac{y'}{g(y)}=a$ on $[t_0,t]$, so $G(y(t))=A(t)$ and $y(t)=x(t)$. Suppose that $y$
has values outside $J_0$ on this set, and let $\tau$ be the infimum of the points where this happens. The complement of $J_0$ is closed and $y(t_0)\in J_0$, so $y(\tau)\notin J_0$, $\tau>t_0$, and $y=x$ on $[t_0,\tau)$. By continuity $y(\tau)=x(\tau)\in J_0$, a contradiction.

(3) Let $t_1$ be an end point of $I_0$ that belongs to $I$ but not to $I_0$. Since $I_0$ is the largest interval, $A(t_1)\notin G(J_0)$. So $A(t)$ tends to an end of the open interval $G(J_0)$ as $t\to t_1$ in $I_0$, and this end is the real number $A(t_1)$. Since $G^{-1}$ is strictly monotone, $x(t)$ tends to an end
$q$ of $J_0$. Suppose that $q\in J$. By the choice of $J_0$ we have $g(q)=0$. There are $K,\delta>0$ with $|g(r)|\le K|r-q|$ for $|r-q|<\delta$. So $|G(r)|\to\infty$ as $r\to q$ in $J_0$, because the integral of $\frac1{K|r-q|}$ up to $q$ is infinite. But $G(x(t))=A(t)$ tends to
the real number $A(t_1)$, a contradiction. So $q\notin J$.

Let $y\colon I_1\to J$ be a solution with $y(t_0)=x_0$. Since $A$ is continuous and $G(J_0)$ is open, $I_0$ is open in $I$. So if $I_1$ is not contained in $I_0$, it contains an end point $t_1$ of $I_0$ with $t_1\notin I_0$.
By (2) $y(t_1)$ is the limit of $x(t)$ as $t\to t_1$, which is not in $J$, a contradiction. So $I_1\subseteq I_0$, and $y$ is the restriction of $x$ by (2).
:::

Without the Lipschitz condition a solution can reach a zero of $g$ after a finite time. Then solutions with different values at an earlier time can agree from some time on ({prf:ref}`ex-model-equations-of-first-order`(4)). A solution can also leave a zero of $g$ in several ways. For
example, $x'=2\sqrt{|x|}$ with $x(0)=0$ has the solution $0$, and for every $c\ge0$ the solution that is $0$ for $t\le c$ and $(t-c)^2$ for $t\ge c$.

:::{prf:theorem} Autonomous equations on the line
:label: thm-autonomous-equations-on-the-line

Let $J$ be an open interval and $g\colon J\to\mathbb{R}$ locally Lipschitz, and let $t_0\in\mathbb{R}$ and $x_0\in J$ with $g(x_0)>0$. Let $(p,q)$ be the largest interval with $x_0\in(p,q)\subseteq J$ on which $g$ is positive, with
$-\infty\le p<q\le\infty$, and let $x\colon(\alpha,\beta)\to J$ be the maximal solution of $x'=g(x)$ with $x(t_0)=x_0$.

1. The function $x$ is a strictly increasing bijection from $(\alpha,\beta)$ onto $(p,q)$, and the time that it needs to go from $x_1$ to $x_2$, where $p<x_1<x_2<q$, is $\int_{x_1}^{x_2}\frac{dr}{g(r)}$. So

   $$
   \beta=t_0+\int_{x_0}^q\frac{dr}{g(r)},\qquad\alpha=t_0-\int_p^{x_0}\frac{dr}{g(r)}.
   $$

1. If $q\in J$, then $g(q)=0$, $\beta=\infty$, and $x(t)\to q$ as $t\to\infty$. If $q\notin J$, then $\beta$ is finite if and only if $\int_{x_0}^q\frac{dr}{g(r)}<\infty$. In particular, if $J=\mathbb{R}$ and $g$ is positive on $[x_0,\infty)$, then the solution
   tends to $\infty$ after a finite time if $\int_{x_0}^\infty\frac{dr}{g(r)}<\infty$, and otherwise it exists for all $t\ge t_0$ and tends to $\infty$ as $t\to\infty$.
1. Let $c\in J$ and $\delta>0$ be such that $(c-\delta,c+\delta)\subseteq J$, $g(c)=0$, $g>0$ on $(c-\delta,c)$, and $g<0$ on $(c,c+\delta)$. Then every maximal solution $y$ of $x'=g(x)$ with $|y(t_0)-c|<\delta$ is defined on $[t_0,\infty)$, $|y(t)-c|$ is nonincreasing for $t\ge t_0$, and $y(t)\to c$ as
   $t\to\infty$.

If $g(x_0)<0$, one applies these statements to the function $w=-x$, which solves the equation $w'=-g(-w)$.
:::

:::{prf:proof}
(1) We apply {prf:ref}`thm-separable-differential-equations` with $I=\mathbb{R}$ and $a=1$. So $A(t)=t-t_0$, $J_0=(p,q)$, and $I_0=\{t:t-t_0\in G(J_0)\}$. By part (3) of that theorem the maximal solution is $x(t)=G^{-1}(t-t_0)$ on $I_0$. This is a strictly increasing bijection from $I_0$ onto $(p,q)$. The ends of
$G(J_0)$ are the limits of $G$ at $p$ and at $q$, and this gives the formulas for $\alpha$ and $\beta$. If $x(t_i)=x_i$, then $t_2-t_1=G(x_2)-G(x_1)$.

(2) If $q\in J$, then $g(q)=0$ by the choice of $(p,q)$. If $\beta$ were finite, then by part (3) of {prf:ref}`thm-separable-differential-equations` the limit $q$ of $x(t)$ as $t\to\beta$ would not be in $J$. So $\beta=\infty$. The other statements follow from (1).

(3) If $y(t_0)=c$, then $y$ is constant by the uniqueness in {prf:ref}`thm-uniqueness-locally-lipschitz-ode`. If $c-\delta<y(t_0)<c$, we have the situation of (2) with $q=c$. If $c<y(t_0)<c+\delta$, we apply this to $-y$.
:::

The theorem contains a picture of all solutions: on the line one marks the zeros of $g$, which are the constant solutions, and between them arrows to the right where $g>0$ and to the left where $g<0$. This is the *phase line* of the equation.
Blow-up for special right-hand sides, and the logistic equation $x'=rx(1-\frac xK)$, are in {prf:ref}`ex-blow-up-ode`.

:::{prf:example} Four model equations
:label: ex-model-equations-of-first-order

Let $k,\gamma>0$.

1. (Decay.) The solution of $x'=-kx$ with $x(0)=x_0$ is $x(t)=x_0e^{-kt}$. In every interval of time of the length $\frac{\log2}k$ it is divided by $2$.
1. (Cooling.) The temperature $x$ of a body in a surrounding of the temperature $a$ satisfies approximately $x'=-k(x-a)$. By {prf:ref}`thm-linear-equation-of-first-order`, or because $x-a$ satisfies the equation in (1), $x(t)=a+(x(0)-a)e^{-kt}$. So
   $x(t)\to a$ as $t\to\infty$.
1. (Fall with friction.) Let $v'=\gamma-kv^2$ with $v(0)=0$. The right-hand side is positive for $0\le v<w=\sqrt{\gamma/k}$ and $0$ at $w$. By {prf:ref}`thm-autonomous-equations-on-the-line` the solution exists for all $t\ge0$, it increases, and it tends to the final speed $w$.
   We have

   $$
   kt=\int_0^{v(t)}\frac{dr}{w^2-r^2}=\frac1{2w}\log\frac{w+v(t)}{w-v(t)},\qquad\text{so}\qquad v(t)=w\,\frac{1-e^{-2kwt}}{1+e^{-2kwt}}.
   $$

1. (Emptying of a vessel.) The height $x\ge0$ of the water in a cylindrical vessel with a hole in the bottom satisfies approximately $x'=-k\sqrt x$. The function $\sqrt x$ is not Lipschitz near $0$. For $x(0)=x_0>0$ the separation of the variables gives
   $2\sqrt{x_0}-2\sqrt{x(t)}=kt$, so $x(t)=\bigl(\sqrt{x_0}-\frac{kt}2\bigr)^2$ for $0\le t\le T=\frac{2\sqrt{x_0}}k$, and the vessel is empty at the time $T$. With $x(t)=0$ for $t>T$ this is a differentiable function on $[0,\infty)$ that satisfies the equation. Each
   of these solutions, for the different values of $x_0$, is $0$ from its time $T$ on. If we know only that the vessel is empty at some time, we cannot find the height at an earlier time.
:::

## Equations that are reduced by a substitution

:::{prf:proposition} Bernoulli, homogeneous, and Riccati equations
:label: prop-bernoulli-homogeneous-riccati

Let $I$ be an interval, and let $a,b,c\colon I\to\mathbb{R}$ be continuous.

1. (Bernoulli equation) Let $r\in\mathbb{R}$ with $r\neq0$ and $r\ne1$. A function $x\colon I\to(0,\infty)$ solves $x'=a(t)x+b(t)x^r$ if and only if the positive function $z=x^{1-r}$ solves the linear equation $z'=(1-r)\bigl(a(t)z+b(t)\bigr)$.
1. (Homogeneous equation) Let $I\subseteq(0,\infty)$, let $J$ be an open interval, and let $g\colon J\to\mathbb{R}$ be continuous. A function $x\colon I\to\mathbb{R}$ with $\frac{x(t)}t\in J$ for all $t$ solves $x'=g\bigl(\frac xt\bigr)$ if and only if the function $z(t)=\frac{x(t)}t$ solves the separable equation
   $z'=\frac1t\bigl(g(z)-z\bigr)$.
1. (Riccati equation) Let $u\colon I\to\mathbb{R}$ be a solution of $x'=a(t)x^2+b(t)x+c(t)$. The solutions $x\colon I\to\mathbb{R}$ with $x(t)\neq u(t)$ for all $t$ are the functions $x=u+\frac1z$, where $z\colon I\to\mathbb{R}$ is a solution without zeros of the linear equation
   $z'=-\bigl(2a(t)u(t)+b(t)\bigr)z-a(t)$.
1. (Riccati equation and linear equations) Let $a$ be continuously differentiable and without zeros. If $y\colon I\to\mathbb{R}$ is a solution without zeros of

   $$
   y''-\Bigl(b(t)+\frac{a'(t)}{a(t)}\Bigr)y'+a(t)c(t)\,y=0,
   $$

   then $x=-\frac{y'}{ay}$ solves the equation in (3), and every solution on $I$ of the equation in (3) has this form.
:::

:::{prf:proof}
(1) We have $x=z^{1/(1-r)}$, so $x$ is differentiable if and only if $z$ is, and $z'=(1-r)x^{-r}x'$. Since $x^{-r}(ax+bx^r)=az+b$, the equations are equivalent.

(2) From $x=tz$ we get $x'=z+tz'$. So $x'=g(z)$ is equivalent to $tz'=g(z)-z$.

(3) Let $x\colon I\to\mathbb{R}$ be differentiable with $x\ne u$ everywhere, and let $z=\frac1{x-u}$, so that $x-u=\frac1z$. Since $u$ is a solution,
$$
(ax^2+bx+c)-u'=a(x^2-u^2)+b(x-u)=\frac1z\Bigl(a\Bigl(2u+\frac1z\Bigr)+b\Bigr).
$$
The function $x$ is a solution if and only if this is $x'-u'=-\frac{z'}{z^2}$. We multiply by $-z^2$ and get the equation for $z$.

(4) Let $y$ be a solution without zeros of the linear equation, and let $x=-\frac{y'}{ay}$. So $y'=-axy$. We differentiate and insert the equation for $y''$:
$$
-a'xy-ax'y+a^2x^2y=y''=-\Bigl(b+\frac{a'}a\Bigr)axy-acy.
$$
We divide by $-ay$ and obtain $x'+\frac{a'}ax-ax^2=bx+\frac{a'}ax+c$, which is the Riccati equation. Conversely, let $x$ be a solution of the Riccati equation. By {prf:ref}`thm-linear-equation-of-first-order` there is a solution $y$ of $y'=-a(t)x(t)y$ with the value $1$ at some
point, and it has no zeros. The function $y'=-axy$ is differentiable, and the same computation in the other direction gives the linear equation for $y$.
:::

:::{prf:example} Equations solved by a substitution
:label: ex-equations-solved-by-substitution

1. The equation $x'=x-tx^2$ is a Bernoulli equation with $r=2$. For $z=\frac1x$ we get $z'=-z+t$, so $z=t-1+ce^{-t}$. The solution with $x(0)=1$ has $c=2$, and $x(t)=\frac1{t-1+2e^{-t}}$. The denominator has its least value at $t=\log2$, and this value is $\log2>0$. So this solution exists for all $t\in\mathbb{R}$.
1. The equation $x'=\frac{x^2+t^2}{tx}=\frac xt+\frac tx$ for $t>0$ and $x>0$ is homogeneous with $g(z)=z+\frac1z$. So $z'=\frac1{tz}$, $(z^2)'=\frac2t$, and $z^2=2\log t+c$. The solutions are $x(t)=t\sqrt{2\log t+c}$ for $t>e^{-c/2}$.
1. The Riccati equation $x'=x^2-2tx+t^2+1$ has the solution $u(t)=t$. In {prf:ref}`prop-bernoulli-homogeneous-riccati`(3) we have $2au+b=2t-2t=0$, so $z'=-1$ and $z=c-t$. The other solutions are $x(t)=t+\frac1{c-t}$, on the intervals $(-\infty,c)$ and $(c,\infty)$.
:::

## Exact equations

:::{prf:definition} Exact equation, integrating factor
:label: def-exact-differential-equation

Let $\Omega\subseteq\mathbb{R}^2$ be open and let $P,Q\colon\Omega\to\mathbb{R}$ be continuous. A *solution* of the equation
$$
P(t,x)+Q(t,x)\,x'=0
$$
is a differentiable function $x\colon I\to\mathbb{R}$ on an interval such that $(t,x(t))\in\Omega$ and $P(t,x(t))+Q(t,x(t))x'(t)=0$ for all $t\in I$. The equation is *exact* on $\Omega$ if there is a function $F\colon\Omega\to\mathbb{R}$ of class $C^1$ with $\partial_1F=P$ and $\partial_2F=Q$.
An *integrating factor* on $\Omega$ is a continuous function $\mu\colon\Omega\to\mathbb{R}$ without zeros such that the equation $\mu P+\mu Q\,x'=0$ is exact on $\Omega$.
:::

An equation and the same equation multiplied by $\mu$ have the same solutions.

:::{prf:theorem} Exact equations
:label: thm-exact-differential-equations

Let $\Omega\subseteq\mathbb{R}^2$ be open, and let $P,Q\colon\Omega\to\mathbb{R}$ be continuous.

1. Let the equation $P+Qx'=0$ be exact on $\Omega$ with the function $F$. A differentiable function $x\colon I\to\mathbb{R}$ on an interval with its graph in $\Omega$ is a solution if and only if $F(t,x(t))$ is constant on $I$. If $(t_0,x_0)\in\Omega$ and $Q(t_0,x_0)\neq0$, then near $(t_0,x_0)$ the set of the points with
   $F(t,x)=F(t_0,x_0)$ is the graph of a solution $x$ with $x(t_0)=x_0$, which is defined on an open interval.
1. Let $P$ and $Q$ be of class $C^1$. If the equation is exact on $\Omega$, then $\partial_2P=\partial_1Q$ on $\Omega$. Conversely, if $\partial_2P=\partial_1Q$ on $\Omega$ and $\Omega$ is the product of two open intervals, then the equation is exact on $\Omega$, and with any point $(t_0,x_0)\in\Omega$ one can take

   $$
   F(t,x)=\int_{t_0}^tP(s,x_0)\,ds+\int_{x_0}^xQ(t,y)\,dy.
   $$

1. Let $\Omega$ be the product of two open intervals, and let $P$ and $Q$ be of class $C^1$. A function $\mu\colon\Omega\to\mathbb{R}$ of class $C^1$ without zeros is an integrating factor if and only if

   $$
   Q\,\partial_1\mu-P\,\partial_2\mu=\mu\,(\partial_2P-\partial_1Q).
   $$

   In particular, if $Q$ has no zeros and $\frac{\partial_2P-\partial_1Q}Q=h(t)$ depends only on $t$, then $\mu(t,x)=e^{H(t)}$ with $H'=h$ is an integrating factor. If $P$ has no zeros and $\frac{\partial_1Q-\partial_2P}P=k(x)$ depends only on $x$, then $\mu(t,x)=e^{K(x)}$ with $K'=k$ is an integrating factor.
:::

:::{prf:proof}
(1) By the chain rule the derivative of $F(t,x(t))$ is $P(t,x(t))+Q(t,x(t))x'(t)$. It is $0$ on $I$ if and only if $F(t,x(t))$ is constant. If $\partial_2F(t_0,x_0)=Q(t_0,x_0)\ne0$, then by {prf:ref}`thm-implicit-function` the set of the solutions of $F(t,x)=F(t_0,x_0)$ is near $(t_0,x_0)$ the graph of a function of class $C^1$.

(2) If the equation is exact, then $F$ is of class $C^2$, so $\partial_2P=\partial_2\partial_1F=\partial_1\partial_2F=\partial_1Q$ by {prf:ref}`thm-symmetric-second-derivative`. Conversely, let $\partial_2P=\partial_1Q$ and let $F$ be given by the formula. Then $\partial_2F=Q$. We may differentiate the second integral with
respect to $t$ under the integral sign by {prf:ref}`thm-integrals-with-parameter`, because $\partial_1Q$ is bounded on compact sets. So
$$
\partial_1F(t,x)=P(t,x_0)+\int_{x_0}^x\partial_1Q(t,y)\,dy=P(t,x_0)+\int_{x_0}^x\partial_2P(t,y)\,dy=P(t,x).
$$
The partial derivatives of $F$ are continuous, so $F$ is of class $C^1$ by {prf:ref}`thm-partial-derivatives`.

(3) By (2) the function $\mu$ is an integrating factor if and only if $\partial_2(\mu P)=\partial_1(\mu Q)$, and this is the equation in (3). If $\mu=e^{H(t)}$, then $\partial_1\mu=h\mu$ and $\partial_2\mu=0$, and the equation reads $Qh\mu=\mu(\partial_2P-\partial_1Q)$. If $\mu=e^{K(x)}$, it reads $-Pk\mu=\mu(\partial_2P-\partial_1Q)$. The functions $h$ and $k$ are
continuous, so $H$ and $K$ exist and $\mu$ is of class $C^1$.
:::

In the language of differential forms the equation is exact if the form $P\,dt+Q\,dx$ is the differential of a function. So the converse in (2) holds for every simply connected open set $\Omega$, by {prf:ref}`cor-closed-one-forms-on-simply-connected-sets`. It fails for
$P=-\frac x{t^2+x^2}$ and $Q=\frac t{t^2+x^2}$ on the plane without the origin: along the unit circle the integral of the form is $2\pi$.

:::{prf:example} Exact equations
:label: ex-exact-differential-equations

1. The equation $2tx+(t^2+3x^2)x'=0$ is exact on $\mathbb{R}^2$ with $F(t,x)=t^2x+x^3$. For every $t$ and $c$ there is exactly one real number $x$ with $x^3+t^2x=c$, because the left side is strictly increasing in $x$ and takes all real values. If $c\ne0$, then $x\neq0$ and $Q=t^2+3x^2>0$. So for every $c\neq0$ the
   equation $x^3+t^2x=c$ defines one solution $x$ on $\mathbb{R}$, and for $c=0$ it defines the solution $0$.
1. The equation $(3t^2x+x^2)+(2t^3+3tx)x'=0$ on the set $t>0$, $x>0$ is not exact: $\partial_2P=3t^2+2x$ and $\partial_1Q=6t^2+3x$. Here $\frac{\partial_1Q-\partial_2P}P=\frac{3t^2+x}{x(3t^2+x)}=\frac1x$, so $\mu=x$ is an integrating factor. The equation $3t^2x^2+x^3+(2t^3x+3tx^2)x'=0$ is exact with $F(t,x)=t^3x^2+tx^3$.
1. For the linear equation $x'=a(t)x+b(t)$ we have $P=-a(t)x-b(t)$ and $Q=1$. If $a$ and $b$ are of class $C^1$ on an open interval, then $\frac{\partial_2P-\partial_1Q}Q=-a(t)$, and the integrating factor is $e^{-A(t)}$ with $A'=a$, as in the proof of {prf:ref}`thm-linear-equation-of-first-order`.
:::

## Linear equations of higher order

For a polynomial $p(z)=z^n+a_{n-1}z^{n-1}+\dots+a_0$ with complex coefficients let $p(D)x=x^{(n)}+a_{n-1}x^{(n-1)}+\dots+a_0x$. By {prf:ref}`thm-linear-equations-of-order-n` the solutions of $p(D)x=0$ are the linear combinations of the functions $t^ie^{\lambda t}$,
where $\lambda$ is a zero of $p$ and $i$ is less than its multiplicity. The difference of two solutions of $p(D)x=f$ solves $p(D)x=0$. So it is enough to find one solution of $p(D)x=f$.

:::{prf:theorem} Right-hand sides with polynomials and exponential functions
:label: thm-undetermined-coefficients

Let $p$ be a monic polynomial of degree $n\ge1$ with complex coefficients, let $\lambda\in\mathbb{C}$, and let $m\ge0$ be the multiplicity of $\lambda$ as a zero of $p$, with $m=0$ if $p(\lambda)\ne0$. Let $q\ne0$ be a polynomial of degree $d$ with complex coefficients.

1. There is exactly one polynomial $r$ such that $x(t)=t^mr(t)e^{\lambda t}$ solves

   $$
   p(D)x=q(t)e^{\lambda t}\qquad\text{on }\mathbb{R}.
   $$

   Its degree is $d$.
1. Let $q(t)=1$, that is, $d=0$. Then $r$ is the constant $\frac1{p^{(m)}(\lambda)}$. In particular $x(t)=\frac{e^{\lambda t}}{p(\lambda)}$ if $p(\lambda)\neq0$.
1. Let the coefficients of $p$ be real, let $\lambda=\alpha+\mathrm{i}\beta$ with $\alpha,\beta\in\mathbb{R}$ and $\beta\ne0$, and let $q_1,q_2$ be real polynomials of degree at most $d$. Then there are real polynomials $r_1,r_2$ of degree at most $d$ such that $x(t)=t^me^{\alpha t}\bigl(r_1(t)\cos\beta t+r_2(t)\sin\beta t\bigr)$ solves

   $$
   p(D)x=e^{\alpha t}\bigl(q_1(t)\cos\beta t+q_2(t)\sin\beta t\bigr)\qquad\text{on }\mathbb{R}.
   $$
:::

:::{prf:proof}
(1) For a function $u$ of class $C^\infty$ we have $D(e^{\lambda t}u)=e^{\lambda t}(D+\lambda)u$, and so $p(D)(e^{\lambda t}u)=e^{\lambda t}p(D+\lambda)u$. Write $p(z+\lambda)=z^ms(z)$ with a polynomial $s$ and $s(0)\ne0$. So the function $x=t^mre^{\lambda t}$ solves the equation if and only if
$$
s(D)D^m(t^mr)=q.
$$
For $e\ge0$ let $V_e$ be the space of the polynomials of degree at most $e$. The linear map $r\mapsto D^m(t^mr)$ sends $t^j$ to $\frac{(j+m)!}{j!}t^j$. So it is a bijection of $V_e$ onto itself and it preserves the degree. The linear map $s(D)$ sends $t^j$ to $s(0)t^j$ plus a polynomial of smaller degree. So it
preserves the degree too, it is injective, and hence it is a bijection of the finite-dimensional space $V_e$. Since this holds for all $e$, there is exactly one polynomial $r$ with $s(D)D^m(t^mr)=q$, and its degree is $d$.

(2) For a constant $r$ we get $s(D)D^m(t^mr)=s(0)\,m!\,r$, and $s(0)=\frac{p^{(m)}(\lambda)}{m!}$ by Taylor's formula for the polynomial $p$. So the equation $s(D)D^m(t^mr)=1$ says that $p^{(m)}(\lambda)\,r=1$.

(3) Let $q=q_1-\mathrm{i}q_2$. Then the right-hand side is the real part of $q(t)e^{\lambda t}$. If $q=0$, we take $r_1=r_2=0$. Otherwise let $r$ be as in (1) for $q$, and write $r=r_1-\mathrm{i}r_2$ with real polynomials $r_1$ and $r_2$. Since $p$ has real coefficients, the real part of $t^mr(t)e^{\lambda t}$ solves the equation with the real part of the
right-hand side, and it has the form in (3).
:::

:::{prf:example} Oscillator with a periodic force
:label: ex-forced-oscillator

Let $\omega,\nu>0$ and $c\ge0$. The equation
$$
x''+2cx'+\omega^2x=\cos\nu t
$$
describes a spring with friction and a periodic force. The equation without the force is in {prf:ref}`ex-damped-oscillator`. The right-hand side is the real part of $e^{\mathrm{i}\nu t}$, and $p(z)=z^2+2cz+\omega^2$, so $p(\mathrm{i}\nu)=\omega^2-\nu^2+2\mathrm{i}c\nu$.

1. Let $c>0$ or $\nu\neq\omega$. Then $p(\mathrm{i}\nu)\ne0$. We write $p(\mathrm{i}\nu)=\frac1Re^{\mathrm{i}\varphi}$ with

   $$
   R=\frac1{\sqrt{(\omega^2-\nu^2)^2+4c^2\nu^2}}\qquad\text{and}\qquad0\le\varphi\le\pi.
   $$

   By {prf:ref}`thm-undetermined-coefficients`(2) the real part $R\cos(\nu t-\varphi)$ of $\frac{e^{\mathrm{i}\nu t}}{p(\mathrm{i}\nu)}$ is a solution. It oscillates with the frequency of the force, the amplitude $R$, and a delay.
1. Let $c>0$. The zeros of $p$ have negative real parts. So every solution of the equation without the force tends to $0$ as $t\to\infty$, and every solution $x$ satisfies $x(t)-R\cos(\nu t-\varphi)\to0$.
1. Let $c>0$, and consider $R$ as a function of $\nu$. We have

   $$
   \frac1{R^2}=\bigl(\nu^2-(\omega^2-2c^2)\bigr)^2+4c^2(\omega^2-c^2).
   $$

   If $2c^2<\omega^2$, then $R$ has its greatest value $\frac1{2c\sqrt{\omega^2-c^2}}$ at $\nu=\sqrt{\omega^2-2c^2}$. This value is large if $c$ is small. If $2c^2\ge\omega^2$, then $R$ is a strictly decreasing function of $\nu$.
1. (Resonance) Let $c=0$ and $\nu=\omega$. Then $\mathrm{i}\omega$ is a simple zero of $p$ and $p'(\mathrm{i}\omega)=2\mathrm{i}\omega$. So the real part of $\frac{te^{\mathrm{i}\omega t}}{2\mathrm{i}\omega}$ is a solution, which is

   $$
   x(t)=\frac{t\sin\omega t}{2\omega}.
   $$

   All other solutions differ from it by $c_1\cos\omega t+c_2\sin\omega t$. So every solution is unbounded.
1. (Beats) Let $c=0$ and $\nu\ne\omega$. The solution with $x(0)=x'(0)=0$ is

   $$
   x(t)=\frac{\cos\nu t-\cos\omega t}{\omega^2-\nu^2}=\frac2{\omega^2-\nu^2}\,\sin\frac{(\omega-\nu)t}2\,\sin\frac{(\omega+\nu)t}2.
   $$

   If $\nu$ is close to $\omega$, this is an oscillation with a frequency close to $\omega$ whose amplitude changes slowly.
:::

:::{prf:proposition} Euler's differential equation
:label: prop-euler-differential-equation

Let $n\ge1$, let $a_0,\dots,a_{n-1}\in\mathbb{C}$ and $a_n=1$, and let $f\colon(0,\infty)\to\mathbb{C}$ be continuous. Let
$$
q(z)=\sum_{k=0}^na_k\,z(z-1)\cdots(z-k+1),
$$
where the product is $1$ for $k=0$.

1. A function $x\colon(0,\infty)\to\mathbb{C}$ solves

   $$
   t^nx^{(n)}+a_{n-1}t^{n-1}x^{(n-1)}+\dots+a_1tx'+a_0x=f(t)
   $$

   if and only if the function $y(s)=x(e^s)$ solves the equation with constant coefficients $q(D)y=f(e^s)$ on $\mathbb{R}$.
1. Let $f=0$, let $\lambda_1,\dots,\lambda_k$ be the different zeros of $q$, and let $m_1,\dots,m_k$ be their multiplicities. The functions $t^{\lambda_j}(\log t)^i$ for $1\le j\le k$ and $0\le i<m_j$, where $t^\lambda=e^{\lambda\log t}$, form a basis of the space of the solutions.
:::

:::{prf:proof}
(1) The function $y$ is $n$ times differentiable if and only if $x$ is, because $x(t)=y(\log t)$. We show by induction on $k\le n$ that the function $w_k(s)=e^{ks}x^{(k)}(e^s)$ is equal to $D(D-1)\cdots(D-k+1)y$. This is clear for $k=0$. For $k<n$ the chain rule gives
$w_k'(s)=k\,w_k(s)+e^{(k+1)s}x^{(k+1)}(e^s)$, so $w_{k+1}=(D-k)w_k$. Now we insert $t=e^s$ into the equation for $x$. The left side becomes $\sum_ka_kw_k=q(D)y$.

(2) By {prf:ref}`thm-linear-equations-of-order-n`(2) the functions $s^ie^{\lambda_js}$ form a basis of the space of the solutions of $q(D)y=0$. We insert $s=\log t$.
:::

For $t^2x''-tx'+x=0$ we have $q(z)=z(z-1)-z+1=(z-1)^2$, and the solutions are $c_1t+c_2t\log t$. For $t^2x''+tx'+x=0$ we have $q(z)=z^2+1$, and the real solutions are $c_1\cos(\log t)+c_2\sin(\log t)$.

:::{prf:proposition} Reduction of the order
:label: prop-reduction-of-order

Let $I$ be an interval, let $a,b,f\colon I\to\mathbb{K}$ be continuous, where $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$, and let $u\colon I\to\mathbb{K}$ be a solution without zeros of $u''+a(t)u'+b(t)u=0$.

1. Let $v\colon I\to\mathbb{K}$ be twice differentiable. The function $x=uv$ solves $x''+a(t)x'+b(t)x=f(t)$ if and only if $w=v'$ solves the linear equation of the first order

   $$
   w'+\Bigl(\frac{2u'(t)}{u(t)}+a(t)\Bigr)w=\frac{f(t)}{u(t)}.
   $$

1. Let $t_0\in I$ and $A(t)=\int_{t_0}^ta(s)\,ds$. The functions $u$ and

   $$
   x(t)=u(t)\int_{t_0}^t\frac{e^{-A(s)}}{u(s)^2}\,ds
   $$

   form a basis of the space of the solutions of $x''+a(t)x'+b(t)x=0$.
:::

:::{prf:proof}
(1) We have $x'=u'v+uv'$ and $x''=u''v+2u'v'+uv''$. So
$$
x''+ax'+bx=(u''+au'+bu)v+uv''+(2u'+au)v'=u\Bigl(w'+\Bigl(\frac{2u'}u+a\Bigr)w\Bigr).
$$

(2) The derivative of $w=u^{-2}e^{-A}$ is $-\bigl(\frac{2u'}u+a\bigr)w$. By (1) with $f=0$ the function $x=uv$ with $v'=w$ is a solution. Since $v$ has a derivative without zeros, it is not constant, so $x$ and $u$ are linearly independent. The space of the solutions has dimension $2$ by
{prf:ref}`thm-linear-equations-of-order-n`(1).
:::

For example, $(1-t^2)x''-2tx'+2x=0$ has the solution $u(t)=t$. On $(0,1)$ we have $a(t)=-\frac{2t}{1-t^2}$, and $\frac1{1-t^2}$ is a function $e^{-A}$ with $A'=a$. Since $\frac1{t^2(1-t^2)}=\frac1{t^2}+\frac1{1-t^2}$, a second solution is
$$
x(t)=t\Bigl(-\frac1t+\frac12\log\frac{1+t}{1-t}\Bigr)=\frac t2\log\frac{1+t}{1-t}-1.
$$

% history

Boole's treatise of 1859 treats equations with separated variables, homogeneous equations, linear
equations, and the equation $x'=a(t)x+b(t)x^r$ in its second chapter, and proves the criterion for
exact equations in the third (Chapter II, Arts. 4–11, and Chapter III, Art. 1 of
{cite}`Boole1859`). Its ninth chapter contains the linear equations with constant coefficients,
the substitution $t=e^s$ for the equations with the terms $t^kx^{(k)}$, and the reduction of the
order by means of a known solution (Chapter IX, Arts. 5–13, pp. 193–204 of {cite}`Boole1859`).

The same methods are in the second, fifth, and sixth chapters of the book of Ince (Sections
2.1–2.2, 5.22, and 6.1–6.3 of {cite}`Ince1927`). There one also finds dates: for the equation of
Bernoulli the year 1695, and for the one of Riccati the year 1724 (Sections 2.14 and 2.15, pp.
22–25 of {cite}`Ince1927`). Ince finds special solutions of linear equations with constant
coefficients by computing with polynomials in the operator of differentiation (Section 6.2, pp.
138–140 of {cite}`Ince1927`), as in the proof of {prf:ref}`thm-undetermined-coefficients`.

Recent textbooks add the question on which interval a solution exists. The time of blow-up of an
autonomous equation is computed in the book of Teschl (Section 1.3 of {cite}`Teschl2012`), which
also has the equations solved by a substitution (Section 1.4 of {cite}`Teschl2012`) and the
oscillator with a periodic force (Section 3.3 of {cite}`Teschl2012`). The book of Ahmad and
Ambrosetti gives many worked examples for all the methods of this page (Sections 1.4, 3.1–3.5, and
5.3–5.6 of {cite}`AhmadAmbrosetti2015`).

% formalisation-note

Mathlib has general theorems on existence and uniqueness, in `Mathlib/Analysis/ODE/PicardLindelof.lean` (by Yury Kudryashov and Winston Yin) and `Mathlib/Analysis/ODE/ExistUnique.lean` (by Winston Yin), but the methods of this page were not found
there at this commit, except for the existence of a primitive of a closed form on a convex open set. Tau Ceti has the scalar linear equation in `TauCeti/Analysis/ODE/ScalarLinear.lean` and `TauCeti/Analysis/ODE/Propagator/Liouville.lean`, the variation of constants in `TauCeti/Analysis/ODE/VariationOfConstants.lean`,
the solution of an autonomous equation between two equilibria in `TauCeti/Analysis/ODE/Heteroclinic.lean`, and
the logistic equation in `TauCeti/Analysis/ODE/Logistic.lean` (all by the Tau Ceti contributors). Separable, Bernoulli, and Riccati equations, integrating factors for exact equations, and resonance were not found in Mathlib or Tau Ceti at these commits.
