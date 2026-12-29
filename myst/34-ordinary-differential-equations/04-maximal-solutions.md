(sec-maximal-solutions)=
# Maximal solutions of ordinary differential equations

A maximal solution of an ordinary differential equation $x'=f(t,x)$ is a solution that cannot be extended to a larger interval of times.
If $f$ is continuous and locally Lipschitz in $x$, every initial value has exactly one. The solution of $x'=x^2$ with $x(0)=1$ is
$x(t)=1/(1-t)$, and it is maximal on $(-\infty,1)$.

This example shows that a solution can cease to exist after a finite time although the right-hand side is a polynomial. In general a
solution that ends at a finite time leaves every compact subset of the domain of $f$. So bounds for the solutions give solutions that
exist for all times, and such bounds follow from a comparison with scalar equations.

This page contains the following statements.

- {prf:ref}`def-maximal-solution-ode`: solutions, maximal solutions, and fields that are locally Lipschitz in the state.
- {prf:ref}`prop-rules-for-solutions-ode`: the integral equation, and reductions to equations of order one and to autonomous equations.
- {prf:ref}`lem-uniform-local-solutions`: solutions that start in a compact set exist for a common time.
- {prf:ref}`thm-uniqueness-locally-lipschitz-ode` and {prf:ref}`thm-maximal-solution-ode`: uniqueness, and the maximal solution.
- {prf:ref}`thm-solutions-leave-compact-sets` and {prf:ref}`cor-bounded-solutions-ode`: the behaviour of a solution at the end of its
  interval.
- {prf:ref}`prop-autonomous-solutions-ode`: the solutions of an autonomous equation are constant, periodic, or injective.
- {prf:ref}`thm-comparison-principle-ode` and {prf:ref}`thm-bounds-by-a-scalar-equation`: comparison of functions and of solutions with
  the solutions of a scalar equation.
- {prf:ref}`cor-global-solutions-ode`: conditions for solutions that exist for all times.
- {prf:ref}`ex-blow-up-ode` and {prf:ref}`ex-bounded-solution-without-continuation`: solutions that end after a finite time.

**Conventions.** On this page $E$ is a Banach space over $\mathbb{R}$, for example $\mathbb{R}^n$ with any norm,
$D\subseteq\mathbb{R}\times E$ is an open set, and $f\colon D\to E$ is continuous. An *interval* is a connected subset of $\mathbb{R}$
with more than one point. The derivative of a curve on an interval $J$ is the derivative within $J$ ({prf:ref}`def-integral-curve`), that
is, the one-sided derivative at an end point that belongs to $J$. The integral of a continuous curve is the one of
{prf:ref}`lem-continuous-curves`. The closed ball of radius $r$ about $x$ is denoted by $\overline{B}(x,r)$. The smooth vector fields on
manifolds are treated on [](#sec-vector-fields-integral-curves).

## Existence and uniqueness of maximal solutions

:::{prf:definition} Solution, maximal solution
:label: def-maximal-solution-ode

1. A *solution* of the equation $x'=f(t,x)$ is a differentiable map $x\colon J\to E$ on an interval $J$ such that $(t,x(t))\in D$ and
   $x'(t)=f(t,x(t))$ for all $t\in J$. It is a solution of the *initial value problem*

   $$
   x'=f(t,x),\qquad x(s)=x_0
   $$

   for a point $(s,x_0)\in D$ if moreover $s\in J$ and $x(s)=x_0$.
1. A solution $x\colon J\to E$ is an *extension* of the solution $y\colon J'\to E$ if $J'\subseteq J$ and $x(t)=y(t)$ for all $t\in J'$. A
   solution is *maximal* if it has no extension to an interval different from its own.
1. The field $f$ is *locally Lipschitz in the state* if every point of $D$ has a neighbourhood $V\subseteq D$ and a number $K\ge0$ with
   $\|f(t,x)-f(t,y)\|\le K\|x-y\|$ for all $(t,x),(t,y)\in V$.
:::

The field $f$ is locally Lipschitz in the state if the partial derivative $D_xf$ with respect to $x\in E$ exists on $D$ and is continuous.
Indeed, every point of $D$ has a neighbourhood $V=I\times B$ with an interval $I$ and a ball $B$ on which $\|D_xf\|$ is bounded by a
number $K$, and {prf:ref}`thm-mean-value-inequality-normed`(3) applies to the segments in $B$. No condition on $f$ as a function of $t$ is
needed besides the continuity: the field $f(t,x)=\sqrt{|t|}$ is locally Lipschitz in the state.

:::{prf:proposition} Integral equation and reductions
:label: prop-rules-for-solutions-ode

Let $J$ be an interval and $x\colon J\to E$ a map.

1. Let $s\in J$ and $(s,x_0)\in D$. The map $x$ is a solution of $x'=f(t,x)$ with $x(s)=x_0$ if and only if it is continuous, its graph is
   contained in $D$, and $x(t)=x_0+\int_s^tf(r,x(r))\,dr$ for all $t\in J$. In particular every solution is continuously differentiable.
1. Let $J=J_1\cup J_2$ with intervals $J_1$ and $J_2$ that have exactly the point $c$ in common. If the restrictions of $x$ to $J_1$ and
   to $J_2$ are solutions of $x'=f(t,x)$, then $x$ is a solution.
1. The map $x$ is a solution of $x'=f(t,x)$ if and only if $t\mapsto x(-t)$ is a solution of $y'=-f(-t,y)$ on $-J$.
1. Let $m\ge1$, let $D\subseteq\mathbb{R}\times E^m$ be open, and let $g\colon D\to E$ be continuous. Let $x$ be differentiable $m$ times
   on $J$. Then

   $$
   x^{(m)}(t)=g\bigl(t,x(t),x'(t),\dots,x^{(m-1)}(t)\bigr)\quad\text{for all }t\in J
   $$

   if and only if the map $z=(x,x',\dots,x^{(m-1)})$ is a solution of the equation $z'=(z_2,\dots,z_m,g(t,z))$ in $E^m$. Every solution of
   this equation has this form. Its right-hand side is locally Lipschitz in the state if $g$ is.
1. The map $x$ is a solution of $x'=f(t,x)$ if and only if $t\mapsto(t,x(t))$ is a solution of the autonomous equation
   $(\tau,x)'=(1,f(\tau,x))$ in the open set $D$ of the Banach space $\mathbb{R}\times E$.
:::

:::{prf:proof}
(1) A solution $x$ is differentiable and so continuous. Hence $r\mapsto f(r,x(r))$ is continuous, and $y(t)=x_0+\int_s^tf(r,x(r))\,dr$ has
the derivative $f(t,x(t))$ by {prf:ref}`lem-continuous-curves`(2), applied on compact subintervals. So $x-y$ is continuous on $J$ and has
the derivative $0$ in the interior of $J$. It is constant there by {prf:ref}`cor-zero-derivative`(2), so on $J$ by continuity, and
$x(s)=y(s)$. Conversely, the formula gives $x(s)=x_0$ and, by the same lemma, $x'(t)=f(t,x(t))$. The derivative is continuous.

(2) At the points of $J$ different from $c$ there is nothing to show. The left and the right derivative of $x$ at $c$ are both equal to
$f(c,x(c))$, so $x$ is differentiable at $c$ with this derivative.

(3) The derivative of $y(t)=x(-t)$ is $-x'(-t)$, and $(-t,y(t))$ is the point $(-t,x(-t))$ of the graph of $x$.

(4) The equation for $z$ says that $z_i'=z_{i+1}$ for $1\le i<m$ and $z_m'=g(t,z)$. The first $m-1$ equations mean that $z_i=z_1^{(i-1)}$
for $i\le m$, and then the last one is the equation of order $m$ for $x=z_1$. The components $z\mapsto z_i$ are linear and bounded, so the
last claim holds.

(5) The first component of $t\mapsto(t,x(t))$ has the derivative $1$, and the second component satisfies $x'(t)=f(t,x(t))$ if and only if
$x$ is a solution.
:::

The autonomous equation in (5) is locally Lipschitz if $f$ is locally Lipschitz in both variables together. This is a stronger condition
than the one of {prf:ref}`def-maximal-solution-ode`(3).

:::{prf:lemma} Solutions that start in a compact set
:label: lem-uniform-local-solutions

Let $f\colon D\to E$ be continuous and locally Lipschitz in the state, and let $C\subseteq D$ be compact. There are numbers
$\varepsilon,r>0$ and $K,L\ge0$ such that the following holds for all $(s,x_0)\in C$.

1. The set $Z=[s-\varepsilon,s+\varepsilon]\times\overline{B}(x_0,2r)$ is contained in $D$. We have $\|f(t,x)\|\le L$ and
   $\|f(t,x)-f(t,y)\|\le K\|x-y\|$ for all $(t,x),(t,y)\in Z$.
1. If $x$ and $y$ are solutions of $x'=f(t,x)$ on an interval $J$ with $s\in J\subseteq[s-\varepsilon,s+\varepsilon]$, and if their values
   lie in $\overline{B}(x_0,2r)$, then $\|x(t)-y(t)\|\le e^{K|t-s|}\|x(s)-y(s)\|$ for all $t\in J$.
1. For every $y\in\overline{B}(x_0,r)$ there is exactly one solution $x$ on $[s-\varepsilon,s+\varepsilon]$ with $x(s)=y$ and values in
   $\overline{B}(x_0,2r)$.
:::

:::{prf:proof}
(1) Every point $p=(s_0,p_0)$ of $D$ has numbers $\rho>0$ and $K_p,L_p\ge0$ such that
$Z_p=[s_0-2\rho,s_0+2\rho]\times\overline{B}(p_0,3\rho)$ is contained in $D$, and $\|f\|\le L_p$ and $\|f(t,x)-f(t,y)\|\le K_p\|x-y\|$
hold on $Z_p$. Finitely many of the open sets $(s_0-\rho,s_0+\rho)\times B(p_0,\rho)$ cover the compact set $C$. Let $r$ be the least of
the numbers $\rho$ that belong to them, let $K$ and $L$ be the greatest of the numbers $K_p$ and $L_p$, and let
$\varepsilon=r/(L+1)\le r$. If $(s,x_0)\in C$ lies in the set that belongs to $p$, then
$[s-\varepsilon,s+\varepsilon]\subseteq[s_0-2\rho,s_0+2\rho]$ and $\overline{B}(x_0,2r)\subseteq\overline{B}(p_0,3\rho)$. So
$Z\subseteq Z_p$. If $C$ is empty, there is nothing to show.

(2) Let $u=x-y$. For $t\in J$ we have $\|u'(t)\|=\|f(t,x(t))-f(t,y(t))\|\le K\|u(t)\|$. For $t\ge s$ {prf:ref}`thm-gronwall` on the
interval $[s,t]$, with $\delta=\|u(s)\|$ and the additive constant $0$, gives $\|u(t)\|\le e^{K(t-s)}\|u(s)\|$. For $t\le s$ the same
argument applies to $u(-t)$, whose derivative has the norm $\|u'(-t)\|$.

(3) The uniqueness is (2). For the existence extend $f$ to $\mathbb{R}\times E$ by the value $0$ outside $D$. The conditions of
{prf:ref}`thm-picard-lindelof` on $[s-\varepsilon,s+\varepsilon]$ hold with the centre $x_0$, the radii $a=2r$ and $r$, and the constants
$L$ and $K$, because $L\varepsilon\le r=a-r$. The theorem gives a differentiable map $x\colon[s-\varepsilon,s+\varepsilon]\to E$ with
$x(s)=y$ and $x'(t)=f(t,x(t))$ for the extended map $f$. We show that $\|x(t)-x_0\|<2r$ for all $t$. Then $x$ is a solution in the sense
of {prf:ref}`def-maximal-solution-ode`. Suppose that $\|x(t)-x_0\|\ge2r$ for some $t>s$, and let $t_1$ be the least such $t$. On $[s,t_1]$
the point $(t,x(t))$ lies in $Z$, so $\|x'(t)\|\le L$, and

$$
\|x(t_1)-x_0\|\le\|y-x_0\|+\Bigl\|\int_s^{t_1}x'(t)\,dt\Bigr\|\le r+L\varepsilon<2r,
$$

which is a contradiction. The case $t<s$ is the same.
:::

:::{prf:theorem} Uniqueness for locally Lipschitz fields
:label: thm-uniqueness-locally-lipschitz-ode

Let $f\colon D\to E$ be continuous and locally Lipschitz in the state. If two solutions $x\colon J_1\to E$ and $y\colon J_2\to E$ of
$x'=f(t,x)$ agree at one point of $J_1\cap J_2$, then they agree on $J_1\cap J_2$.
:::

:::{prf:proof}
Let $J=J_1\cap J_2$, and let $A$ be the set of the $t\in J$ with $x(t)=y(t)$. It is not empty, and it is closed in $J$, because $x$ and
$y$ are continuous. Let $c\in A$. Apply {prf:ref}`lem-uniform-local-solutions` to the compact set $\{(c,x(c))\}$. For all $t\in J$
sufficiently close to $c$ we have $|t-c|\le\varepsilon$, and $x(t)$ and $y(t)$ lie in $\overline{B}(x(c),2r)$. So $x(t)=y(t)$ for these
$t$ by part (2) of the lemma. This shows that $A$ is open in $J$. Since $J$ is connected ({prf:ref}`thm-connected-subsets-line`), $A=J$.
:::

Without the Lipschitz condition the theorem fails. For $E=\mathbb{R}$ and $f(t,x)=2\sqrt{|x|}$ the maps $x(t)=0$ and $x(t)=t|t|$ on
$\mathbb{R}$ are two solutions with the value $0$ at $0$.

:::{prf:theorem} The maximal solution
:label: thm-maximal-solution-ode

Let $f\colon D\to E$ be continuous and locally Lipschitz in the state, and let $(s,x_0)\in D$. The initial value problem $x'=f(t,x)$,
$x(s)=x_0$ has exactly one maximal solution $x\colon J(s,x_0)\to E$. Its interval $J(s,x_0)$ is open, and every solution of the initial
value problem is a restriction of $x$. For every $t\in J(s,x_0)$ the maximal solution of the initial value problem with the initial point
$(t,x(t))$ is the same map $x$.
:::

:::{prf:proof}
Let $J$ be the union of the intervals of all solutions of the initial value problem. By {prf:ref}`lem-uniform-local-solutions` for the set
$\{(s,x_0)\}$ there is at least one solution, and $s$ is an interior point of its interval. All these intervals contain $s$, so $J$ is an
interval. By {prf:ref}`thm-uniqueness-locally-lipschitz-ode` two solutions of the problem agree where both are defined. So there is
exactly one map $x\colon J\to E$ that extends all of them.

Let $t\in J$. There is a solution $y\colon J'\to E$ of the problem with $t\in J'$. Suppose that $t$ is an end point of $J'$, for example
the right one. By {prf:ref}`lem-uniform-local-solutions` there is a solution on an interval $[t,t+\varepsilon]$ that has the value $y(t)$
at $t$. Together with $y$ it forms a solution on $J'\cup[t,t+\varepsilon]$ by {prf:ref}`prop-rules-for-solutions-ode`(2). So we can choose
$y$ such that $t$ is an interior point of $J'$. Since $x=y$ on $J'$, it follows that $t$ is an interior point of $J$ and that
$x'(t)=f(t,x(t))$.

Hence $J$ is open, and $x$ is a solution that extends all solutions of the initial value problem. An extension of $x$ is itself such a
solution, so $x$ is maximal, and it is the only maximal solution. For $t\in J$ let $\tilde x$ be the maximal solution with the initial
point $(t,x(t))$. Then $\tilde x$ extends $x$. So it is a solution with $\tilde x(s)=x_0$, and $x$ extends $\tilde x$.
:::

## The end of the interval

:::{prf:theorem} Solutions leave the compact sets
:label: thm-solutions-leave-compact-sets

Let $f\colon D\to E$ be continuous and locally Lipschitz in the state, let $x\colon(\alpha,\beta)\to E$ be a maximal solution of
$x'=f(t,x)$, and let $C\subseteq D$ be compact.

1. There is $\varepsilon>0$, which depends only on $f$ and $C$, such that $(t,x(t))\notin C$ for all $t\in(\alpha,\beta)$ with
   $t\ge\beta-\varepsilon$ or $t\le\alpha+\varepsilon$.
1. Let $\beta<\infty$. If $y\in E$ is a limit of the points $x(t_n)$ for a sequence $t_n\to\beta$ in $(\alpha,\beta)$, then
   $(\beta,y)\notin D$.
1. If $(t,x(t))\in C$ for all $t\in(\alpha,\beta)$ with $t\ge s$, for some $s\in(\alpha,\beta)$, then $\beta=\infty$.
:::

:::{prf:proof}
(1) Let $\varepsilon$ be the number of {prf:ref}`lem-uniform-local-solutions` for $C$. If $t\in(\alpha,\beta)$ and $(t,x(t))\in C$, there
is a solution on $[t-\varepsilon,t+\varepsilon]$ with the value $x(t)$ at $t$. By {prf:ref}`thm-maximal-solution-ode` it is a restriction
of $x$. Since $(\alpha,\beta)$ is open, $\alpha<t-\varepsilon$ and $t+\varepsilon<\beta$.

(2) If $(\beta,y)\in D$, the set that consists of $(\beta,y)$ and of the points $(t_n,x(t_n))$ is a compact subset of $D$. This
contradicts (1), because $t_n\ge\beta-\varepsilon$ for large $n$.

(3) If $\beta<\infty$, then (1) gives points $t\ge s$ with $(t,x(t))\notin C$.
:::

In a space $E$ of finite dimension the closed bounded sets are compact. If $D=\mathbb{R}\times E$ and $\beta<\infty$, the theorem then
says that $\|x(t)\|\to\infty$ as $t\to\beta$. In a space of infinite dimension this holds under a condition on $f$.

:::{prf:corollary} Bounded solutions
:label: cor-bounded-solutions-ode

Let $f\colon D\to E$ be continuous and locally Lipschitz in the state, and let $x\colon(\alpha,\beta)\to E$ be a maximal solution of
$x'=f(t,x)$ with $\beta<\infty$.

1. If $t\mapsto f(t,x(t))$ is bounded on $[s,\beta)$ for some $s\in(\alpha,\beta)$, then the limit $y=\lim_{t\to\beta}x(t)$ exists, and
   $(\beta,y)\notin D$.
1. Let $D=I\times E$ with an open interval $I$ such that $\beta\in I$. Suppose that $f$ is bounded on $I'\times B$ for every compact
   interval $I'\subseteq I$ and every bounded set $B\subseteq E$. This is always the case if $E$ has finite dimension. Then
   $\|x(t)\|\to\infty$ as $t\to\beta$.

The same holds for $\alpha>-\infty$ and $t\to\alpha$.
:::

:::{prf:proof}
The last claim follows from the others by {prf:ref}`prop-rules-for-solutions-ode`(3).

(1) If $M$ is a bound, then $\|x(t)-x(t')\|=\|\int_{t'}^tf(r,x(r))\,dr\|\le M|t-t'|$ for $t,t'\in[s,\beta)$ by
{prf:ref}`prop-rules-for-solutions-ode`(1). So $x(t_n)$ is a Cauchy sequence for every sequence $t_n\to\beta$. Since $E$ is complete, the
limit exists. By {prf:ref}`thm-solutions-leave-compact-sets`(2) the point $(\beta,y)$ does not lie in $D$.

(2) If $E$ has finite dimension, the closure of $B$ is compact by {prf:ref}`thm-finite-dimensional-norms` and {prf:ref}`thm-heine-borel`,
and the continuous function $\|f\|$ is bounded on the compact set $I'\times\overline{B}$ ({prf:ref}`thm-extreme-values`).

Suppose that $\|x(t)\|$ does not tend to $\infty$. Then there are $R>0$ and a sequence $t_n\to\beta$ with $\|x(t_n)\|\le R$. Choose
$s\in(\alpha,\beta)$, and let $M$ be a bound of $\|f\|$ on $[s,\beta]\times\overline{B}(0,R+1)$. Choose $n$ with $t_n\ge s$ and
$M(\beta-t_n)<1$. We have $\|x(t)\|<R+1$ for all $t\in[t_n,\beta)$. Otherwise there is a least $t\ge t_n$ with $\|x(t)\|=R+1$, and then
$1\le\|x(t)-x(t_n)\|\le M(t-t_n)<1$, a contradiction. So $f(t,x(t))$ is bounded by $M$ for $t\in[t_n,\beta)$, and (1) says that
$(\beta,y)\notin D$ for some $y\in E$. But $D=I\times E$ contains $(\beta,y)$.
:::

:::{prf:proposition} Solutions of autonomous equations
:label: prop-autonomous-solutions-ode

Let $O\subseteq E$ be open, let $f\colon O\to E$ be locally Lipschitz, that is, every point of $O$ has a neighbourhood on which $f$ is
Lipschitz, and consider the equation $x'=f(x)$, in the set $D=\mathbb{R}\times O$.

1. If $x\colon J\to O$ is a maximal solution and $c\in\mathbb{R}$, then $t\mapsto x(t+c)$ is a maximal solution on $J-c$.
1. If two maximal solutions $x\colon J\to O$ and $y\colon J'\to O$ have a value $x(a)=y(b)$ in common, then $J'=J-(a-b)$ and
   $y(t)=x(t+a-b)$ for all $t\in J'$.
1. Let $x\colon J\to O$ be a maximal solution. Either $x$ is injective, or $J=\mathbb{R}$ and $x$ is constant, or $J=\mathbb{R}$ and there
   is $p>0$ such that $x(t)=x(t')$ holds if and only if $t-t'\in p\mathbb{Z}$. The solution is constant if and only if $f$ vanishes at one
   of its values.
:::

:::{prf:proof}
(1) The map $y(t)=x(t+c)$ satisfies $y'(t)=f(y(t))$ on $J-c$. If $z$ is an extension of $y$, then $t\mapsto z(t-c)$ is an extension of
$x$, so it is $x$.

(2) By (1) the map $z(t)=x(t+a-b)$ is a maximal solution with $z(b)=x(a)=y(b)$. So $z=y$ by {prf:ref}`thm-maximal-solution-ode`.

(3) Suppose that $x$ is not injective, and let $x(a)=x(b)$ with $a>b$. By (2) for $y=x$ we have $J=J-(a-b)$, and so $J=\mathbb{R}$. Let
$P$ be the set of all $q\in\mathbb{R}$ with $x(t+q)=x(t)$ for all $t\in\mathbb{R}$. It is a subgroup of $\mathbb{R}$, it is closed because
$x$ is continuous, and by (2) it contains $t-t'$ whenever $x(t)=x(t')$. By {prf:ref}`thm-archimedean-subgroups`(1) the group $P$ is dense
or cyclic. In the first case $P=\mathbb{R}$, and $x$ is constant. In the second case $P=p\mathbb{Z}$ with $p>0$, because $a-b\in P$. If
$x$ is constant, then $f(x(t))=x'(t)=0$. Conversely, if $f(x(a))=0$, then the constant map with the value $x(a)$ is a maximal solution,
and it is equal to $x$ by {prf:ref}`thm-maximal-solution-ode`.
:::

## Comparison with scalar equations

:::{prf:theorem} Comparison principle
:label: thm-comparison-principle-ode

Let $G\subseteq\mathbb{R}\times\mathbb{R}$ be open, and let $g\colon G\to\mathbb{R}$ be continuous and locally Lipschitz in the state. Let
$a<b$, and let $u,v\colon[a,b]\to\mathbb{R}$ be continuous functions whose graphs are contained in $G$. Suppose that

$$
\limsup_{h\downarrow0}\frac{u(t+h)-u(t)}h\le g(t,u(t)),\quad\liminf_{h\downarrow0}\frac{v(t+h)-v(t)}h\ge g(t,v(t))
$$

for all $t\in[a,b)$. If $u(a)\le v(a)$, then $u(t)\le v(t)$ for all $t\in[a,b]$. If $u(a)<v(a)$, then $u(t)<v(t)$ for all $t\in[a,b]$.
:::

:::{prf:proof}
Suppose that $u(t_1)>v(t_1)$ for some $t_1$ and that $u(a)\le v(a)$. Let $t_0$ be the greatest number in $[a,t_1]$ with
$u(t_0)\le v(t_0)$. Then $u(t_0)=v(t_0)$, and $w=u-v$ is positive on $(t_0,t_1]$. The point $(t_0,u(t_0))$ has a neighbourhood $V$ on
which $|g(t,y)-g(t,z)|\le K|y-z|$. We can replace $t_1$ by a smaller number, so that $(t,u(t))$ and $(t,v(t))$ lie in $V$ for
$t\in[t_0,t_1]$. For $t\in[t_0,t_1)$ the upper limit of the quotients $(w(t+h)-w(t))/h$ is at most $g(t,u(t))-g(t,v(t))\le Kw(t)$.
{prf:ref}`lem-gronwall-scalar` with $\delta=0$ and the additive constant $0$ gives $w(t)\le0$ for $t\in[t_0,t_1]$, a contradiction. This
is the first claim.

Let $u(a)<v(a)$, and suppose that $u(t_1)=v(t_1)$ for some $t_1$. Let $t_1$ be the least such number. Then $w=v-u$ is positive on
$[a,t_1)$ and $w(t_1)=0$. Let $V$ and $K$ be as before, for the point $(t_1,u(t_1))$, and choose $t_0\in[a,t_1)$ such that $(t,u(t))$ and
$(t,v(t))$ lie in $V$ for $t\in[t_0,t_1]$. For $t\in[t_0,t_1)$ the upper limit of the quotients of $-w=u-v$ at $t$ is at most
$g(t,u(t))-g(t,v(t))\le Kw(t)=-K(-w(t))$. {prf:ref}`lem-gronwall-scalar` with $-K$ in the place of $K$ gives
$-w(t_1)\le-w(t_0)e^{-K(t_1-t_0)}<0$, a contradiction. With the first claim it follows that $u<v$ on $[a,b]$.
:::

:::{prf:theorem} Bounds by a scalar equation
:label: thm-bounds-by-a-scalar-equation

Let $I$ be an open interval, and let $f\colon I\times E\to E$ and $h\colon I\times[0,\infty)\to[0,\infty)$ be continuous and locally
Lipschitz in the state, with

$$
\|f(t,x)\|\le h(t,\|x\|)\qquad\text{for all }t\in I\text{ and }x\in E .
$$

Let $s\in I$ and $x_0\in E$. Let $s<b\le\sup I$, and let $\rho\colon[s,b)\to[0,\infty)$ be a solution of $\rho'=h(t,\rho)$ with
$\rho(s)\ge\|x_0\|$. Then the maximal solution $x$ of $x'=f(t,x)$ with $x(s)=x_0$ is defined on $[s,b)$, and $\|x(t)\|\le\rho(t)$ for all
$t\in[s,b)$.
:::

:::{prf:proof}
Let $g(t,y)=h(t,|y|)$ for $t\in I$ and $y\in\mathbb{R}$. This is a continuous function that is locally Lipschitz in the state, because
$\bigl||y|-|z|\bigr|\le|y-z|$. Let $\beta$ be the right end point of the interval of $x$, and let $t\in[s,\min\{b,\beta\})$. The function
$u=\|x\|$ satisfies

$$
\frac{u(t+\eta)-u(t)}\eta\le\Bigl\|\frac{x(t+\eta)-x(t)}\eta\Bigr\|\to\|f(t,x(t))\|\le g(t,u(t))\qquad(\eta\downarrow0).
$$

By {prf:ref}`thm-comparison-principle-ode`, applied on compact subintervals, $\|x(t)\|\le\rho(t)$ for all $t\in[s,\min\{b,\beta\})$.

Suppose that $\beta<b$. Then $\beta\in I$. The continuous function $\rho$ is bounded on $[s,\beta]$ by a number $R$, and $h$ is bounded on
the compact set $[s,\beta]\times[0,R]$. So $f(t,x(t))$ is bounded for $t\in[s,\beta)$. By {prf:ref}`cor-bounded-solutions-ode`(1) there is
$y\in E$ with $(\beta,y)\notin I\times E$, a contradiction. So $\beta\ge b$.
:::

For times before $s$ the theorem can be applied to the equation $y'=-f(-t,y)$ of {prf:ref}`prop-rules-for-solutions-ode`(3).

:::{prf:corollary} Solutions that exist for all times
:label: cor-global-solutions-ode

Let $I$ be an open interval, and let $f\colon I\times E\to E$ be continuous and locally Lipschitz in the state. Let $s\in I$ and
$x_0\in E$, and let $x$ be the maximal solution of $x'=f(t,x)$ with $x(s)=x_0$.

1. Let $a,b\colon I\to[0,\infty)$ be continuous functions such that $\|f(t,x)\|\le a(t)+b(t)\|x\|$ for all $t\in I$ and $x\in E$. Then $x$
   is defined on $I$, and with $B(t)=\int_s^tb(r)\,dr$ we have

   $$
   \|x(t)\|\le e^{B(t)}\|x_0\|+\int_s^te^{B(t)-B(r)}a(r)\,dr\qquad\text{for all }t\in I\text{ with }t\ge s .
   $$

1. In particular $x$ is defined on $I$ if there is a continuous function $K\colon I\to[0,\infty)$ such that $y\mapsto f(t,y)$ is
   $K(t)$-Lipschitz on $E$ for every $t\in I$.
1. Suppose that there is a locally Lipschitz function $h\colon[0,\infty)\to(0,\infty)$ with $\|f(t,x)\|\le h(\|x\|)$ for all $t\in I$ and
   $x\in E$. Let

   $$
   T=\int_{\|x_0\|}^\infty\frac{dr}{h(r)}\in(0,\infty].
   $$

   Then $x$ is defined at all $t\in I$ with $|t-s|<T$. So $x$ is defined on $I$ if $\int_0^\infty dr/h(r)=\infty$.
:::

:::{prf:proof}
The hypotheses of (1), (2), and (3) also hold for the field $-f(-t,y)$ on $-I$, with $a(-t)$, $b(-t)$, and $K(-t)$. By
{prf:ref}`prop-rules-for-solutions-ode`(3) it suffices to consider the times $t\ge s$.

(1) Let $h(t,\rho)=a(t)+b(t)\rho$. By {prf:ref}`thm-linear-ode-global-solutions` the linear equation $\rho'=b(t)\rho+a(t)$ has a solution
on $I$ with $\rho(s)=\|x_0\|$. By {prf:ref}`thm-variation-of-constants-linear` and {prf:ref}`prop-commuting-coefficients-propagator` it is
given for $t\ge s$ by the right-hand side of the claimed inequality, and it is nonnegative there. So the claim follows from
{prf:ref}`thm-bounds-by-a-scalar-equation`.

(2) We have $\|f(t,x)\|\le\|f(t,0)\|+K(t)\|x\|$, and $t\mapsto\|f(t,0)\|$ is continuous.

(3) Let $H(y)=\int_{\|x_0\|}^y\frac{dr}{h(|r|)}$ for $y\in\mathbb{R}$. This function has the positive derivative $1/h(|y|)$, so it is a
strictly increasing map onto an open interval that contains $0$ and has the right end point $T$. Its inverse function $H^{-1}$ has the
derivative $h(|H^{-1}(q)|)$ at $q$ ({prf:ref}`thm-derivative-inverse-function`). So $\rho(t)=H^{-1}(t-s)$ is a solution of $\rho'=h(\rho)$
on $[s,s+T)$ with $\rho(s)=\|x_0\|$ and values in $[0,\infty)$, and {prf:ref}`thm-bounds-by-a-scalar-equation` applies with
$b=\min\{s+T,\sup I\}$.
:::

## Solutions that end after a finite time

:::{prf:example} Blow-up after a finite time
:label: ex-blow-up-ode

Let $E=\mathbb{R}$. The fields in (1), (2), and (3) are polynomials, so they are locally Lipschitz.

1. Let $x_0>0$. The maximal solution of $x'=x^2$ with $x(0)=x_0$ is $x(t)=x_0/(1-x_0t)$ on $(-\infty,1/x_0)$. So the length of the time
   for which the solution exists after $0$ depends on $x_0$, and it tends to $0$ as $x_0\to\infty$.
1. The maximal solution of $x'=1+x^2$ with $x(0)=0$ is $x(t)=\sin t/\cos t$ on $(-\frac\pi2,\frac\pi2)$. No solution of this equation
   exists on an interval that is longer than $\pi$.
1. Let $r,K>0$. The solution of the *logistic equation* $x'=rx(1-x/K)$ with $x(0)=x_0$ is

   $$
   x(t)=\frac{Kx_0}{x_0+(K-x_0)e^{-rt}}
   $$

   on the largest interval that contains $0$ and on which the denominator does not vanish. If $x_0\ge0$, this interval contains
   $[0,\infty)$, and $x(t)\to K$ as $t\to\infty$ if $x_0>0$. If $x_0<0$, then $x(t)\to-\infty$ as $t$ tends to
   $\frac1r\log\frac{K-x_0}{-x_0}>0$ from the left.
1. The bound of {prf:ref}`cor-global-solutions-ode`(3) cannot be improved: if $h\colon\mathbb{R}\to(0,\infty)$ is an even locally
   Lipschitz function and $x_0\ge0$, the maximal solution of $x'=h(x)$ with $x(0)=x_0$ ends exactly at the time
   $T=\int_{x_0}^\infty dr/h(r)$.
:::

:::{prf:proof}
In (1), (2), and (3) one checks by differentiation that the map is a solution ({prf:ref}`prop-derivative-rules` and
{prf:ref}`prop-exponential-logarithm-powers`). In (3) let $q(t)=x_0+(K-x_0)e^{-rt}$. Then $q'=-r(q-x_0)$, and so
$x'=rKx_0(q-x_0)/q^2=rx(1-x_0/q)=rx(1-x/K)$. The solution is maximal if it is unbounded near each finite end point of its interval,
because an extension would be continuous there.

(1) This is the case at $1/x_0$. (2) This is the case at $\pm\frac\pi2$, because $\cos$ vanishes there and is positive between these
points. The function $x$ takes all real values. So every maximal solution $y$ has a value in common with $x$, and $y(t)=x(t+c)$ for a
number $c$ by {prf:ref}`prop-autonomous-solutions-ode`(2). So every maximal solution is defined on an interval of length $\pi$.

(3) For $x_0=0$ the solution is $0$. Let $x_0\neq0$. If the denominator $q$ vanishes at an end point $t_0$ of the interval, then
$|x(t)|\to\infty$ as $t\to t_0$. If $x_0>0$, then $q(t)=x_0(1-e^{-rt})+Ke^{-rt}>0$ for $t\ge0$, and $q(t)\to x_0$ as $t\to\infty$. If
$x_0<0$, then $q(0)=K>0$ and $q(t)=0$ exactly for $e^{rt}=(K-x_0)/(-x_0)$. This number is greater than $1$. Since the numerator $Kx_0$ is
negative and $q>0$ on the interval, $x(t)\to-\infty$.

(4) By {prf:ref}`cor-global-solutions-ode`(3) the solution exists on $[0,T)$. By its proof it is $H^{-1}$ there, which tends to $\infty$
as $t\to T$ if $T<\infty$, since $H$ maps $[x_0,\infty)$ onto $[0,T)$.
:::

:::{prf:example} A bounded solution that cannot be extended
:label: ex-bounded-solution-without-continuation

Let $E$ be a real Hilbert space of infinite dimension, for example $\ell^2$, and let $e_1,e_2,\dots$ be an orthonormal sequence in $E$.
There is a continuous map $f\colon\mathbb{R}\times E\to E$ that is locally Lipschitz in the state and a maximal solution
$\gamma\colon(-\infty,1)\to E$ of $x'=f(t,x)$ with $\|\gamma(t)\|\le1$ for all $t<1$.

Let $\theta(q)=3q^2-2q^3$. This function maps $[0,1]$ onto $[0,1]$, with $\theta(0)=0$, $\theta(1)=1$, and $\theta'(0)=\theta'(1)=0$. Let
$t_n=1-2^{-n}$ for $n\ge0$, let $\gamma(t)=e_1$ for $t\le0$, and let

$$
\gamma(t)=e_n+\theta\bigl(2^n(t-t_{n-1})\bigr)(e_{n+1}-e_n)\qquad\text{for }t\in[t_{n-1},t_n]\text{ and }n\ge1 .
$$

The curve $\gamma$ runs through the segments from $e_1$ to $e_2$, from $e_2$ to $e_3$, and so on. Let

$$
f(t,x)=\max\{0,1-4\|x-\gamma(t)\|\}\,\gamma'(t)\quad\text{for }t<1,\qquad f(t,x)=0\quad\text{for }t\ge1 .
$$
:::

:::{prf:proof}
We have $t_n-t_{n-1}=2^{-n}$, so $\gamma$ is well defined. It is continuously differentiable on $(-\infty,1)$, because the one-sided
derivatives at the points $t_n$ are $0$. Its values are convex combinations of unit vectors, so $\|\gamma(t)\|\le1$. For $t<1$ we have
$f(t,\gamma(t))=\gamma'(t)$. Since $\gamma(t_n)=e_{n+1}$ and $\|e_{n+1}-e_{m+1}\|=\sqrt2$ for $n\ne m$, the curve has no limit as $t\to1$.
So the solution $\gamma$ has no extension, once we know that $f$ is continuous and locally Lipschitz in the state.

On the open set of the points $(t,x)$ with $t<1$ this is clear: $f$ is continuous there, and $x\mapsto f(t,x)$ is Lipschitz with the
constant $4\|\gamma'(t)\|$, which is bounded on compact subsets of $(-\infty,1)$. It is also clear at the points with $t>1$. We show that
every point $(1,x)$ has a neighbourhood on which $f=0$.

Let $S$ be the set of all $t\in(0,1)$ such that $f(t,y)\ne0$ for some $y$ with $\|y-x\|<\frac18$. For $t\in S$ we have
$\|\gamma(t)-y\|<\frac14$ for such a $y$, and so $\|\gamma(t)-x\|<\frac38$. Hence $\|\gamma(t)-\gamma(t')\|<\frac34$ for $t,t'\in S$. Let
$t\in[t_{n-1},t_n]$ and $t'\in[t_{m-1},t_m]$ with $m\ge n+2$. Then $\gamma(t)$ is a convex combination of $e_n$ and $e_{n+1}$, and
$\gamma(t')$ is a convex combination of $e_m$ and $e_{m+1}$. The vectors $\gamma(t)$ and $\gamma(t')$ are orthogonal, and the square of
the norm of each of them is at least $\frac12$, because $(1-q)^2+q^2\ge\frac12$. So $\|\gamma(t)-\gamma(t')\|\ge1$. It follows that $S$ is
contained in the union of at most three consecutive intervals $[t_{n-1},t_n]$. So there is $\delta>0$ with $S\cap(1-\delta,1)=\emptyset$,
and $f$ vanishes at all $(t,y)$ with $|t-1|<\min\{\delta,1\}$ and $\|y-x\|<\frac18$.
:::

The values $f(t,\gamma(t))=\gamma'(t)$ of this field are not bounded for $t\to1$. This must be so by
{prf:ref}`cor-bounded-solutions-ode`(1). By part (2) of the same corollary no example of this kind exists in a space of finite dimension.

% history

The passage from local solutions to a maximal one, the criterion for an extension of a solution, and the global solutions of equations of
linear growth follow Teschl's textbook (Section 2.6 of {cite}`Teschl2012`). The statements there concern $\mathbb{R}^n$. The proofs of this
page use a time of existence that is common to all initial points in a compact set, and they apply to Banach spaces. Teschl finds such a
time for the initial points near a given one (Theorem 2.9 of {cite}`Teschl2012`). Hirsch, Smale, and Devaney prove for autonomous equations
with a continuously differentiable right-hand side that a solution that ends at a finite time does not stay in a compact set, and they give
the example $x'=1+x^2$ (Section 17.4 of {cite}`HirschSmaleDevaney2004`).

The comparison principle is proved by Teschl for differentiable functions (Theorem 1.3 of {cite}`Teschl2012`). Khalil calls it the
comparison lemma, and he assumes only an inequality for the upper right derivative, so that it applies to the norm of a solution (Lemma
3.4 of {cite}`Khalil2002`). In two examples he bounds a solution in this way by the solution of a scalar equation, and he concludes that it
exists for all later times (Examples 3.8 and 3.9 of {cite}`Khalil2002`).

Dahmen and Glöckner recall that the bounded maximal solutions in a space of finite dimension are defined for all times and that this fails
in Banach spaces. They write that Dieudonné gave in 1950 examples in the space of the sequences that converge to $0$, for equations that
depend on the time and are locally Lipschitz, and they construct a smooth vector field on a Hilbert space with a bounded maximal solution
that ends after a finite time (the theorem of the Introduction of {cite}`DahmenGlockner2015`). Their curve, like the one of
{prf:ref}`ex-bounded-solution-without-continuation`, leads from one vector of an orthonormal basis to the next. We have not seen the
article of Dieudonné. Teschl's book is cited in the preliminary version that its author has posted.

% formalisation-note

Uniqueness, the maximal solution, and the fact that it leaves the compact sets are formalised in Tau Ceti by the Tau Ceti contributors, in
the files `Analysis/ODE/ExistUnique.lean` and `Analysis/ODE/Maximal.lean`, for a field on an open subset of $\mathbb{R}\times E$ with a
Banach space $E$. The first of these files also names Axel Delaval, Zhiyuan Zhang, and Leheng Chen as authors. The solution of an equation
with a globally Lipschitz field and the logistic equation are in `Analysis/ODE/GlobalSolution.lean` and `Analysis/ODE/Logistic.lean`, and
the equation on any interval, with a Lipschitz constant that depends on the time, is in `Analysis/ODE/NonlinearCaratheodory/Interval.lean`.
Mathlib has the integral equation, in the file `Analysis/ODE/PicardLindelof.lean` by Yury Kudryashov and Winston Yin. The translation and
the reversal of the time are in `Analysis/ODE/Transform.lean` by Winston Yin. An integral curve on the whole line is injective or periodic,
as his file `Geometry/Manifold/IntegralCurve/ExistUnique.lean` shows. A comparison of two functions by their right derivatives is in the
file `Analysis/Calculus/MeanValue.lean` by Sébastien Gouëzel and Yury Kudryashov. The comparison principle is linked only for a strict
differential inequality. Of the two examples of solutions that end only the logistic equation is linked.
