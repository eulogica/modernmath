(sec-variational-equation)=
# The variational equation and smooth flows

The flow of a continuously differentiable Lipschitz vector field on a Banach space is continuously differentiable, and its derivative with
respect to the starting point solves a linear differential equation along each orbit, the variational equation. More generally, the flow has
as many continuous derivatives as the field. For example, the field $v(x)=\sin x$ on the real line has the rest points $0$ and $\pi$. For
every $x$ the derivative $u(t)=\varphi_t'(x)$ of its flow solves the equation $u'=\cos(\varphi_t(x))\,u$ with $u(0)=1$. So
$\varphi_t'(0)=e^t$ and $\varphi_t'(\pi)=e^{-t}$: orbits near $0$ move away from it, and orbits near $\pi$ approach it.

This page contains linear equations with their propagators ({prf:ref}`thm-linear-time-dependent-equations`); maps that are continuous in the
time and $k$ times continuously differentiable in a parameter ({prf:ref}`def-class-c0k` and {prf:ref}`lem-rules-for-class-c0k`); the theorem
that the solutions of a differential equation have a derivative with respect to parameters and initial values, which solves the linearised
equation ({prf:ref}`thm-derivative-with-respect-to-parameters`); and derivatives of higher order
({prf:ref}`thm-smooth-dependence-on-parameters`). It applies them to the evolution family of a time-dependent field
({prf:ref}`thm-variational-equation`), to flows ({prf:ref}`thm-derivative-of-a-flow`), and to the derivative at a rest point
({prf:ref}`prop-linearisation-at-a-rest-point`). It ends with the theorem that the complete vector fields on a smooth manifold are the
generators of the smooth actions of the real line ({prf:ref}`thm-complete-fields-and-smooth-flows`), and with linear fields, fields on the
line, and a Lipschitz field whose flow is not differentiable ({prf:ref}`ex-variational-equation`).

**Conventions.** Throughout, $E$ is a real Banach space, $J\subseteq\mathbb{R}$ is an interval with more than one point, and derivatives of
curves on intervals are one-sided at end points ({prf:ref}`def-derivative`). For normed spaces $Q$ and $F$ the space $B(Q,F)$ of the
operators from $Q$ to $F$ has the operator norm ({prf:ref}`def-operator-norm`), and $B(E)=B(E,E)$. A field over $J$ is a time-dependent
Lipschitz vector field in the sense of {prf:ref}`def-time-dependent-lipschitz-field`, with a continuous Lipschitz rate $\kappa$. Its
evolution family $X(t,s)$ is that of {prf:ref}`def-evolution-family`. The classes $C^k$ with $0\leq k\leq\infty$ are those of
{prf:ref}`def-higher-frechet-derivatives`. Derivatives with respect to a variable $p$ are denoted by $D_p$
({prf:ref}`thm-partial-derivatives`). Integrals between two points are those of {prf:ref}`def-integral-between-two-points`.

(sec-ve-linear-equations)=
## Linear equations

The variational equation is linear with coefficients that depend on the time. The integral curves of such an equation depend linearly on
their initial values, so its evolution family consists of operators.

That every initial value has exactly one solution is also in {prf:ref}`thm-linear-ode-global-solutions`, and the propagator is that of
{prf:ref}`def-propagator-linear-ode`.

:::{prf:theorem} Linear equations and their propagators
:label: thm-linear-time-dependent-equations

Let $A\colon J\to B(E)$ be continuous. Then $(t,x)\mapsto A(t)x$ is a field over $J$ with the Lipschitz rate $t\mapsto\|A(t)\|$. Its
evolution family $U(t,s)$, the *propagator* of $A$, has the following properties.

1. Every $U(t,s)$ is a bounded linear operator on $E$ with the inverse $U(s,t)$, and $\|U(t,s)\|\leq\exp\bigl|\int_s^t\|A(r)\|\,dr\bigr|$.
1. Let $s\in J$. The curve $t\mapsto U(t,s)$ is the only differentiable curve $W\colon J\to B(E)$ with $W'(t)=A(t)W(t)$ for all $t\in J$ and
   $W(s)=\mathrm{id}_E$.
1. The map $(t,s)\mapsto U(t,s)$ from $J\times J$ to $B(E)$ is continuous, and $\frac{\partial}{\partial s}U(t,s)=-U(t,s)A(s)$.
1. Let $b\colon J\to E$ be continuous, let $s\in J$, and let $x\in E$. The only differentiable curve $y\colon J\to E$ with
   $y'(t)=A(t)y(t)+b(t)$ for all $t\in J$ and $y(s)=x$ is

   $$
   y(t)=U(t,s)x+\int_s^tU(t,\tau)b(\tau)\,d\tau .
   $$

1. If $A(t)=A$ does not depend on $t$, then $U(t,s)=\exp((t-s)A)$.
:::

:::{prf:proof}
The map $t\mapsto A(t)x$ is continuous, and $\|A(t)x-A(t)y\|\leq\|A(t)\|\,\|x-y\|$. We use the following form of the chain rule. If a curve
$c$ on $J$ is differentiable at $t$ and a map $g$ is differentiable at $c(t)$, then $g\circ c$ has the derivative $Dg(c(t))c'(t)$ at $t$.
This follows from the definitions, also at an end point of $J$. For a bounded bilinear map $b$ it gives
$b(c_1,c_2)'=b(c_1',c_2)+b(c_1,c_2')$ ({prf:ref}`prop-derivative-linear-bilinear`(2)).

(1) Linear combinations of integral curves are integral curves, because $A(t)$ is linear. So $U(t,s)$ is linear, and it maps $0$ to $0$. The
bound is {prf:ref}`thm-evolution-maps-bi-lipschitz`(1) for the points $x$ and $0$. The inverse is $U(s,t)$ by
{prf:ref}`thm-evolution-family`(1).

(2) The map $(t,W)\mapsto A(t)W$ is a field over $J$ on the Banach space $B(E)$, with the Lipschitz rate $\|A(t)\|$. By
{prf:ref}`thm-integral-curves-of-time-dependent-fields` there is exactly one curve $W$ as in (2). For $x\in E$ the curve $t\mapsto W(t)x$ is
an integral curve of $(t,y)\mapsto A(t)y$ with the value $x$ at $s$. So $W(t)x=U(t,s)x$.

(3) Fix $r\in J$. By (1) and {prf:ref}`thm-evolution-family`(1), $U(t,s)=U(t,r)U(s,r)^{-1}$. By (2) the curve $U(\cdot,r)$ is continuous,
and the inversion of operators is of class $C^\infty$ on the open set of the invertible operators, with the derivative
$H\mapsto-T^{-1}HT^{-1}$ at $T$ ({prf:ref}`prop-inversion-differentiable`). So $U$ is continuous on $J\times J$, and with $r=t$ the
derivative of $s\mapsto U(s,t)^{-1}$ is $-U(s,t)^{-1}A(s)U(s,t)U(s,t)^{-1}=-U(t,s)A(s)$.

(4) The map $(t,y)\mapsto A(t)y+b(t)$ is a field over $J$, so there is exactly one such curve. Let $y$ be the curve in the formula. Since
$U(t,\tau)=U(t,s)U(s,\tau)$, we have $y(t)=U(t,s)z(t)$ with $z(t)=x+\int_s^tU(s,\tau)b(\tau)\,d\tau$. Then $y(s)=x$, and

$$
y'(t)=A(t)U(t,s)z(t)+U(t,s)U(s,t)b(t)=A(t)y(t)+b(t)
$$

by {prf:ref}`thm-first-fundamental-theorem-of-calculus`(2).

(5) The curve $t\mapsto\exp((t-s)A)$ has the derivative $A\exp((t-s)A)$ and the value $\mathrm{id}_E$ at $s$ by
{prf:ref}`thm-exponential-derivative`(1). So (5) follows from (2).
:::

The formula in (4) is called the *variation of constants* formula, or Duhamel's formula. For $E=\mathbb{R}^n$ the propagator is also called
the fundamental matrix, or the transition matrix, of the equation.

(sec-ve-parameters)=
## Dependence on parameters

The derivatives with respect to the initial value and with respect to a parameter $p$ in the equation $y'=f(t,p,y)$ are treated together.
The function $f$ has to be differentiable in $p$ and $y$, but in $t$ it need only be continuous. The next definition is adapted to this
situation.

:::{prf:definition} Maps of class $C^{0,k}$
:label: def-class-c0k

Let $P$ be an open subset of a normed space $Q$, let $F$ be a normed space, and let $g\colon J\times P\to F$ be a map. The map $g$ is of
*class $C^{0,0}$* if it is continuous. For $k\geq1$ it is of *class $C^{0,k}$* if it is continuous, if $p\mapsto g(t,p)$ is differentiable
on $P$ for every $t\in J$, and if the map $D_pg\colon J\times P\to B(Q,F)$ is of class $C^{0,k-1}$. It is of *class $C^{0,\infty}$* if it is
of class $C^{0,k}$ for all $k$.
:::

So a map of class $C^{0,k}$ is continuous in the time and $k$ times continuously differentiable in the parameter. If $J$ is open and $g$ is
of class $C^k$ on $J\times P$, then $g$ is of class $C^{0,k}$. The converse fails for $k\geq1$: if $a\colon J\to\mathbb{R}$ is continuous
but not differentiable and $E\neq0$, then $(t,x)\mapsto a(t)x$ is of class $C^{0,\infty}$ on $J\times E$, but not of class $C^1$.

:::{prf:lemma} Rules for the class $C^{0,k}$
:label: lem-rules-for-class-c0k

Let $P$ be an open subset of a normed space $Q$, let $F$ and $G$ be normed spaces, and let $0\leq k<\infty$.

1. Let $R$ be a metric space with the metric $d$, let $g\colon J\times R\to F$ be continuous, let $I\subseteq J$ be a compact interval, and
   let $c\colon I\to R$ be continuous. For every $\varepsilon>0$ there is $\delta>0$ such that $\|g(t,r)-g(t,c(t))\|\leq\varepsilon$ for all
   $t\in I$ and $r\in R$ with $d(r,c(t))\leq\delta$.
1. A map of class $C^{0,k+1}$ is of class $C^{0,k}$. A map $(g_1,g_2)$ into a product is of class $C^{0,k}$ if and only if $g_1$ and $g_2$
   are.
1. Let $V\subseteq F$ be open, and let $g\colon J\times P\to V$ and $h\colon J\times V\to G$ be of class $C^{0,k}$. Then
   $(t,p)\mapsto h(t,g(t,p))$ is of class $C^{0,k}$. In particular $h$ may be a map $V\to G$ of class $C^k$.
1. Let $F$ be a Banach space, let $s\in J$, and let $g\colon J\times P\to F$ be of class $C^{0,k}$. Then
   $(t,p)\mapsto\int_s^tg(\tau,p)\,d\tau$ is of class $C^{0,k}$. If $k\geq1$, its derivative with respect to $p$ is
   $\int_s^tD_pg(\tau,p)\,d\tau$.
1. Let $F$ be a Banach space, let $J$ be open, and let $k\geq1$. Let $g\colon J\times P\to F$ be of class $C^{0,k}$, and suppose that the
   partial derivative $\partial_tg$ exists on $J\times P$ and is of class $C^{k-1}$ on $J\times P$. Then $g$ is of class $C^k$ on
   $J\times P$.
:::

:::{prf:proof}
(1) If this fails for some $\varepsilon$, there are $t_n\in I$ and $r_n\in R$ with $d(r_n,c(t_n))\leq\frac1n$ and
$\|g(t_n,r_n)-g(t_n,c(t_n))\|>\varepsilon$. A subsequence of $(t_n)$ converges to a point $t\in I$. Along it $r_n\to c(t)$, and $g(t_n,r_n)$
and $g(t_n,c(t_n))$ both converge to $g(t,c(t))$, a contradiction.

(2) This follows by induction on $k$ from the definition, with {prf:ref}`prop-derivative-linear-bilinear`(3) for the maps into a product.

(3) For $k=0$ this is clear. Let $k\geq1$, and let the assertion hold for $k-1$. By the chain rule the derivative of $p\mapsto h(t,g(t,p))$
is $D_yh(t,g(t,p))\circ D_pg(t,p)$, where $D_yh$ is the derivative of $h$ in its second variable. By (2) and the assertion for $k-1$, the
map $(t,p)\mapsto(D_yh(t,g(t,p)),D_pg(t,p))$ is of class $C^{0,k-1}$. The composition of operators is a bounded bilinear map, so it is of
class $C^\infty$ ({prf:ref}`prop-composition-bilinear`(1) and {prf:ref}`prop-ck-maps`(2)). By the assertion for $k-1$ again, the derivative
is of class $C^{0,k-1}$.

(4) Let $H(t,p)$ be the integral. Let $t_0\in J$ and $p_0\in P$, and let $I\subseteq J$ be a compact interval that contains $s$ and a
neighbourhood of $t_0$ in $J$. By (1) for the constant curve $p_0$, the supremum of $\|g(\tau,p)-g(\tau,p_0)\|$ over $\tau\in I$ tends to
$0$ as $p\to p_0$. So $H(t,p)-H(t,p_0)\to0$ as $p\to p_0$, uniformly for $t\in I$. Since $t\mapsto H(t,p_0)$ is continuous, $H$ is
continuous at $(t_0,p_0)$. This is the case $k=0$. Let $k\geq1$. For small $q\in Q$ and $\tau\in I$ the mean value inequality
({prf:ref}`thm-mean-value-inequality-normed`(3)) gives

$$
\|g(\tau,p_0+q)-g(\tau,p_0)-D_pg(\tau,p_0)q\|\leq\sup_{0\leq\theta\leq1}\|D_pg(\tau,p_0+\theta q)-D_pg(\tau,p_0)\|\,\|q\| .
$$

By (1) for $D_pg$, the supremum tends to $0$ as $q\to0$, uniformly for $\tau\in I$. We integrate and find that
$D_pH(t,p_0)=\int_s^tD_pg(\tau,p_0)\,d\tau$, because the evaluation of operators at $q$ commutes with the integral. The map $D_pg$ has
values in the Banach space $B(Q,F)$ and is of class $C^{0,k-1}$. By induction on $k$, $D_pH$ is of class $C^{0,k-1}$.

(5) For $k=1$ the partial derivatives $\partial_tg$ and $D_pg$ are continuous, so $g$ is of class $C^1$ by
{prf:ref}`thm-partial-derivatives`(3). Let $k\geq2$, and let the assertion hold for $k-1$. The map $D_pg$ is of class $C^{0,k-1}$. Let
$s\in J$. By {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1) we have $g(t,p)=g(s,p)+\int_s^t\partial_tg(\tau,p)\,d\tau$ for all
$t\in J$, and $\partial_tg$ is of class $C^{0,1}$. By (4),

$$
D_pg(t,p)=D_pg(s,p)+\int_s^tD_p(\partial_tg)(\tau,p)\,d\tau .
$$

So $\partial_t(D_pg)=D_p(\partial_tg)$, and this map is of class $C^{k-2}$ on $J\times P$. By the assertion for $k-1$, the map $D_pg$ is of
class $C^{k-1}$ on $J\times P$. Since $\partial_tg$ is of class $C^{k-1}$ too, $Dg$ is of class $C^{k-1}$, and $g$ is of class $C^k$.
:::

If the equation for $y(t,p)$ is differentiated formally with respect to $p$, a linear equation for the derivative results. The proof of the
next theorem shows first that this equation has a solution $W$, and then that $W$ is the derivative.

For equations whose right-hand side is defined on an open set, and whose solutions need not exist for all times, the derivatives with
respect to the initial values and to a parameter are in {prf:ref}`thm-differentiability-of-the-general-solution` and
{prf:ref}`cor-sensitivity-equation`. Here a Lipschitz condition gives solutions on the whole interval $J$, which may contain its end points.

:::{prf:theorem} Derivative with respect to parameters
:label: thm-derivative-with-respect-to-parameters

Let $P$ be an open subset of a real normed space $Q$. Let $f\colon J\times P\times E\to E$ be of class $C^{0,1}$ as a map of $t\in J$ and
$(p,y)\in P\times E$, and let $\kappa\colon J\to[0,\infty)$ be a continuous function with $\|f(t,p,y)-f(t,p,z)\|\leq\kappa(t)\|y-z\|$ for
all $t\in J$, $p\in P$, and $y,z\in E$. Let $s\in J$, and let $\xi\colon P\to E$ be of class $C^1$. For $p\in P$ let
$y(\cdot,p)\colon J\to E$ be the curve with

$$
\frac{\partial}{\partial t}y(t,p)=f(t,p,y(t,p))\quad\text{for all }t\in J\qquad\text{and}\qquad y(s,p)=\xi(p) .
$$

Then the map $y\colon J\times P\to E$ is of class $C^{0,1}$. For $p\in P$ the curve $W(t)=D_py(t,p)$ in $B(Q,E)$ is the only differentiable
curve with

$$
\begin{gathered}
W'(t)=D_yf(t,p,y(t,p))\,W(t)+D_pf(t,p,y(t,p))\quad\text{for all }t\in J\\
\text{and}\quad W(s)=D\xi(p) .
\end{gathered}
$$
:::

:::{prf:proof}
The curves $y(\cdot,p)$ exist and are unique by {prf:ref}`thm-integral-curves-of-time-dependent-fields`. Let $p_0\in P$, let $I\subseteq J$
be a compact interval with $s\in I$, and let $C=\exp\int_I\kappa(r)\,dr$.

*Continuity.* We show, using of the hypotheses on $f$ and $\xi$ only that they are continuous and that $f$ has the Lipschitz rate $\kappa$,
that $y$ is continuous. {prf:ref}`prop-comparison-with-integral-curves`, applied to the field $f(\cdot,p,\cdot)$ and the curve
$y(\cdot,p_0)$, gives for $t\in I$

$$
\|y(t,p)-y(t,p_0)\|\leq C\,\|\xi(p)-\xi(p_0)\|+C\int_I\|f(\tau,p_0,y(\tau,p_0))-f(\tau,p,y(\tau,p_0))\|\,d\tau .
$$

By {prf:ref}`lem-rules-for-class-c0k`(1) for the map $f$ and the curve $\tau\mapsto(p_0,y(\tau,p_0))$ in $P\times E$, the right side tends
to $0$ as $p\to p_0$, uniformly for $t\in I$. Since $t\mapsto y(t,p_0)$ is continuous, and since every point of $J$ has a neighbourhood in
$J$ that is contained in such an interval $I$, the map $y$ is continuous.

*The linearised equation.* The maps $A(t,p)=D_yf(t,p,y(t,p))$ and $B(t,p)=D_pf(t,p,y(t,p))$ with values in $B(E)$ and $B(Q,E)$ are
continuous on $J\times P$, and $\|A(t,p)\|\leq\kappa(t)$. The space $B(Q,E)$ is a Banach space, because $E$ is one
({prf:ref}`prop-operator-space-complete`). So $(t,W)\mapsto A(t,p)W+B(t,p)$ is a field over $J$ on $B(Q,E)$ with the Lipschitz rate
$\kappa$. Let $W(\cdot,p)$ be its integral curve with $W(s,p)=D\xi(p)$. By the first part of the proof, applied to this field with the
parameter $p$, the map $W\colon J\times P\to B(Q,E)$ is continuous.

*The derivative.* We write $y_0(t)=y(t,p_0)$ and $W_0(t)=W(t,p_0)$. For small $q\in Q$ let $\gamma(t)=y_0(t)+W_0(t)q$. Then

$$
\begin{aligned}
f(t,p_0+q,\gamma(t))-\gamma'(t)={}&f\bigl(t,(p_0,y_0(t))+(q,W_0(t)q)\bigr)-f(t,p_0,y_0(t))\\
&-D_{(p,y)}f(t,p_0,y_0(t))(q,W_0(t)q) .
\end{aligned}
$$

Let $M\geq1$ be a bound of $\|W_0(t)\|$ for $t\in I$. By the mean value inequality ({prf:ref}`thm-mean-value-inequality-normed`(3)) and by
{prf:ref}`lem-rules-for-class-c0k`(1) for the map $D_{(p,y)}f$ and the curve $(p_0,y_0)$, the norm of the right side is at most
$\omega(\|q\|)M\|q\|$ for all $t\in I$, where $\omega(\rho)\to0$ as $\rho\to0$, and where $Q\times E$ has the maximum norm.
{prf:ref}`prop-comparison-with-integral-curves`, applied to the field $f(\cdot,p_0+q,\cdot)$ and the curve $\gamma$, gives

$$
\|y(t,p_0+q)-y_0(t)-W_0(t)q\|\leq C\,\|\xi(p_0+q)-\xi(p_0)-D\xi(p_0)q\|+C\,|I|\,\omega(\|q\|)M\|q\|
$$

for all $t\in I$, where $|I|$ is the length of $I$. The right side divided by $\|q\|$ tends to $0$ as $q\to0$. So $D_py(t,p_0)=W(t,p_0)$.
Since $W$ is continuous, $y$ is of class $C^{0,1}$.
:::

:::{prf:theorem} Smooth dependence on parameters
:label: thm-smooth-dependence-on-parameters

In the situation of {prf:ref}`thm-derivative-with-respect-to-parameters` let $1\leq k\leq\infty$, let $f$ be of class $C^{0,k}$, and let
$\xi$ be of class $C^k$.

1. The map $y\colon J\times P\to E$ is of class $C^{0,k}$.
1. If $J$ is open and $f$ is of class $C^{k-1}$ on $J\times P\times E$, where $\infty-1=\infty$, then $y$ is of class $C^k$ on $J\times P$.
:::

:::{prf:proof}
We may assume that $k$ is finite.

(1) We use induction on $k$, for all $P$, $Q$, $E$, $f$, and $\xi$ at the same time. The case $k=1$ is
{prf:ref}`thm-derivative-with-respect-to-parameters`. Let $k\geq2$, and let the assertion hold for $k-1$. So $y$ is of class $C^{0,k-1}$. By
{prf:ref}`lem-rules-for-class-c0k`(2) and (3) the maps $A(t,p)=D_yf(t,p,y(t,p))$ and $B(t,p)=D_pf(t,p,y(t,p))$ are of class $C^{0,k-1}$, and
so is the map $(t,p,W)\mapsto A(t,p)W+B(t,p)$ on $J\times P\times B(Q,E)$, because the composition of operators is bilinear and bounded. By
{prf:ref}`thm-derivative-with-respect-to-parameters` the map $W=D_py$ solves the differential equation with this right side, which has the
Lipschitz rate $\kappa$, and with the initial value $D\xi$ of class $C^{k-1}$. By the assertion for $k-1$, the map $D_py$ is of class
$C^{0,k-1}$. Hence $y$ is of class $C^{0,k}$.

(2) We show by induction on $j$ that $y$ is of class $C^j$ on $J\times P$ for $1\leq j\leq k$. We have $\partial_ty(t,p)=f(t,p,y(t,p))$.
This map is continuous, and $y$ is of class $C^{0,k}$ by (1), so $y$ is of class $C^1$ by {prf:ref}`lem-rules-for-class-c0k`(5). If $y$ is
of class $C^j$ with $j<k$, then $\partial_ty$ is of class $C^j$, because $f$ is of class $C^{k-1}$ and $j\leq k-1$
({prf:ref}`prop-ck-maps`). So $y$ is of class $C^{j+1}$ by {prf:ref}`lem-rules-for-class-c0k`(5).
:::

(sec-ve-evolution-family)=
## The derivative of the evolution family

The initial value is now the only parameter. The derivative with respect to the initial time follows from the composition rule.

:::{prf:theorem} Variational equation
:label: thm-variational-equation

Let $1\leq k\leq\infty$, and let $v\colon J\times E\to E$ be a field over $J$ of class $C^{0,k}$ with the evolution family $X$.

1. Every map $X(t,s)\colon E\to E$ is bijective and of class $C^k$, and so is its inverse. For every $s\in J$ the map $(t,x)\mapsto X(t,s)x$
   is of class $C^{0,k}$.
1. Let $s\in J$ and $x\in E$. The curve $U(t)=D(X(t,s))(x)$ in $B(E)$ is the only differentiable curve with

   $$
   U'(t)=D_xv(t,X(t,s)x)\,U(t)\quad\text{for all }t\in J\qquad\text{and}\qquad U(s)=\mathrm{id}_E .
   $$

1. The map $(t,s,x)\mapsto D(X(t,s))(x)$ from $J\times J\times E$ to $B(E)$ is continuous, and
   $\frac{\partial}{\partial s}X(t,s)x=-D(X(t,s))(x)\,v(s,x)$ for all $s,t\in J$ and $x\in E$.
1. If $J$ is open and $v$ is of class $C^{k-1}$ on $J\times E$, where $\infty-1=\infty$, then $(t,s,x)\mapsto X(t,s)x$ is of class $C^k$ on
   $J\times J\times E$.
:::

:::{prf:proof}
Items (1) and (2) are {prf:ref}`thm-smooth-dependence-on-parameters`(1) and {prf:ref}`thm-derivative-with-respect-to-parameters` for
$P=Q=E$, $f(t,p,y)=v(t,y)$, and $\xi=\mathrm{id}_E$. The inverse of $X(t,s)$ is $X(s,t)$.

(3) Fix $r\in J$. We have $X(t,s)\circ X(s,r)=X(t,r)$. The chain rule at the point $X(r,s)x$ gives

$$
D(X(t,s))(x)=D(X(t,r))(X(r,s)x)\circ\bigl(D(X(s,r))(X(r,s)x)\bigr)^{-1},
$$

where the last operator is invertible because $X(s,r)$ and its inverse are differentiable. The right side is a continuous function of
$(t,s,x)$ by (1), {prf:ref}`thm-evolution-maps-bi-lipschitz`(2), and {prf:ref}`prop-inversion-differentiable`. For the derivative let
$s,s'\in J$ with $s'\neq s$, and let $z=X(s',s)x-x$. Since $X(t,s)x=X(t,s')(x+z)$, the mean value inequality
({prf:ref}`thm-mean-value-inequality-normed`(3)) gives

$$
\begin{aligned}
\|X(t,s')x-X(t,s)x&+D(X(t,s))(x)z\|\\
&\leq\sup_{0\leq\theta\leq1}\|D(X(t,s'))(x+\theta z)-D(X(t,s))(x)\|\,\|z\| .
\end{aligned}
$$

As $s'\to s$, we have $z\to0$ and $\frac{z}{s'-s}\to v(s,x)$, and the supremum tends to $0$. We divide by $s'-s$ and obtain the formula.

(4) Fix $r\in J$. By {prf:ref}`thm-smooth-dependence-on-parameters`(2) the map $(t,z)\mapsto X(t,r)z$ is of class $C^k$ on $J\times E$. So
the map $h(s,z)=(s,X(s,r)z)$ from $J\times E$ to itself is of class $C^k$. It is bijective, with the inverse $(s,x)\mapsto(s,X(r,s)x)$. Its
derivative at $(s,z)$ is

$$
(\sigma,\zeta)\mapsto\bigl(\sigma,\ \sigma\,v(s,X(s,r)z)+D(X(s,r))(z)\,\zeta\bigr),
$$

and it is invertible, because $D(X(s,r))(z)$ is. By {prf:ref}`cor-diffeomorphisms`(2) the inverse of $h$ is of class $C^k$, and hence
$(s,x)\mapsto X(r,s)x$ is. Therefore $X(t,s)x=X(t,r)X(r,s)x$ is a function of class $C^k$ of $(t,s,x)$.
:::

The equation in (2) is the *variational equation* of $v$ along the integral curve $t\mapsto X(t,s)x$. By
{prf:ref}`thm-linear-time-dependent-equations`(2) its solution $U(t)$ is the propagator, for the times $t$ and $s$, of the operators
$A(t)=D_xv(t,X(t,s)x)$. For $u\in E$ the vector $U(t)u$ is the first approximation to the difference of the integral curves with the values
$x+u$ and $x$ at the time $s$. For $k=1$ the hypothesis on $v$ in (4) is always satisfied, because a field of class $C^{0,1}$ is continuous.
So for an open interval $J$ the point $X(t,s)x$ is a continuously differentiable function of $(t,s,x)$, also if $v$ is not differentiable in
the time.

:::{prf:theorem} Derivative of a flow
:label: thm-derivative-of-a-flow

Let $1\leq k\leq\infty$, and let $v\colon E\to E$ be a Lipschitz vector field of class $C^k$ with the flow $\varphi$.

1. The map $(t,x)\mapsto\varphi_t(x)$ is of class $C^k$ on $\mathbb{R}\times E$.
1. For $x\in E$ and $t\in\mathbb{R}$ we have $\frac{d}{dt}D\varphi_t(x)=Dv(\varphi_t(x))\,D\varphi_t(x)$, and $D\varphi_0(x)=\mathrm{id}_E$.
1. For $x\in E$ and $s,t\in\mathbb{R}$ we have $D\varphi_{s+t}(x)=D\varphi_s(\varphi_t(x))\,D\varphi_t(x)$. In particular $D\varphi_t(x)$ is
   invertible with the inverse $D\varphi_{-t}(\varphi_t(x))$.
1. For $x\in E$ and $t\in\mathbb{R}$ we have $D\varphi_t(x)\,v(x)=v(\varphi_t(x))$.
:::

:::{prf:proof}
The map $(t,x)\mapsto v(x)$ is of class $C^k$ on $\mathbb{R}\times E$, and its evolution family is $X(t,s)=\varphi_{t-s}$
({prf:ref}`prop-suspension-of-a-time-dependent-field`(2)). So (1) and (2) are {prf:ref}`thm-variational-equation`(4) and (2) with $s=0$.
Item (3) is the chain rule for $\varphi_{s+t}=\varphi_s\circ\varphi_t$, and $s=-t$ and the point $\varphi_t(x)$ give the inverse. Item (4)
is {prf:ref}`prop-semiconjugacy-of-lipschitz-flows`(1) for $g=\varphi_t$ and $w=v$, because
$\varphi_t\circ\varphi_s=\varphi_s\circ\varphi_t$ for all $s\in\mathbb{R}$.
:::

Items (3) and (4) hold for every flow on $E$ with differentiable time maps, where $v$ is the generator, if there is one. For (3) this is the
same proof, and for (4) one differentiates $\varphi_t(\varphi_s(x))=\varphi_s(\varphi_t(x))$ at $s=0$.

At a rest point of a field that does not depend on the time the variational equation has a constant coefficient, and its solution is an
exponential.

:::{prf:proposition} Linearisation at a rest point
:label: prop-linearisation-at-a-rest-point

1. Let $v$ be a field over $J$ of class $C^{0,1}$ with the evolution family $X$, and let $x_0\in E$ with $v(t,x_0)=0$ for all $t\in J$. Then
   $X(t,s)x_0=x_0$, and $D(X(t,s))(x_0)$ is the propagator of $A(t)=D_xv(t,x_0)$. In particular, if $v$ does not depend on the time and has
   the flow $\varphi$, then $D\varphi_t(x_0)=\exp(tDv(x_0))$ for all $t\in\mathbb{R}$.
1. Let $E$ have finite dimension, let $J=[a,b]$, let $W\subseteq E$ be an open set, and let $x_0\in W$. Let $v\colon J\times W\to E$ be of
   class $C^{0,1}$ with $v(t,x_0)=0$ for all $t\in J$. Then there are an open neighbourhood $N\subseteq W$ of $x_0$ and maps
   $\psi_t\colon N\to W$ for $t\in J$ such that for every $x\in N$ the curve $t\mapsto\psi_t(x)$ is an integral curve of $v$ on $J$ with
   $\psi_a(x)=x$. The maps $\psi_t$ are of class $C^1$ with $\psi_t(x_0)=x_0$, and $D\psi_t(x_0)=U(t,a)$ for the propagator $U$ of
   $A(t)=D_xv(t,x_0)$.
:::

:::{prf:proof}
(1) The constant curve with the value $x_0$ is an integral curve, so $X(t,s)x_0=x_0$. The rest is {prf:ref}`thm-variational-equation`(2) for
$x=x_0$, and {prf:ref}`thm-linear-time-dependent-equations`(5).

(2) By {prf:ref}`prop-smooth-bump-functions`(2) there is a smooth function $\chi\colon E\to[0,1]$ with a compact support that is contained
in $W$, such that $\chi=1$ on the open ball with the centre $x_0$ and some radius $\rho>0$. Let $\tilde v(t,x)=\chi(x)v(t,x)$ for $x\in W$
and $\tilde v(t,x)=0$ for $x\in E\setminus W$. This map is of class $C^{0,1}$ on $J\times E$, and $D_x\tilde v$ is continuous and vanishes
outside $J\times\operatorname{supp}\chi$, which is compact. So $\|D_x\tilde v\|$ has a bound $K$, and $\tilde v$ is a field over $J$ with
the constant Lipschitz rate $K$. Let $X$ be its evolution family. Since $X(t,a)x_0=x_0$, we have $\|X(t,a)x-x_0\|\leq e^{K(b-a)}\|x-x_0\|$.
Let $N$ be the open ball with the centre $x_0$ and the radius $e^{-K(b-a)}\rho$, and let $\psi_t(x)=X(t,a)x$ for $x\in N$. These points lie
in the open ball of radius $\rho$, which is contained in $W$ and on which $\tilde v=v$. So the curves are integral curves of $v$. Near $x_0$
we have $D_x\tilde v=D_xv$, and the assertions on $\psi_t$ follow from (1) and {prf:ref}`thm-variational-equation`(1) for $\tilde v$.
:::

In (2) the finite dimension of $E$ is used only for the function $\chi$ and for the compactness of its support.

(sec-ve-manifolds)=
## Complete vector fields on manifolds

Vector fields on a smooth manifold, their integral curves, and complete fields are those of [](#sec-vector-fields-integral-curves)
({prf:ref}`def-vector-field-manifold` and {prf:ref}`def-integral-curve-manifold`). There it is shown that the velocities of a smooth action
of the real line, which is defined in the next theorem, form a complete vector field. The converse needs that the integral curves depend
smoothly on the starting point, and this follows from the case of $\mathbb{R}^n$.

:::{prf:theorem} Complete vector fields and smooth flows
:label: thm-complete-fields-and-smooth-flows

Let $M$ be a smooth manifold. A *smooth action* of $\mathbb{R}$ on $M$ is a smooth map $\theta\colon\mathbb{R}\times M\to M$,
$(t,p)\mapsto\theta_t(p)$, with $\theta_0(p)=p$ and $\theta_s(\theta_t(p))=\theta_{s+t}(p)$ for all $s,t\in\mathbb{R}$ and $p\in M$.

Let $X$ be a complete vector field on $M$, and for $p\in M$ let $t\mapsto\theta_t(p)$ be the integral curve $\mathbb{R}\to M$ of $X$ that
starts at $p$. Then $(t,p)\mapsto\theta_t(p)$ is a smooth action of $\mathbb{R}$ on $M$. Every $\theta_t$ is a diffeomorphism of $M$ with
the inverse $\theta_{-t}$, and $d(\theta_t)_pX_p=X_{\theta_t(p)}$ for all $t\in\mathbb{R}$ and $p\in M$. The map that takes $X$ to $\theta$
is a bijection from the set of the complete vector fields on $M$ onto the set of the smooth actions of $\mathbb{R}$ on $M$. Its inverse
takes $\theta$ to the field of the velocities of the curves $t\mapsto\theta_t(p)$ at $t=0$.
:::

:::{prf:proof}
By {prf:ref}`thm-maximal-integral-curves`(3), $\theta_0(p)=p$ and $\theta_t(\theta_s(p))=\theta_{s+t}(p)$. We show that $\theta$ is smooth.

*Small times.* Let $p_0\in M$. We show that $\theta$ is smooth on $(-\varepsilon,\varepsilon)\times N$ for some $\varepsilon>0$ and some
neighbourhood $N$ of $p_0$. Let $\varphi\colon W\to\varphi(W)\subseteq\mathbb{R}^n$ be a chart at $p_0$, let $x_0=\varphi(p_0)$, and let
$X_\varphi\colon W\to\mathbb{R}^n$ be the component of $X$, which is smooth ({prf:ref}`prop-vector-field-components`(2)). There are a smooth
function $\chi$ on $\mathbb{R}^n$ with compact support in $\varphi(W)$ and a number $\rho>0$ such that $\chi=1$ on the open ball
$B(x_0,2\rho)$ ({prf:ref}`prop-smooth-bump-functions`(2)). The map $v=\chi\cdot(X_\varphi\circ\varphi^{-1})$, extended by $0$ to
$\mathbb{R}^n$, is smooth with compact support. So $v$ is bounded by a number $L\geq1$, and it is Lipschitz, because $Dv$ is bounded
({prf:ref}`cor-zero-derivative`(1)). By {prf:ref}`thm-derivative-of-a-flow`(1) its flow $\psi$ is smooth on $\mathbb{R}\times\mathbb{R}^n$.
Let $\varepsilon=\rho/L$, and let $N=\varphi^{-1}(B(x_0,\rho))$. For $x\in B(x_0,\rho)$ and $|t|<\varepsilon$ we have
$\|\psi_t(x)-x\|\leq L|t|<\rho$ by {prf:ref}`prop-estimates-for-lipschitz-flows`(2). So $\psi_t(x)\in B(x_0,2\rho)$, where $v$ is the
component of $X$. For $p\in N$ the curve $t\mapsto\varphi^{-1}(\psi_t(\varphi(p)))$ on $(-\varepsilon,\varepsilon)$ is therefore an integral
curve of $X$ that starts at $p$, and it is equal to $t\mapsto\theta_t(p)$ by {prf:ref}`thm-maximal-integral-curves`(2). So $\theta$ is
smooth on $(-\varepsilon,\varepsilon)\times N$.

*All times.* Let $t_0\in\mathbb{R}$ and $p_0\in M$. The set $C=\{\theta_t(p_0):|t|\leq|t_0|\}$ is compact. It is covered by finitely many
open sets as found in the first step. Hence there are $\varepsilon>0$ and an open set $V\supseteq C$ such that $\theta$ is smooth on
$(-\varepsilon,\varepsilon)\times V$. Let $m\geq1$ be an integer with $|t_0|/m<\varepsilon$, and let $h=t_0/m$. We claim that for
$0\leq j\leq m$ the map $\theta_{jh}$ is smooth on a neighbourhood of $p_0$. For $j=0$ this is clear. If it holds for $j<m$, then
$\theta_{jh}(p_0)\in C$, so $\theta_{jh}$ maps a neighbourhood of $p_0$ into $V$, and $\theta_{(j+1)h}=\theta_h\circ\theta_{jh}$ is smooth
on it. So $\theta_{t_0}$ is smooth near $p_0$ and maps a neighbourhood $N'$ of $p_0$ into $V$. For $|t-t_0|<\varepsilon$ and $p\in N'$ we
have $\theta_t(p)=\theta_{t-t_0}(\theta_{t_0}(p))$, and this is a smooth function of $(t,p)$ near $(t_0,p_0)$.

So $\theta$ is a smooth action, and $\theta_{-t}$ is the inverse of $\theta_t$. The curve
$s\mapsto\theta_t(\theta_s(p))=\theta_s(\theta_t(p))$ has at $s=0$ the velocity $d(\theta_t)_pX_p$, and also $X_{\theta_t(p)}$. By
{prf:ref}`prop-smooth-global-flows` every smooth action comes in this way from the complete vector field of its velocities at $t=0$. For the
action $\theta$ of $X$ this field is $X$. So the two maps are inverse to each other.
:::

A smooth action of $\mathbb{R}$ is a flow in the sense of {prf:ref}`def-topological-flow`. On a compact manifold every vector field is
complete ({prf:ref}`cor-complete-vector-fields`(2)), so the smooth actions of $\mathbb{R}$ correspond to all vector fields. Flows on
manifolds that are only continuously differentiable are treated in {prf:ref}`def-continuously-differentiable-flow` and
{prf:ref}`prop-derivatives-of-the-time-maps`.

:::{prf:example} Linear fields, fields on the line, and a field with a corner
:label: ex-variational-equation

1. Let $A\in B(E)$ and $v(x)=Ax$. The time maps are the operators $\exp(tA)$ ({prf:ref}`ex-flows-of-lipschitz-fields`(1)), so
   $D\varphi_t(x)=\exp(tA)$ for every $x\in E$.
1. Let $v$ be a Lipschitz function of class $C^1$ on $\mathbb{R}$ with the flow $\varphi$, and let $x\in\mathbb{R}$. Then
   $\varphi_t'(x)=\exp\int_0^tv'(\varphi_s(x))\,ds$ by the variational equation. If $v(x)\neq0$, then also
   $\varphi_t'(x)=v(\varphi_t(x))/v(x)$ by {prf:ref}`thm-derivative-of-a-flow`(4).
1. The field $v(x)=|x|$ on $\mathbb{R}$ is Lipschitz, but its flow is not differentiable at the points $(t,0)$ with $t\neq0$, by
   {prf:ref}`ex-flows-of-lipschitz-fields`(2). So the hypothesis that $v$ is of class $C^1$ cannot be omitted in
   {prf:ref}`thm-derivative-of-a-flow`(1).
:::

% history

In a memoir of 1890 on the problem of three bodies Poincaré considers beside a periodic solution $\varphi(t)$ of a system
$\frac{dx_i}{dt}=X_i$ in $n$ unknown functions a solution $\varphi(t)+\xi$, neglects the squares of the $\xi_i$, and calls the resulting
linear equations for $\xi$ the *équations aux variations* (§10, p. 97 of {cite}`Poincare1890TroisCorps`). The first volume of the book on
celestial mechanics, of 1892, forms them for an arbitrary solution (no. 53, pp. 162–163 of {cite}`Poincare1892`). If the solutions depend on
constants, then the derivatives with respect to these constants solve the variational equations (no. 54, p. 163 of {cite}`Poincare1892`).
This is {prf:ref}`thm-derivative-of-a-flow`(2), if it is known that the derivatives exist.

Two works of 1896 prove this without the assumption that the given functions are analytic, for one equation $y'=f(x,y)$. Picard assumes that
$f$ is continuous and has partial derivatives of the first two orders with respect to $y$, and shows that the solution has continuous
partial derivatives of the first order with respect to the initial values $x_0$ and $y_0$ (Section 7, pp. 363–366 of {cite}`Picard1896`).
Bendixson assumes only that $f$ and $\partial f/\partial y$ are continuous. The derivative of the solution with respect to $y_0$ is the
exponential of the integral of $\partial f/\partial y$ along the solution, and the derivative with respect to $x_0$ is the product of this
exponential and $-f(x_0,y_0)$ (pp. 221 and 225 of {cite}`Bendixson1896`). These are the formulas of {prf:ref}`thm-variational-equation`(2)
and (3) in dimension one. In a note of 1900 Hadamard gives a short proof for systems, from a course of 1897–98, if the first derivatives of
the given functions satisfy the conditions of the existence theorem. The difference quotients of the solutions satisfy a differential
equation that depends continuously on the increment, also where the increment is $0$, and there it is the linear system (pp. 64–66 of
{cite}`Hadamard1900`). In 1919 Gronwall proved for systems whose right sides have continuous partial derivatives with respect to the unknown
functions and to a parameter that the solutions are differentiable with respect to the parameter and to the initial values, if it is known
that they exist and are unique in the region considered. The proof uses the inequality that is now called Grönwall's inequality (pp. 292–296
of {cite}`Gronwall1919`).

For fields of class $C^p$ on open subsets of Banach spaces, with $p\geq1$, Lang proves that the local flow is of class $C^p$ and that its
derivative solves the linearised equation, by an induction that uses linear equations with parameters (Proposition 1.9, p. 76, and Theorem
1.11, pp. 78–80 of {cite}`Lang1999`), and treats parameters as additional coordinates of the initial value (p. 72 of {cite}`Lang1999`). In
the book of Lee it is proved that a smooth vector field on a smooth manifold has a unique maximal smooth flow, whose domain is an open
subset of $\mathbb{R}\times M$ (Theorem 9.12, pp. 212–214 of {cite}`Lee2013`). For a complete vector field the domain is
$\mathbb{R}\times M$, and this is the first part of {prf:ref}`thm-complete-fields-and-smooth-flows`.

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). Propagators and the formula of the variation of
constants are in `Propagator.lean` and `VariationOfConstants.lean` in the directory `TauCeti/Analysis/ODE`, for coefficients that are
integrable on a compact interval. The variational equation for fields that are Lipschitz with a constant is in `VariationalEquation.lean` in
the same directory. For flows and for time-dependent fields on the real line it is in `Variational.lean` in the directory
`TauCeti/Dynamics/Flow`, and the smoothness of the flow is in `OfLipschitz.lean` and `Variational.lean` there. The classes $C^{0,k}$ are not
defined in these files. They treat the first derivative of the solutions for fields that are only continuous in the time, and derivatives of
higher order for fields that are differentiable in the time and the space variable together. A parameter is treated there as a further
coordinate of the space (`TimeDependent.lean`). The flow of a complete field on a manifold is in
`TauCeti/Geometry/Manifold/IntegralCurve/GlobalFlow.lean`, and that it corresponds to its generator is in `Generator/GlobalFlow.lean` in the
directory `TauCeti/Dynamics/Flow`.
