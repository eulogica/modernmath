(sec-perron-method)=
# Perron's method for the Dirichlet problem

The Dirichlet problem for the Laplace operator on a bounded open set $\Omega$ asks for a continuous function on $\overline\Omega$ that is harmonic in $\Omega$ and has given values on $\partial\Omega$. On a ball the Poisson integral solves it. Perron's method treats all bounded open sets. It takes the supremum of all subharmonic functions that are at most the given
function on the boundary. This supremum is always harmonic. Whether it has the right boundary values is a separate question, and the answer depends only on the shape of $\Omega$ near each boundary point. It is yes at all points where there is a barrier, for example at the vertex of a cone outside $\Omega$.

For example, the Dirichlet problem can be solved for all continuous boundary values on every bounded convex open set and on every bounded Lipschitz domain. It cannot be solved for all of them on a punctured ball in dimension at least $2$, and in $\mathbb{R}^3$ there are open sets with one sharp inward spine for which it cannot.

This page contains:

* continuous subharmonic functions ({prf:ref}`def-subharmonic-function` and {prf:ref}`prop-subharmonic-characterisations` and {prf:ref}`prop-subharmonic-properties`) and their maximum principle ({prf:ref}`thm-subharmonic-maximum-principle`);
* the Perron solution ({prf:ref}`def-perron-solution`, {prf:ref}`thm-perron-solution-harmonic`, and {prf:ref}`prop-perron-solution-properties`);
* barriers and the solvability of the Dirichlet problem ({prf:ref}`def-barrier` and {prf:ref}`thm-perron-boundary-values` and {prf:ref}`thm-dirichlet-problem-barriers`), the local character of barriers ({prf:ref}`prop-barrier-local`), and weak barriers ({prf:ref}`thm-weak-barriers`);
* criteria: exterior balls and cones ({prf:ref}`prop-exterior-ball-barrier` and {prf:ref}`thm-exterior-cone-barrier`), Lipschitz domains ({prf:ref}`cor-lipschitz-dirichlet-problem`), and plane sets ({prf:ref}`thm-plane-dirichlet-problem`);
* boundary points without a barrier ({prf:ref}`prop-isolated-boundary-point` and {prf:ref}`ex-lebesgue-spine`).

**Conventions.** The conventions of [](#sec-harmonic-functions) are in force. In particular $\Omega\subseteq\mathbb{R}^n$ is open and not empty, and $M_u(x,r)$ and $A_u(x,r)$ are the means of $u$ over the sphere $\partial B(x,r)$ and the ball $B(x,r)$. The function $\gamma$ is the one of {prf:ref}`def-newtonian-kernel`. It is strictly decreasing on $(0,\infty)$, and
$x\mapsto\gamma(|x-y|)$ is harmonic in $\mathbb{R}^n\setminus\{y\}$.

## Subharmonic functions

:::{prf:definition} Subharmonic function
:label: def-subharmonic-function

A continuous function $u$ on $\Omega$ is *subharmonic* in $\Omega$ if for every $x\in\Omega$ and every $\varepsilon>0$ there is an $r\in(0,\varepsilon)$ with $\overline B(x,r)\subseteq\Omega$ and $u(x)\le A_u(x,r)$. It is *superharmonic* if $-u$ is subharmonic.
:::

Being subharmonic is a local property: if every point of $\Omega$ has a neighbourhood in which $u$ is subharmonic, then $u$ is subharmonic in $\Omega$. Harmonic functions are subharmonic and superharmonic, by the mean value property.

:::{prf:proposition} Characterisations of subharmonic functions
:label: prop-subharmonic-characterisations

Let $u$ be a continuous function on $\Omega$. The following conditions are equivalent.

1. The function $u$ is subharmonic in $\Omega$.
1. For every $x\in\Omega$ and $\varepsilon>0$ there is an $r\in(0,\varepsilon)$ with $\overline B(x,r)\subseteq\Omega$ and $u(x)\le M_u(x,r)$.
1. If $V$ is a bounded open set with $\overline V\subseteq\Omega$, and $h\in C(\overline V)$ is harmonic in $V$ with $u\le h$ on $\partial V$, then $u\le h$ in $V$.
1. For all closed balls $\overline B(x,r)\subseteq\Omega$ we have $u(x)\le A_u(x,r)\le M_u(x,r)$.

:::

:::{prf:proof}
Let (1) or (2) hold, and let $V$ and $h$ be as in (3). Let $m$ be the maximum of $w=u-h$ on $\overline V$, and suppose $m>0$. The set $E=\{x\in\overline V:w(x)=m\}$ is compact and contained in $V$. Let $x$ be a point of $E$ with the largest norm. There is an $r>0$ with $\overline B(x,r)\subseteq V$ and $u(x)\le A_u(x,r)$ or $u(x)\le M_u(x,r)$. By the mean value
property of $h$ ({prf:ref}`thm-mean-value-property`) we get $m=w(x)\le A_w(x,r)$ or $m\le M_w(x,r)$. As $w\le m$ and $w$ is continuous, $w=m$ on $\partial B(x,r)$ in both cases. But this sphere contains points with a larger norm than $x$, a contradiction. So $m\le0$, and (3) holds.

Let (3) hold, and let $\overline B(x,r)\subseteq\Omega$. By {prf:ref}`thm-poisson-integral` there is a function $h\in C(\overline B(x,r))$ that is harmonic in $B(x,r)$ and equal to $u$ on $\partial B(x,r)$. By (3) $u\le h$ in $B(x,r)$, so $u(x)\le h(x)=M_h(x,r)=M_u(x,r)$, and $A_u(x,r)\le A_h(x,r)=h(x)=M_u(x,r)$. This holds for all smaller radii too. As $A_u(x,r)$ is a
mean of the numbers $M_u(x,s)$ with $0<s<r$, we also get $u(x)\le A_u(x,r)$. This is (4), and (4) implies (1) and (2).
:::

:::{prf:proposition} Properties of subharmonic functions
:label: prop-subharmonic-properties

1. If $u$ and $v$ are subharmonic in $\Omega$ and $a,b\ge0$, then $au+bv$ and $\max(u,v)$ are subharmonic in $\Omega$.
1. A function $u\in C^2(\Omega)$ is subharmonic in $\Omega$ if and only if $\Delta u\ge0$ in $\Omega$.
1. A continuous function on $\Omega$ is harmonic if and only if it is subharmonic and superharmonic.
1. Let $u$ be subharmonic in $\Omega$, and let $B$ be a ball with $\overline B\subseteq\Omega$. Let $U$ be the function that is equal to $u$ in $\Omega\setminus B$ and to the Poisson integral of $u|_{\partial B}$ in $B$. Then $U$ is continuous and subharmonic in $\Omega$ and harmonic in $B$, and $u\le U$. If $v\ge u$ is another subharmonic function in $\Omega$, and $V$ is defined in the same way,
   then $U\le V$.
1. If a continuous function on $\Omega$ is convex on every ball in $\Omega$, then it is subharmonic. In particular $|x-y|$ is a subharmonic function of $x\in\mathbb{R}^n$ for every $y\in\mathbb{R}^n$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-subharmonic-characterisations` the inequality $u(x)\le A_u(x,r)$ holds for all closed balls in $\Omega$. So the claim follows from the linearity and monotonicity of the mean.

(2) If $\Delta u\ge0$, then $u$ is subharmonic by {prf:ref}`thm-mean-value-property`(3). If $\Delta u(x)<0$ for a point $x$, then $\Delta u<0$ in a ball $B(x,R)$, and $M_u(x,r)$ is strictly decreasing for $0<r<R$ with the limit $u(x)$ as $r\to0$, by {prf:ref}`thm-mean-value-property`(1). So $u$ is not subharmonic.

(3) If $u$ is subharmonic and superharmonic, then $u(x)=A_u(x,r)$ for all closed balls in $\Omega$, and $u$ is harmonic by {prf:ref}`thm-mean-value-converse`.

(4) By {prf:ref}`thm-poisson-integral` the function $U$ is continuous, and harmonic in $B$. By {prf:ref}`prop-subharmonic-characterisations`(3) $u\le U$ in $B$. The inequality in the definition holds for $U$ at the points of $B$. At a point $x\in\Omega\setminus B$ we have $U(x)=u(x)\le A_u(x,r)\le A_U(x,r)$ for all small $r$. The last claim holds because the Poisson kernel is positive.

(5) We have $u(x)\le\frac12(u(x+y)+u(x-y))$ for small $y$, and we take the mean over $y\in B(0,r)$.
:::

The function $U$ in (4) is called the *harmonic lifting* of $u$ in $B$.

:::{prf:theorem} Maximum principle for subharmonic functions
:label: thm-subharmonic-maximum-principle

Let $u$ be subharmonic in $\Omega$.

1. Let $\Omega$ be bounded, and let $\limsup_{x\to\zeta}u(x)\le0$ for all $\zeta\in\partial\Omega$. Then $u\le0$.
1. Let $n\ge2$, let $\Omega$ be bounded, and let $u$ be bounded from above. Let $\xi\in\partial\Omega$, and let $\limsup_{x\to\zeta}u(x)\le0$ for all $\zeta\in\partial\Omega\setminus\{\xi\}$. Then $u\le0$.
1. If $\Omega$ is connected and $u$ has a maximum in $\Omega$, then $u$ is constant.

:::

:::{prf:proof}
(3) Let $m$ be the maximum. The set $\{x\in\Omega:u(x)=m\}$ is closed in $\Omega$. It is also open: if $u(x)=m$ and $\overline B(x,r)\subseteq\Omega$, then $m\le A_u(x,r)$ by {prf:ref}`prop-subharmonic-characterisations` and $u\le m$, so $u=m$ in $B(x,r)$. As $\Omega$ is connected, the set is equal to $\Omega$.

(1) Suppose $s=\sup u>0$. As $\overline\Omega$ is compact, there is a sequence in $\Omega$ that converges to a point $\zeta\in\overline\Omega$ and along which $u$ tends to $s$. By the hypothesis $\zeta\in\Omega$, so $u(\zeta)=s$. By (3) $u$ is equal to $s$ in the connected component of $\Omega$ that contains $\zeta$. This component is bounded, so it has a boundary point, which belongs to
$\partial\Omega$. This contradicts the hypothesis.

(2) Let $d$ be the diameter of $\Omega$. The function $h(x)=\gamma(|x-\xi|)-\gamma(d)$ is harmonic ({prf:ref}`lem-newtonian-kernel`) and at least $0$ in $\Omega$, and it tends to $\infty$ as $x\to\xi$, because $n\ge2$. For $\varepsilon>0$ the function $u-\varepsilon h$ is subharmonic ({prf:ref}`prop-subharmonic-properties`(1)) and satisfies the hypothesis of (1), so $u\le\varepsilon h$. For $\varepsilon\to0$ we get $u\le0$.
:::

In particular let $\Omega$ be bounded, let $u,v\in C(\overline\Omega)$ be such that $u$ is subharmonic and $v$ is superharmonic in $\Omega$, and let $u\le v$ on $\partial\Omega$. Then $u\le v$ in $\Omega$.

## The Perron solution

From now on $\Omega$ is bounded.

:::{prf:definition} Perron solution
:label: def-perron-solution

Let $g$ be a bounded function on $\partial\Omega$. The *Perron family* $S_g$ of $g$ is the set of all functions $v\in C(\overline\Omega)$ that are subharmonic in $\Omega$ and satisfy $v\le g$ on $\partial\Omega$. The *Perron solution* for $g$ is the function
$$
H_g(x)=\sup_{v\in S_g}v(x)\qquad\text{for }x\in\Omega.
$$
:::

The constant function $\inf g$ belongs to $S_g$, and $v\le\sup g$ for all $v\in S_g$ by the maximum principle. So $\inf g\le H_g\le\sup g$.

:::{prf:theorem} The Perron solution is harmonic
:label: thm-perron-solution-harmonic

For every bounded function $g$ on $\partial\Omega$ the function $H_g$ is harmonic in $\Omega$.
:::

:::{prf:proof}
Let $B$ be a ball with $\overline B\subseteq\Omega$, and let $\{x_1,x_2,\dots\}$ be a countable dense subset of $B$. For every $j$ let $v_{j,1},v_{j,2},\dots$ be functions in $S_g$ with $v_{j,k}(x_j)\to H_g(x_j)$ as $k\to\infty$. By {prf:ref}`prop-subharmonic-properties`(1) the function $w_m=\max\{v_{j,k}:1\le j,k\le m\}$ belongs to $S_g$. Let $W_m$ be the harmonic lifting of $w_m$ in $B$
({prf:ref}`prop-subharmonic-properties`(4)). It also belongs to $S_g$, and $w_m\le W_m\le W_{m+1}\le\sup g$. By Harnack's convergence theorem ({prf:ref}`thm-harnack-monotone`) the functions $W_m$ converge in $B$ to a harmonic function $W$. We have $W\le H_g$ in $B$, and $W(x_j)\ge\lim_mw_m(x_j)=H_g(x_j)$ for all $j$. For every $v\in S_g$ the inequality $v\le H_g=W$ holds at the
points $x_j$, and by continuity it holds in $B$. So $H_g\le W$ in $B$. Hence $H_g=W$ is harmonic in $B$.
:::

:::{prf:proposition} Properties of the Perron solution
:label: prop-perron-solution-properties

Let $g$ and $g'$ be bounded functions on $\partial\Omega$.

1. If there is a function $u\in C(\overline\Omega)$ that is harmonic in $\Omega$ and equal to $g$ on $\partial\Omega$, then $H_g=u$ in $\Omega$.
1. If $g\le g'$, then $H_g\le H_{g'}$. We have $H_{ag+b}=aH_g+b$ for real numbers $a\ge0$ and $b$, and $\sup_\Omega|H_g-H_{g'}|\le\sup_{\partial\Omega}|g-g'|$.
1. We have $H_g+H_{g'}\le H_{g+g'}$ and $H_g\le-H_{-g}$.

:::

:::{prf:proof}
(1) The function $u$ belongs to $S_g$, and $v\le u$ for all $v\in S_g$ by the maximum principle ({prf:ref}`thm-subharmonic-maximum-principle`).

(2) The first two claims are clear from the definition, and they give $H_g\le H_{g'+s}=H_{g'}+s$ for $s=\sup|g-g'|$.

(3) If $v\in S_g$ and $v'\in S_{g'}$, then $v+v'\in S_{g+g'}$. This gives the first claim, and the second one is the case $g'=-g$.
:::

## Barriers

:::{prf:definition} Barrier, weak barrier
:label: def-barrier

Let $\xi\in\partial\Omega$. A *barrier* of $\Omega$ at $\xi$ is a function $w\in C(\overline\Omega)$ that is superharmonic in $\Omega$, with $w(\xi)=0$ and $w(x)>0$ for all $x\in\overline\Omega\setminus\{\xi\}$. A *weak barrier* of $\Omega$ at $\xi$ is a positive superharmonic function $s$ in $\Omega\cap B(\xi,R)$ for some $R>0$, such that $s(x)\to0$ as $x\to\xi$.
:::

:::{prf:theorem} Boundary values of the Perron solution
:label: thm-perron-boundary-values

Let $\Omega$ have a barrier at $\xi\in\partial\Omega$, and let $g$ be a bounded function on $\partial\Omega$ that is continuous at $\xi$. Then $H_g(x)\to g(\xi)$ as $x\in\Omega$ tends to $\xi$.
:::

:::{prf:proof}
Let $w$ be a barrier at $\xi$, let $M=\sup|g|$, and let $\varepsilon>0$. There is a $\delta>0$ with $|g(\zeta)-g(\xi)|\le\varepsilon$ for all $\zeta\in\partial\Omega$ with $|\zeta-\xi|<\delta$. As $w$ is continuous and positive on the compact set $\{x\in\overline\Omega:|x-\xi|\ge\delta\}$, there is a $k>0$ with $kw\ge2M$ on this set. So $g(\xi)-\varepsilon-kw\le g\le g(\xi)+\varepsilon+kw$ on $\partial\Omega$. The function
$g(\xi)-\varepsilon-kw$ belongs to $S_g$ ({prf:ref}`prop-subharmonic-properties`(1)), and by the maximum principle ({prf:ref}`thm-subharmonic-maximum-principle`) every $v\in S_g$ satisfies $v\le g(\xi)+\varepsilon+kw$ in $\Omega$. Hence $|H_g(x)-g(\xi)|\le\varepsilon+kw(x)$ for all $x\in\Omega$, and $w(x)\to0$ as $x\to\xi$.
:::

:::{prf:theorem} Solvability of the Dirichlet problem
:label: thm-dirichlet-problem-barriers

Let $\Omega$ be a bounded open set. The following conditions are equivalent.

1. For every continuous function $g$ on $\partial\Omega$ there is a function $u\in C(\overline\Omega)$ that is harmonic in $\Omega$ and equal to $g$ on $\partial\Omega$.
1. The set $\Omega$ has a barrier at every point of $\partial\Omega$.

In this case $u$ is unique, and $u=H_g$ in $\Omega$.
:::

:::{prf:proof}
If (2) holds, then $H_g$ is harmonic by {prf:ref}`thm-perron-solution-harmonic`. By {prf:ref}`thm-perron-boundary-values` it has a continuous extension to $\overline\Omega$ that is equal to $g$ on $\partial\Omega$.

Let (1) hold, and let $\xi\in\partial\Omega$. Let $w$ be the solution for $g(\zeta)=|\zeta-\xi|$. The function $|x-\xi|$ is subharmonic ({prf:ref}`prop-subharmonic-properties`(5)), so $w(x)\ge|x-\xi|$ in $\Omega$ by the maximum principle ({prf:ref}`thm-subharmonic-maximum-principle`). Hence $w$ is a barrier at $\xi$. The last claim is {prf:ref}`prop-perron-solution-properties`(1).
:::

:::{prf:corollary} Green functions and Poisson's equation
:label: cor-poisson-dirichlet-problem

Let $\Omega$ be a bounded open set that has a barrier at every point of $\partial\Omega$. Then $\Omega$ has a Green function $G_\Omega$. For every bounded function $f\in C^1(\Omega)$ and every continuous function $g$ on $\partial\Omega$ there is exactly one function $u\in C^2(\Omega)\cap C(\overline\Omega)$ with $-\Delta u=f$ in $\Omega$ and $u=g$ on $\partial\Omega$, namely
$$
u(x)=H_g(x)+\int_\Omega G_\Omega(x,y)\,f(y)\,dy\qquad\text{for }x\in\Omega.
$$
:::

:::{prf:proof}
For $x\in\Omega$ the function $h_x$ in {prf:ref}`def-green-function` exists by {prf:ref}`thm-dirichlet-problem-barriers`. The function $u$ has the claimed properties by {prf:ref}`thm-dirichlet-problem-barriers` and {prf:ref}`thm-green-function-solution`(1). The uniqueness is {prf:ref}`cor-classical-comparison`.
:::

The Dirichlet problem for Poisson's equation can also be solved if $f$ is bounded and Hölder continuous on every compact subset of $\Omega$; see {prf:ref}`cor-poisson-dirichlet-holder`.

:::{prf:proposition} Barriers are local
:label: prop-barrier-local

Let $\xi\in\partial\Omega$, and let $V$ be an open neighbourhood of $\xi$. There is a barrier of $\Omega$ at $\xi$ if and only if there is a barrier of $\Omega\cap V$ at $\xi$.
:::

:::{prf:proof}
The restriction of a barrier of $\Omega$ to $\overline{\Omega\cap V}$ is a barrier of $\Omega\cap V$. Conversely let $w$ be a barrier of $\Omega\cap V$ at $\xi$. Let $B=B(\xi,r)$ with $\overline B\subseteq V$. Then $\overline\Omega\cap\overline B\subseteq\overline{\Omega\cap V}$. Let $m>0$ be the minimum of $w$ on the compact set $\overline\Omega\cap\partial B$, or $m=1$ if this set is empty. Let $\tilde w=\min(w,m)$ on
$\overline\Omega\cap\overline B$ and $\tilde w=m$ on $\overline\Omega\setminus B$. The two definitions agree on $\overline\Omega\cap\partial B$, so $\tilde w$ is continuous on $\overline\Omega$. We have $\tilde w(\xi)=0$ and $\tilde w>0$ elsewhere. In $\Omega\cap B$ the function $\tilde w$ is superharmonic by {prf:ref}`prop-subharmonic-properties`(1). At a point $x\in\Omega\setminus B$ we have $\tilde w(x)=m\ge A_{\tilde w}(x,\rho)$ for all small
$\rho$, because $\tilde w\le m$. So $\tilde w$ is a barrier of $\Omega$ at $\xi$.
:::

:::{prf:theorem} Weak barriers suffice
:label: thm-weak-barriers

Let $\Omega$ be a bounded open set that has a weak barrier at every point of $\partial\Omega$. Then $\Omega$ has a barrier at every point of $\partial\Omega$. So the Dirichlet problem on $\Omega$ has a solution for all continuous boundary values.
:::

:::{prf:proof}
*Step 1.* Let $g$ be a continuous function on $\partial\Omega$, and let $\xi\in\partial\Omega$. We show $\limsup_{x\to\xi}H_g(x)\le g(\xi)$.

Let $M=\sup|g|$ and $\varepsilon>0$. Let $s$ be a weak barrier at $\xi$, defined in $\Omega\cap B(\xi,R)$. Let $r\in(0,R)$ be so small that $g\le g(\xi)+\varepsilon$ on $\partial\Omega\cap\overline B(\xi,r)$, and let $B=B(\xi,r)$ and $S=\partial B$. The set $\Omega\cap S$ is relatively open in $S$. So there is a compact set $F\subseteq\Omega\cap S$ such that the relatively open set $E=(\Omega\cap S)\setminus F$ satisfies
$\sigma(E)\le\varepsilon\,\sigma(S)$. Let $h$ be the Poisson integral in $B$ of the function that is $1$ on $E$ and $0$ on $S\setminus E$. By {prf:ref}`thm-poisson-integral` we have $0\le h\le1$, $h(\xi)=\sigma(E)/\sigma(S)\le\varepsilon$, and $h(x)\to1$ as $x\in B$ tends to a point of $E$. Let $c>0$ be such that $s\ge c$ on $F$. The function
$$
\psi=g(\xi)+\varepsilon+2M\,h+\frac{2M}c\,s
$$
is superharmonic in $\Omega\cap B$. We show that $v\le\psi$ in $\Omega\cap B$ for every $v\in S_g$. By {prf:ref}`thm-subharmonic-maximum-principle`(1) it suffices to show $\limsup_{x\to\zeta}(v-\psi)(x)\le0$ for all boundary points $\zeta$ of $\Omega\cap B$. If $\zeta\in\partial\Omega$, then $v(\zeta)\le g(\zeta)\le g(\xi)+\varepsilon$, and the two other terms of $\psi$ are at least $0$. Otherwise
$\zeta\in\Omega\cap S$. Then $v(\zeta)\le M\le g(\xi)+2M$, and either $\zeta\in E$ and $h(x)\to1$ as $x\to\zeta$, or $\zeta\in F$ and $s(\zeta)\ge c$. So $H_g\le\psi$ in $\Omega\cap B$, and for $x\to\xi$ we get $\limsup_{x\to\xi}H_g(x)\le g(\xi)+\varepsilon+2M\varepsilon$. As $\varepsilon$ is arbitrary, the claim follows.

*Step 2.* Let $\xi\in\partial\Omega$, and let $g(\zeta)=|\zeta-\xi|$ for $\zeta\in\partial\Omega$. The function $|x-\xi|$ on $\overline\Omega$ belongs to $S_g$ by {prf:ref}`prop-subharmonic-properties`(5), so $H_g(x)\ge|x-\xi|$ in $\Omega$. With Step 1 we get $H_g(x)\to g(\zeta)$ as $x\to\zeta$, for every $\zeta\in\partial\Omega$. So $H_g$ extends to a continuous function $w$ on $\overline\Omega$ with $w(x)\ge|x-\xi|$ and $w(\xi)=0$, and by {prf:ref}`thm-perron-solution-harmonic` $w$
is harmonic in $\Omega$. This is a barrier at $\xi$. The last claim is {prf:ref}`thm-dirichlet-problem-barriers`.
:::

## Criteria

:::{prf:proposition} Exterior balls
:label: prop-exterior-ball-barrier

Let $\xi\in\partial\Omega$, and let $B(y,r)$ be a ball with $\overline B(y,r)\cap\overline\Omega=\{\xi\}$. Then $w(x)=\gamma(r)-\gamma(|x-y|)$ is a barrier of $\Omega$ at $\xi$. Hence a bounded convex open set has a barrier at every boundary point. If $n=1$, every bounded open set has a barrier at every boundary point.
:::

:::{prf:proof}
We have $|\xi-y|=r$, because $\xi$ is not an interior point of $\overline B(y,r)$: otherwise $B(y,r)$ would contain other points of $\Omega$. So $w(\xi)=0$. For $x\in\overline\Omega\setminus\{\xi\}$ we have $|x-y|>r$ and hence $w(x)>0$. The function $w$ is harmonic in $\Omega$ by {prf:ref}`lem-newtonian-kernel`, since $y\notin\Omega$.

Let $\Omega$ be convex and $\xi\in\partial\Omega$. There is a unit vector $e$ with $(x-\xi)\cdot e\le0$ for all $x\in\Omega$, and we take $y=\xi+e$ and $r=1$. If $n=1$, then the function $|x-\xi|$ is affine on every interval in $\Omega$, because $\xi\notin\Omega$. So it is a barrier at $\xi$.
:::

:::{prf:theorem} Exterior cones
:label: thm-exterior-cone-barrier

Let $n\ge2$ and $\xi\in\partial\Omega$. Let there be a unit vector $e$, an angle $\alpha\in(0,\frac\pi2)$, and an $\ell>0$ such that no point $x\in\Omega$ with $|x-\xi|<\ell$ satisfies $(x-\xi)\cdot e\ge|x-\xi|\cos\alpha$. Then $\Omega$ has a barrier at $\xi$.
:::

:::{prf:proof}
We may assume $\xi=0$. Let $C=\{x\in\mathbb{R}^n:x\cdot e\ge|x|\cos\alpha\}$, a closed cone with vertex $0$, and let $D=B(0,1)\setminus C$. This set is open and connected: a point $x\in D$ can be joined in $D$ to $-|x|e$ by a rotation in a plane that contains $x$ and $e$, and the points $-te$ with $0<t<1$ form a segment in $D$.

*Step 1.* The set $D$ has a barrier at each point $\zeta\in\partial D\setminus\{0\}$. If $|\zeta|=1$, then $\overline B(2\zeta,1)\cap\overline D=\{\zeta\}$. If $|\zeta|<1$, then $\zeta\in\partial C$. The ball with centre $y=\frac{|\zeta|}{\cos\alpha}e$ and radius $|\zeta|\tan\alpha$ is contained in $C$, and $\zeta$ is on its boundary. So the closed ball with centre $\frac12(y+\zeta)$ that has $\zeta$ on its boundary meets $\overline D$ only in
$\zeta$. In both cases {prf:ref}`prop-exterior-ball-barrier` applies.

*Step 2.* Let $g(\zeta)=|\zeta|$ on $\partial D$, and let $u=H_g$ be the Perron solution in $D$. It is harmonic by {prf:ref}`thm-perron-solution-harmonic`, and $|x|\le u(x)\le1$, because the function $|x|$ belongs to $S_g$ ({prf:ref}`prop-subharmonic-properties`(5)). By Step 1 and {prf:ref}`thm-perron-boundary-values` we get a continuous function on $\overline D\setminus\{0\}$, again called $u$, if we set $u(\zeta)=|\zeta|$ for $\zeta\in\partial D\setminus\{0\}$. As $D$ is connected and $u$ is not constant, $u<1$ in $D$ by the strong
maximum principle ({prf:ref}`thm-subharmonic-maximum-principle`(3)). So $c=\max\{u(x):x\in\overline D,\,|x|=\frac12\}$ is less than $1$. Let $q=\max(c,\frac12)$.

*Step 3.* We show $u(x)\to0$ as $x\to0$. The set $D'=\{x\in D:|x|<\frac12\}$ is equal to $\frac12D$, and the function $v(x)=u(x)-q\,u(2x)$ is harmonic and bounded in $D'$. Let $\zeta\in\partial D'\setminus\{0\}$. If $|\zeta|=\frac12$, then $u(2\zeta)=1$ and $v(\zeta)\le c-q\le0$. If $|\zeta|<\frac12$, then $\zeta\in\partial C$, and $v(\zeta)=|\zeta|-2q|\zeta|\le0$. So $v\le0$ in $D'$ by {prf:ref}`thm-subharmonic-maximum-principle`(2). Let
$L=\limsup_{x\to0}u(x)$. The inequality $u(x)\le q\,u(2x)$ gives $L\le qL$, and hence $L=0$.

So $u$, with $u(0)=0$, is continuous on $\overline D$, harmonic in $D$, and $u(x)\ge|x|$. The set $\Omega\cap B(0,\ell)$ is contained in $\ell D$. So the function $u(x/\ell)$ is a barrier of $\Omega\cap B(0,\ell)$ at $0$, and {prf:ref}`prop-barrier-local` gives a barrier of $\Omega$.
:::

:::{prf:corollary} Dirichlet problem on Lipschitz domains
:label: cor-lipschitz-dirichlet-problem

Let $\Omega$ be a bounded Lipschitz domain. Then $\Omega$ has a barrier at every point of $\partial\Omega$. For every continuous function $g$ on $\partial\Omega$ there is exactly one function $u\in C(\overline\Omega)$ that is harmonic in $\Omega$ and equal to $g$ on $\partial\Omega$.
:::

:::{prf:proof}
For $n=1$ we apply {prf:ref}`prop-exterior-ball-barrier`. Let $n\ge2$ and $\xi\in\partial\Omega$. In the coordinates of a Lipschitz chart at $\xi$ we have $\xi=0$, and near $0$ the set $\Omega$ consists of the points $x$ with $x_n>\gamma_0(x')$ for a $K$-Lipschitz function $\gamma_0$ with $\gamma_0(0)=0$. As $\gamma_0(x')\ge-K|x'|$, no point of $\Omega$ near $0$ satisfies $-x_n\ge K|x'|$. This is a cone
condition with $e=-e_n$ and $\tan\alpha=1/K$, where we may assume $K>0$. So {prf:ref}`thm-exterior-cone-barrier` and {prf:ref}`thm-dirichlet-problem-barriers` apply.
:::

:::{prf:theorem} Dirichlet problem in the plane
:label: thm-plane-dirichlet-problem

Let $\Omega$ be a bounded open subset of the plane such that no connected component of $\mathbb{R}^2\setminus\Omega$ consists of a single point. Then the Dirichlet problem on $\Omega$ has a solution for all continuous boundary values.
:::

:::{prf:proof}
By {prf:ref}`thm-weak-barriers` it suffices to find a weak barrier at every point $\xi\in\partial\Omega$. We identify the plane with $\mathbb{C}$ and assume $\xi=0$. As $0\notin\Omega$, there is a connected set $E\subseteq\mathbb{C}\setminus\Omega$ that contains $0$ and a point $k\ne0$. Let $0<\rho<1$ with $\rho\le|k|$, and let $U=\Omega\cap B(0,\rho)$.

We claim that there is a holomorphic function $f$ in $U$ with $e^{f(z)}=z$. It suffices to show that every closed piecewise smooth curve in $U$ has the winding number $0$ around $0$: then $\frac1z$ has a primitive in $U$, and we can choose its constants of integration on the components of $U$ such that $e^f=z$. The winding number of such a curve around the points outside the curve is a locally constant function of the
point. The connected set $E$ does not meet the curve, so the winding numbers around $0$ and $k$ are equal. The curve is contained in the disc $B(0,\rho)$, and $k$ is outside this disc. So the winding number around $k$ is $0$.

We have $\operatorname{Re}f(z)=\log|z|<0$ in $U$. So the function
$$
s(z)=-\operatorname{Re}\frac1{f(z)}=\frac{-\log|z|}{|f(z)|^2}
$$
is positive and harmonic in $U$ ({prf:ref}`prop-harmonic-real-part`). As $|f(z)|\ge|\log|z||$, we have $s(z)\le1/|\log|z||$, which tends to $0$ as $z\to0$. So $s$ is a weak barrier at $0$.
:::

The hypothesis holds for example if the complement of $\Omega$ is connected. In particular it holds for all bounded simply connected open sets in the plane.

## Points without a barrier

:::{prf:proposition} Isolated boundary points
:label: prop-isolated-boundary-point

Let $n\ge2$, and let $\xi$ be an isolated point of $\partial\Omega$. Then $\Omega$ has no barrier at $\xi$. If $g(\xi)=1$ and $g=0$ on $\partial\Omega\setminus\{\xi\}$, then $g$ is continuous on $\partial\Omega$, but there is no function $u\in C(\overline\Omega)$ that is harmonic in $\Omega$ and equal to $g$ on $\partial\Omega$.
:::

:::{prf:proof}
The function $g$ is continuous, since $\xi$ is isolated. Every $v\in S_g$ is bounded and satisfies $v\le0$ on $\partial\Omega\setminus\{\xi\}$, so $v\le0$ in $\Omega$ by {prf:ref}`thm-subharmonic-maximum-principle`(2). Hence $H_g\le0$, and $H_g(x)$ does not tend to $g(\xi)=1$ as $x\to\xi$. So there is no barrier at $\xi$ by {prf:ref}`thm-perron-boundary-values`, and there is no solution $u$ by {prf:ref}`prop-perron-solution-properties`(1).
:::

:::{prf:example} A spine in space
:label: ex-lebesgue-spine

Let $n=3$, let $e$ be a unit vector, and let $J=\{te:0\le t\le1\}$. The function
$$
V(x)=\int_0^1\frac t{|x-te|}\,dt
$$
is a positive harmonic function in $\mathbb{R}^3\setminus J$. It is $4\pi$ times the potential of a mass on $J$ whose density at $te$ is $t$. For $0<t\le1$ we have $V(x)\to\infty$ as $x\to te$. Let $c>0$ and $0<\rho<1$, and let
$$
\Omega=\{x\in\mathbb{R}^3\setminus J:|x|<\rho,\ V(x)<1+c\}.
$$

*The shape of $\Omega$.* Let $0<\alpha<\frac\pi2$. If $x\cdot e\le|x|\cos\alpha$, then $|x-te|\ge t\sin\alpha$, so the integrand is at most $1/\sin\alpha$. For $x\to0$ in this set it tends to $1$ for every $t>0$, so $V(x)\to1$ by dominated convergence. Hence $\Omega$ contains all points $x\ne0$ with $x\cdot e\le|x|\cos\alpha$ that are sufficiently close to $0$, and $0\in\partial\Omega$. This holds for every $\alpha$. So near $0$ the complement of $\Omega$ is a spine around the segment $J$ that is thinner
than every cone with vertex $0$.

*There is no barrier at $0$.* The boundary points $\zeta\ne0$ of $\Omega$ do not belong to $J$. They satisfy $V(\zeta)\le1+c$, with equality if $|\zeta|<\rho$. Let $g=V$ on $\partial\Omega\setminus\{0\}$ and $g(0)=1+c$. This is a continuous function on $\partial\Omega$, since $g=1+c$ near $0$. Let $v\in S_g$. The function $v-V$ is subharmonic and bounded in $\Omega$, and its upper limit at each point $\zeta\in\partial\Omega\setminus\{0\}$ is at most $0$. So $v\le V$ by
{prf:ref}`thm-subharmonic-maximum-principle`(2). Hence $H_g\le V$ in $\Omega$. For $x=-re$ with $r\to0$ we have $H_g(x)\le V(x)\to1<1+c=g(0)$. So $H_g$ does not have the boundary value $g(0)$ at $0$. By {prf:ref}`thm-perron-boundary-values` there is no barrier at $0$, and by {prf:ref}`prop-perron-solution-properties`(1) the Dirichlet problem on $\Omega$ with the boundary values $g$ has no solution.
:::

% history

Barriers are older than Perron's method. In 1890 Poincaré constructed the potential of a conductor
by sweeping out electric charges. To find its values at the boundary he compared it with the
potential of a ball that lies in the conductor and touches the boundary at the given point, and he
treated the vertices of circular cones by scaling {cite:p}`Poincare1890`. Lebesgue credits the
general criterion with exterior cones to a paper of Zaremba of 1909 {cite:p}`Lebesgue1924`. The
name *barrier* is in a note of 1912, where Lebesgue proved that repeated means over discs converge
to the solution of the Dirichlet problem if there is one {cite:p}`Lebesgue1912`.

Kellogg reports that Zaremba was the first to point out that the Dirichlet problem cannot be
solved on every region {cite:p}`Kellogg1929`. Zaremba's paper of 1911 has the example of the
punctured disc {cite:p}`Zaremba1911`. {prf:ref}`ex-lebesgue-spine` is due to Lebesgue, who gave it
in a short note in 1913. There he recalls that he had solved the problem for all bounded plane
domains in which every boundary point lies in a continuum of boundary points
{cite:p}`Lebesgue1913`.

Perron published his method in 1923, for the plane {cite:p}`Perron1923`. He worked with upper
functions and their infimum. In 1924 Lebesgue stated that the solution takes the given value at a
boundary point, for all continuous boundary values, if and only if there is a barrier at this
point {cite:p}`Lebesgue1924`. In the same year Wiener found a criterion in terms of the capacities
of parts of the complement {cite:p}`Wiener1924`. The book of Kellogg has a proof of it
{cite:p}`Kellogg1929`.

In 1925 Radó and Riesz gave a shorter proof that Perron's infimum is harmonic
{cite:p}`RadoRiesz1925`. They used superharmonic functions, a countable dense set, and Harnack's
convergence theorem, and the proof of {prf:ref}`thm-perron-solution-harmonic` is theirs.

The other statements follow the book of Gilbarg and Trudinger {cite:p}`GilbargTrudinger2001`. The
proof of the criterion with exterior cones, by scaling, is from the book of Axler, Bourdon, and
Ramey {cite:p}`AxlerBourdonRamey2001`.

% formalisation-note

The results are formalised in Tau Ceti, in the files `Basic.lean`, `Barrier.lean`, `WeakBarrier.lean`, `ExteriorCone.lean`, `Continuum.lean`, and `LebesgueSpine.lean` of the folder `TauCeti/Analysis/PDE/Perron`, and in the file `TauCeti/Analysis/InnerProductSpace/Harmonic/Subharmonic.lean` (by the Tau Ceti contributors). There the barrier for a cone is an explicit function, and the proof
of {prf:ref}`thm-weak-barriers` uses a similar comparison function.
