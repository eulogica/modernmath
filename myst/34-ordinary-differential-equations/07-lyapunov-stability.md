(sec-stability-of-equilibria)=
# Stability of equilibria

An equilibrium of a differential equation is stable if every solution that starts near it stays near it for all later times. For example,
a pendulum with friction has two positions of rest: it returns to the lower one after a small push, so that position is stable, and it
leaves the upper one, which is unstable.

There are two methods to prove stability without solving the equation. The first one looks for a function that does not increase along the
solutions, as the energy of the pendulum. The second one replaces the equation near the equilibrium by a linear one. If all eigenvalues of
the linear equation have negative real parts, the solutions of the original equation near the equilibrium tend to it exponentially fast,
and one eigenvalue with a positive real part makes it unstable. The first method also shows which solutions tend to the equilibrium.

This page contains the following statements.

- {prf:ref}`def-stability-of-equilibria`: equilibria, forward invariant sets, the kinds of stability, and the basin of attraction.
- {prf:ref}`prop-basin-of-attraction`: the basin is open, connected, and invariant.
- {prf:ref}`prop-stability-of-linear-systems`: the stability of linear systems.
- {prf:ref}`def-lyapunov-function` and {prf:ref}`prop-sublevel-sets-forward-invariant`: Lyapunov functions, and forward invariant sublevel
  sets.
- {prf:ref}`thm-lasalle-invariance-principle`: LaSalle's invariance principle.
- {prf:ref}`thm-lyapunov-stability-theorem` and {prf:ref}`cor-estimate-of-the-basin`: stability and global stability by Lyapunov
  functions, and an estimate of the basin.
- {prf:ref}`thm-lyapunov-matrix-equation`: Lyapunov's matrix equation.
- {prf:ref}`thm-chetaev-instability`: Chetaev's instability theorem.
- {prf:ref}`thm-stability-by-linearisation`: stability and instability by linearisation.
- {prf:ref}`ex-critical-cases-of-stability` and {prf:ref}`ex-pendulum-with-friction`: cases in which the linearisation does not decide,
  and the pendulum.

**Conventions.** On this page $O\subseteq\mathbb{R}^n$ is an open set and $f\colon O\to\mathbb{R}^n$ is locally Lipschitz. For $x\in O$
let $t\mapsto\varphi_t(x)$ be the maximal solution of $x'=f(x)$ with $\varphi_0(x)=x$, and let $J(x)$ be its open interval
({prf:ref}`cor-flow-of-an-autonomous-equation`). We write $|x|$ for the Euclidean norm, $\langle x,y\rangle$ for the inner product, and
$\overline{B}(x,r)$ for the closed ball.

## Stable equilibria

:::{prf:definition} Equilibrium, stability, basin of attraction
:label: def-stability-of-equilibria

A point $x_*\in O$ is an *equilibrium* of $x'=f(x)$ if $f(x_*)=0$, that is, if $\varphi_t(x_*)=x_*$ for all $t$. A set $S\subseteq O$ is
*forward invariant* if $[0,\infty)\subseteq J(x)$ and $\varphi_t(x)\in S$ for all $x\in S$ and $t\ge0$. Let $x_*\in O$ be an equilibrium.

1. The equilibrium is *stable* if every neighbourhood $U\subseteq O$ of $x_*$ contains a neighbourhood $V$ of $x_*$ such that
   $[0,\infty)\subseteq J(x)$ and $\varphi_t(x)\in U$ for all $x\in V$ and $t\ge0$. Otherwise it is *unstable*.
1. The *basin of attraction* of $x_*$ is the set of all $x\in O$ with $[0,\infty)\subseteq J(x)$ and $\varphi_t(x)\to x_*$ as
   $t\to\infty$.
1. The equilibrium is *asymptotically stable* if it is stable and its basin of attraction is a neighbourhood of $x_*$. It is *globally
   asymptotically stable* if it is stable and its basin of attraction is $O$.
1. The equilibrium is *exponentially stable* if there are $r>0$, $C\ge1$, and $c>0$ such that for all $x\in O$ with $|x-x_*|\le r$ we have
   $[0,\infty)\subseteq J(x)$ and

   $$
   |\varphi_t(x)-x_*|\le Ce^{-ct}|x-x_*|\qquad\text{for all }t\ge0.
   $$
:::

An exponentially stable equilibrium is asymptotically stable. In an example with only one variable, the equilibrium $0$ of $x'=x(x-1)$ is
asymptotically stable with the basin $(-\infty,1)$, and the equilibrium $1$ is unstable.

:::{prf:proposition} Basin of attraction
:label: prop-basin-of-attraction

Let $x_*$ be an asymptotically stable equilibrium with the basin of attraction $B$.

1. The set $B$ is open and connected, and $\varphi_t(x)\in B$ for all $x\in B$ and $t\in J(x)$.
1. Let $K\subseteq B$ be compact. For every neighbourhood $U$ of $x_*$ there is $T\ge0$ with $\varphi_t(x)\in U$ for all $x\in K$ and
   $t\ge T$.
:::

:::{prf:proof}
Let $U\subseteq B$ be a neighbourhood of $x_*$. Since $x_*$ is stable, there is an open ball $V\subseteq U$ about $x_*$ with
$\varphi_t(V)\subseteq U$ for all $t\ge0$. Let $x\in B$. There is $T_x\ge0$ with $\varphi_{T_x}(x)\in V$. By
{prf:ref}`cor-flow-of-an-autonomous-equation`(1) there is an open neighbourhood $N_x$ of $x$ such that $T_x\in J(y)$ and
$\varphi_{T_x}(y)\in V$ for all $y\in N_x$. For these $y$ we have $\varphi_t(y)=\varphi_{t-T_x}(\varphi_{T_x}(y))$ for $t\ge T_x$. So
$y\in B$, and $\varphi_t(y)\in U$ for all $t\ge T_x$.

(1) The set $B$ is open, since $N_x\subseteq B$. The formula $\varphi_s(\varphi_t(x))=\varphi_{s+t}(x)$ shows that $\varphi_t(x)\in B$ for
$t\in J(x)$. The set $\{\varphi_t(x):0\le t\le T_x\}\cup V$ is a connected subset of $B$ that contains $x$ and $x_*$. So $B$ is connected.

(2) We can suppose that $U\subseteq B$. Finitely many of the sets $N_x$ with $x\in K$ cover $K$. Let $T$ be the largest of the
corresponding times $T_x$.
:::

:::{prf:proposition} Stability of linear systems
:label: prop-stability-of-linear-systems

Let $A\in M_n(\mathbb{R})$. For the equilibrium $0$ of $x'=Ax$ the following hold.

1. It is stable if and only if no eigenvalue of $A$ has a positive real part and for every eigenvalue with the real part $0$ the geometric
   and the algebraic multiplicity agree.
1. It is asymptotically stable if and only if all eigenvalues of $A$ have negative real parts. In this case it is exponentially stable and
   globally asymptotically stable.
:::

:::{prf:proof}
The solutions are $\varphi_t(x)=e^{tA}x$ for $t\in\mathbb{R}$, by {prf:ref}`prop-commuting-coefficients-propagator`(1).

(1) If $0$ is stable, there is $r>0$ with $|e^{tA}x|\le1$ for all $x$ with $|x|\le r$ and all $t\ge0$. Then all solutions are bounded on
$[0,\infty)$. Conversely let all solutions be bounded on $[0,\infty)$. For the vectors $e_i$ of the standard basis this gives a number $C$
with $|e^{tA}x|\le C|x|$ for all $x$ and $t\ge0$, and $0$ is stable. So (1) is {prf:ref}`thm-growth-of-the-matrix-exponential`(4).

(2) If the basin of $0$ contains a ball about $0$, it is $\mathbb{R}^n$, because the solutions are linear in $x$. So (2) follows from
{prf:ref}`thm-growth-of-the-matrix-exponential`(3).
:::

## Lyapunov functions

:::{prf:definition} Lyapunov function
:label: def-lyapunov-function

Let $W\subseteq O$ be open and let $V\colon W\to\mathbb{R}$ be of class $C^1$. The *derivative of $V$ along the solutions* is the
continuous function

$$
\dot V\colon W\to\mathbb{R},\qquad\dot V(x)=DV(x)f(x)=\sum_{i=1}^n\frac{\partial V}{\partial x_i}(x)f_i(x).
$$

Let $x_*\in W$ be an equilibrium. The function $V$ is a *Lyapunov function* for $x_*$ on $W$ if $V(x)>V(x_*)$ for all $x\in W$ with
$x\ne x_*$ and $\dot V(x)\le0$ for all $x\in W$. It is a *strict Lyapunov function* if moreover $\dot V(x)<0$ for all $x\neq x_*$ in $W$.
:::

By the chain rule $\frac d{dt}V(\varphi_t(x))=\dot V(\varphi_t(x))$ for all $t$ with $\varphi_t(x)\in W$. So one can compute $\dot V$
without knowing the solutions, and $V$ does not increase along a solution as long as the solution stays in a set where $\dot V\le0$.

:::{prf:proposition} Forward invariant sublevel sets
:label: prop-sublevel-sets-forward-invariant

Let $W\subseteq O$ be open, let $V\colon W\to\mathbb{R}$ be of class $C^1$, let $N\subseteq W$ be compact, and let $c\in\mathbb{R}$.
Suppose that $\dot V\le0$ on $N$ and that $V>c$ on the boundary of $N$. Then $S=\{x\in N:V(x)\le c\}$ is compact and forward invariant.
:::

:::{prf:proof}
The set $S$ is closed in $N$, so it is compact, and it is contained in the interior of $N$. Let $x\in S$ and let $\beta$ be the upper end
of $J(x)$. Suppose that there is $t\in[0,\beta)$ with $\varphi_t(x)\notin S$, and let $t_0$ be the infimum of all these $t$. Then
$\varphi_{t_0}(x)\in S$, because $S$ is closed, and $x\in S$. So $\varphi_{t_0}(x)$ is in the interior of $N$, and there is
$\varepsilon>0$ with $\varphi_t(x)\in N$ for $t_0\le t\le t_0+\varepsilon$. On this interval $t\mapsto V(\varphi_t(x))$ is decreasing, so
its values are at most $c$. This contradicts the choice of $t_0$. Hence $\varphi_t(x)\in S$ for all $t\in[0,\beta)$, and $\beta=\infty$ by
{prf:ref}`thm-solutions-leave-compact-sets`(3).
:::

:::{prf:theorem} LaSalle's invariance principle
:label: thm-lasalle-invariance-principle

Let $S\subseteq O$ be compact, nonempty, and forward invariant, and let $V\colon W\to\mathbb{R}$ be a function of class $C^1$ on an open
set $W$ with $S\subseteq W\subseteq O$ and $\dot V\le0$ on $S$. Let $M$ be the set of all $x\in S$ with $J(x)=\mathbb{R}$ such that

$$
\varphi_t(x)\in S\quad\text{and}\quad\dot V(\varphi_t(x))=0\qquad\text{for all }t\in\mathbb{R}.
$$

Then $M$ is nonempty and compact. For every $x\in S$ the omega-limit set $\omega(x)$ is contained in $M$, the function $V$ is constant on
$\omega(x)$, and the distance of $\varphi_t(x)$ from $M$ tends to $0$ as $t\to\infty$. In particular, if $M$ consists of one point, then
all solutions that start in $S$ tend to it.
:::

:::{prf:proof}
By {prf:ref}`cor-flow-of-an-autonomous-equation`(3) the maps $\varphi_t$ with $t\ge0$ are a semiflow on $S$. Let $x\in S$ and
$L=\omega(x)$. By {prf:ref}`thm-limit-set-of-a-trajectory-in-a-compact-set` the set $L$ is nonempty, it is contained in $S$, and
$\varphi_t(L)=L$ for all $t\ge0$. Let $y\in L$ and $t\ge0$. There is $z\in L$ with $\varphi_t(z)=y$. So $-t\in J(y)$ and
$\varphi_{-t}(y)=z\in L$. Hence $J(y)=\mathbb{R}$, and $\varphi_t(y)\in L$ for all $t\in\mathbb{R}$.

The function $t\mapsto V(\varphi_t(x))$ is decreasing on $[0,\infty)$, and it is bounded from below, because $V$ is bounded on $S$. Let
$a$ be its limit. Every point of $L$ is the limit of a sequence $\varphi_{t_k}(x)$ with $t_k\to\infty$. So $V=a$ on $L$. For $y\in L$ the
function $t\mapsto V(\varphi_t(y))$ has the constant value $a$, and its derivative $\dot V(\varphi_t(y))$ is $0$. This shows
$L\subseteq M$. In particular $M\ne\emptyset$. For $\varepsilon>0$ the points whose distance from $M$ is less than $\varepsilon$ form a
neighbourhood of $L$. By {prf:ref}`thm-limit-set-of-a-trajectory-in-a-compact-set`(3) it contains $\varphi_t(x)$ for all large $t$.

It remains to show that $M$ is closed. Let $Z=\{x\in S:\dot V(x)=0\}$, which is a compact set, and let $y_k\in M$ tend to $y$. Then
$y\in S$. For $t\in J(y)$ we have $\varphi_t(y)=\lim_k\varphi_t(y_k)\in Z$. So the solution through $y$ stays in the compact set $Z$, and
$J(y)=\mathbb{R}$ by {prf:ref}`thm-solutions-leave-compact-sets`. Hence $y\in M$.
:::

The set $M$ is the largest subset of $\{x\in S:\dot V(x)=0\}$ that is a union of complete orbits. To find it, one looks for the solutions
that stay in the set $\dot V=0$ for all times.

:::{prf:theorem} Lyapunov's stability theorem
:label: thm-lyapunov-stability-theorem

Let $V\colon W\to\mathbb{R}$ be a Lyapunov function for the equilibrium $x_*$.

1. The equilibrium $x_*$ is stable.
1. Suppose that $x_*$ has a neighbourhood $N\subseteq W$ such that the constant solution $x_*$ is the only solution
   $x\colon\mathbb{R}\to N$ of $x'=f(x)$ with $\dot V(x(t))=0$ for all $t\in\mathbb{R}$. Then $x_*$ is asymptotically stable. In
   particular this holds if $V$ is a strict Lyapunov function.
1. Suppose that $W=O=\mathbb{R}^n$, that the hypothesis of (2) holds with $N=\mathbb{R}^n$, and that $V(x)\to\infty$ as $|x|\to\infty$.
   Then $x_*$ is globally asymptotically stable.
:::

:::{prf:proof}
Let $U\subseteq W$ be a neighbourhood of $x_*$, and let $r>0$ with $\overline{B}(x_*,r)\subseteq U$. On the sphere $|x-x_*|=r$ the
function $V$ has a minimum, and it is greater than $V(x_*)$. Let $c$ be a number between them. By
{prf:ref}`prop-sublevel-sets-forward-invariant` the set

$$
S=\{x\in\overline{B}(x_*,r):V(x)\le c\}
$$

is compact and forward invariant. It is a neighbourhood of $x_*$, because $V(x_*)<c$, and it is contained in $U$. This shows (1). If $V$
is as in (2), we take $U=N$. Then the set $M$ of {prf:ref}`thm-lasalle-invariance-principle` is $\{x_*\}$. So all solutions that start in
$S$ tend to $x_*$. If $V$ is strict, then $\dot V(x)=0$ only for $x=x_*$, and the hypothesis of (2) holds with $N=W$.

(3) Let $x\in\mathbb{R}^n$ and let $c>V(x_*)$ with $c\ge V(x)$. The set $S=\{y\in\mathbb{R}^n:V(y)\le c\}$ is bounded. Let $N$ be a closed
ball about $x_*$ that contains $S$ in its interior. By {prf:ref}`prop-sublevel-sets-forward-invariant` the set $S$ is compact and forward
invariant, and {prf:ref}`thm-lasalle-invariance-principle` shows that $\varphi_t(x)\to x_*$ as $t\to\infty$.
:::

:::{prf:corollary} Estimate of the basin
:label: cor-estimate-of-the-basin

Let $V\colon W\to\mathbb{R}$ be of class $C^1$ on an open set $W\subseteq O$, let $N\subseteq W$ be compact, and let $c\in\mathbb{R}$ such
that $\dot V\le0$ on $N$ and $V>c$ on the boundary of $N$. Let $S=\{x\in N:V(x)\le c\}$, and suppose that $x_*\in S$ is an equilibrium and
that no other solution $x\colon\mathbb{R}\to S$ of $x'=f(x)$ satisfies $\dot V(x(t))=0$ for all $t\in\mathbb{R}$. Then $S$ is contained in
the basin of attraction of $x_*$.
:::

:::{prf:proof}
The set $S$ is compact and forward invariant by {prf:ref}`prop-sublevel-sets-forward-invariant`, and the set $M$ of
{prf:ref}`thm-lasalle-invariance-principle` is $\{x_*\}$.
:::

## Linearisation

:::{prf:theorem} Lyapunov's matrix equation
:label: thm-lyapunov-matrix-equation

For $A\in M_n(\mathbb{R})$ the following are equivalent. Positive definite matrices are symmetric here.

1. All eigenvalues of $A$ have negative real parts.
1. There are positive definite matrices $P,Q\in M_n(\mathbb{R})$ with $A^{\mathsf T}P+PA=-Q$.
1. For every positive definite matrix $Q\in M_n(\mathbb{R})$ there is a positive definite matrix $P\in M_n(\mathbb{R})$ with
   $A^{\mathsf T}P+PA=-Q$.

If they hold, then for every $Q\in M_n(\mathbb{R})$ the equation $A^{\mathsf T}P+PA=-Q$ has exactly one solution $P\in M_n(\mathbb{R})$,
namely

$$
P=\int_0^\infty e^{tA^{\mathsf T}}Qe^{tA}\,dt .
$$
:::

:::{prf:proof}
Clearly (3) implies (2). Let $P$ and $Q$ be as in (2), and let $z=x+\mathrm{i}y$ with $x,y\in\mathbb{R}^n$ be an eigenvector for the
eigenvalue $\lambda$ of $A$. Then

$$
2\operatorname{Re}(\lambda)\,z^*Pz=z^*(A^{\mathsf T}P+PA)z=-z^*Qz .
$$

Since $P$ is symmetric, $z^*Pz=x^{\mathsf T}Px+y^{\mathsf T}Py>0$, and in the same way $z^*Qz>0$. So $\operatorname{Re}\lambda<0$, and (1)
holds.

Let (1) hold and let $Q\in M_n(\mathbb{R})$. By {prf:ref}`thm-growth-of-the-matrix-exponential`(3) the norms of $e^{tA}$ and of its
transpose $e^{tA^{\mathsf T}}$ are at most $Ce^{-ct}$ for $t\ge0$, with $C\ge1$ and $c>0$. So the integral exists. Let
$R\in M_n(\mathbb{R})$ and $F_R(t)=e^{tA^{\mathsf T}}Re^{tA}$. Then $F_R'(t)=e^{tA^{\mathsf T}}(A^{\mathsf T}R+RA)e^{tA}$ and $F_R(t)\to0$
as $t\to\infty$, so

$$
\int_0^\infty e^{tA^{\mathsf T}}(A^{\mathsf T}R+RA)e^{tA}\,dt=-R .
$$

If $R$ is a solution, the left-hand side is $-\int_0^\infty e^{tA^{\mathsf T}}Qe^{tA}\,dt$, so $R=P$. Conversely $A^{\mathsf T}$ and $A$
commute with $e^{tA^{\mathsf T}}$ and $e^{tA}$. So for the matrix $P$ of the statement
$A^{\mathsf T}P+PA=\int_0^\infty F_Q'(t)\,dt=-F_Q(0)=-Q$. If $Q$ is positive definite, then $P$ is symmetric, and
$x^{\mathsf T}Px=\int_0^\infty(e^{tA}x)^{\mathsf T}Q(e^{tA}x)\,dt>0$ for $x\ne0$. So (3) holds.
:::

For $Q=1$ the number $x^{\mathsf T}Px$ is the square of the norm $|x|_A$ in {prf:ref}`lem-decreasing-norm-linear-flow`. The function
$x\mapsto x^{\mathsf T}Px$ is a strict Lyapunov function for the equilibrium $0$ of $x'=Ax$.

:::{prf:theorem} Chetaev's instability theorem
:label: thm-chetaev-instability

Let $x_*\in O$ be an equilibrium, let $V\colon W\to\mathbb{R}$ be of class $C^1$ on an open neighbourhood $W\subseteq O$ of $x_*$, and let
$r>0$ with $\overline{B}(x_*,r)\subseteq W$. Suppose that

$$
\dot V(x)>0\qquad\text{for all }x\in G=\{x\in\overline{B}(x_*,r):V(x)>0\}.
$$

1. For every $x\in G$ there is $t\ge0$ in $J(x)$ with $|\varphi_t(x)-x_*|=r$.
1. If every neighbourhood of $x_*$ contains a point of $G$, then $x_*$ is unstable.
:::

:::{prf:proof}
(1) Let $x\in G$ and $a=V(x)>0$. Suppose that $|\varphi_t(x)-x_*|\neq r$ for all $t\ge0$ in $J(x)$. Then these points stay in the open
ball of radius $r$ about $x_*$, and $[0,\infty)\subseteq J(x)$ by {prf:ref}`thm-solutions-leave-compact-sets`(3). We claim that
$V(\varphi_t(x))\ge a$ for all $t\ge0$. Otherwise let $t_0$ be the infimum of the times $t\ge0$ with $V(\varphi_t(x))<a$. Then
$V(\varphi_{t_0}(x))=a>0$, so $\dot V(\varphi_t(x))>0$ for all $t$ in a neighbourhood of $t_0$, and $V(\varphi_t(x))\ge a$ for $t\ge t_0$
near $t_0$. This is a contradiction. So $\varphi_t(x)$ is for all $t\ge0$ in the compact set $K=\{y\in\overline{B}(x_*,r):V(y)\ge a\}$. On
$K$ the function $\dot V$ has a minimum $\gamma>0$. Hence $V(\varphi_t(x))\ge a+\gamma t$ for all $t\ge0$, but $V$ is bounded on $K$. This
is a contradiction.

(2) By (1) no neighbourhood of $x_*$ is as in {prf:ref}`def-stability-of-equilibria`(1) for the open ball $U$ of radius $r$ about $x_*$.
:::

:::{prf:theorem} Stability by linearisation
:label: thm-stability-by-linearisation

Let $f$ be of class $C^1$, let $x_*\in O$ be an equilibrium of $x'=f(x)$, and let $A=Df(x_*)\in M_n(\mathbb{R})$.

1. The equilibrium $x_*$ is exponentially stable if and only if all eigenvalues of $A$ have negative real parts. In this case let $c>0$ be
   such that all these real parts are less than $-c$. Then there are $r>0$ and $C\ge1$ with

   $$
   |\varphi_t(x)-x_*|\le Ce^{-ct}|x-x_*|\qquad\text{if }|x-x_*|\le r\text{ and }t\ge0.
   $$

1. If $A$ has an eigenvalue with a positive real part, then $x_*$ is unstable.
:::

:::{prf:proof}
We can suppose that $x_*=0$. Let $g(x)=f(x)-Ax$. For every $\varepsilon>0$ there is $\rho>0$ with $\overline{B}(0,\rho)\subseteq O$ and
$|g(x)|\le\varepsilon|x|$ for $|x|\le\rho$. For a symmetric matrix $P$ let $V(x)=x^{\mathsf T}Px$. Then
$\dot V(x)=2x^{\mathsf T}Pf(x)=x^{\mathsf T}(A^{\mathsf T}P+PA)x+2x^{\mathsf T}Pg(x)$, and so

$$
\bigl|\dot V(x)-x^{\mathsf T}(A^{\mathsf T}P+PA)x\bigr|\le2\|P\|\varepsilon|x|^2\qquad\text{for }|x|\le\rho .
$$

In both parts we use this estimate with a suitable matrix $P$.

(1) Let the real parts of all eigenvalues of $A$ be less than $-c$ with $c>0$. By {prf:ref}`thm-lyapunov-matrix-equation` for $A+c$ there
is a positive definite matrix $P$ with $A^{\mathsf T}P+PA=-1-2cP$. Choose $\varepsilon$ with $2\|P\|\varepsilon\le1$. By the estimate
$\dot V\le-2cV\le0$ on $\overline{B}(0,\rho)$. Let $p,q>0$ be the least and the greatest eigenvalue of $P$, so that
$p|x|^2\le V(x)\le q|x|^2$. Then $V>\frac12p\rho^2$ on the sphere $|x|=\rho$. So $S=\{x\in\overline{B}(0,\rho):V(x)\le\frac12p\rho^2\}$ is
forward invariant by {prf:ref}`prop-sublevel-sets-forward-invariant`. There is $r>0$ with $\overline{B}(0,r)\subseteq S$. For $x\in S$ and
$t\ge0$ the derivative of $t\mapsto e^{2ct}V(\varphi_t(x))$ is not positive. Therefore

$$
p|\varphi_t(x)|^2\le V(\varphi_t(x))\le e^{-2ct}V(x)\le q\,e^{-2ct}|x|^2 ,
$$

and the estimate holds with $C=\sqrt{q/p}$.

Conversely let $x_*=0$ be exponentially stable with the constants $r$, $C$, and $c$. By
{prf:ref}`thm-differentiability-of-the-general-solution`(2) the derivative of $\varphi_t$ at $0$ is the solution of $Y'=AY$ with $Y(0)=1$,
that is, $e^{tA}$. For $v\in\mathbb{R}^n$ and small $h>0$ we have $|\varphi_t(hv)|\le Ce^{-ct}h|v|$. We divide by $h$ and let $h\to0$.
This gives $|e^{tA}v|\le Ce^{-ct}|v|$ for all $t\ge0$. By {prf:ref}`thm-growth-of-the-matrix-exponential`(3) all eigenvalues of $A$ have
negative real parts.

(2) Choose $\delta>0$ less than all positive real parts of eigenvalues of $A$. Then $B=A-\delta$ is hyperbolic, and it has an eigenvalue
with a positive real part. By {prf:ref}`prop-stable-and-unstable-subspaces` $\mathbb{R}^n=E^s(B)\oplus E^u(B)$ and $E^u(B)\neq0$. A linear
change of coordinates $y=Tx$ transforms the equation into $y'=Tf(T^{-1}y)$, with the derivative $TAT^{-1}$ at $0$, and $0$ is unstable for
one equation if and only if it is unstable for the other one. So we can suppose that $B$ is a block diagonal matrix with the blocks $B_s$
and $B_u$, where all eigenvalues of $B_s$ and $-B_u$ have negative real parts. If $E^s(B)=0$, the first block is omitted. By
{prf:ref}`thm-lyapunov-matrix-equation` there are positive definite matrices $P_s$ and $P_u$ with $B_s^{\mathsf T}P_s+P_sB_s=-1$ and
$B_u^{\mathsf T}P_u+P_uB_u=1$. Let $P$ be the block diagonal matrix with the blocks $-P_s$ and $P_u$. Then $B^{\mathsf T}P+PB=1$, so
$A^{\mathsf T}P+PA=1+2\delta P$. Choose $\varepsilon$ with $2\|P\|\varepsilon<1$. The estimate gives

$$
\dot V(x)\ge2\delta V(x)+\bigl(1-2\|P\|\varepsilon\bigr)|x|^2\qquad\text{for }|x|\le\rho .
$$

So $\dot V(x)>0$ for all $x$ with $|x|\le\rho$ and $V(x)>0$. Every neighbourhood of $0$ contains a point $x\in E^u(B)$ with $x\neq0$, and
then $V(x)>0$. Hence $0$ is unstable by {prf:ref}`thm-chetaev-instability`.
:::

The theorem does not decide if the largest real part of an eigenvalue of $Df(x_*)$ is $0$. It only says that $x_*$ is not exponentially
stable in this case.

:::{prf:example} Cases in which the linearisation does not decide
:label: ex-critical-cases-of-stability

Let $a\in\mathbb{R}$.

1. The equation $x'=ax^3$ on $\mathbb{R}$ has the linearisation $x'=0$ at $0$. The equilibrium $0$ is asymptotically stable for $a<0$,
   stable but not asymptotically stable for $a=0$, and unstable for $a>0$. It is never exponentially stable.
1. The linearisation at $0$ of the system

   $$
   x'=-y+ax(x^2+y^2),\qquad y'=x+ay(x^2+y^2)
   $$

   has the eigenvalues $\pm\mathrm{i}$. The equilibrium $0$ is asymptotically stable for $a<0$, stable but not asymptotically stable for
   $a=0$, and unstable for $a>0$.
:::

:::{prf:proof}
Let $V(x)=x^2$ in (1), and $V(x,y)=x^2+y^2$ in (2). Then $\dot V=2aV^2$ in both cases. For $a<0$ this is a strict Lyapunov function, and
{prf:ref}`thm-lyapunov-stability-theorem` applies. For $a>0$ {prf:ref}`thm-chetaev-instability` applies. For $a=0$ we have $\dot V=0$. So
$V$ is a Lyapunov function, and $0$ is stable. Since $V$ is constant along the solutions, only the solution $0$ tends to $0$. By
{prf:ref}`thm-stability-by-linearisation`(1) the equilibrium in (1) is not exponentially stable.
:::

For $a<0$ the solutions in (1) are $x(t)=x_0(1-2ax_0^2t)^{-1/2}$. They tend to $0$, but more slowly than $e^{-ct}$ for every $c>0$.

:::{prf:example} The pendulum
:label: ex-pendulum-with-friction

Let $b\ge0$. The angle $\theta$ of a pendulum with the friction coefficient $b$ satisfies, in suitable units, the equation
$\theta''+b\theta'+\sin\theta=0$, that is, the system

$$
\theta'=v,\qquad v'=-bv-\sin\theta .
$$

1. The equilibria are the points $(k\pi,0)$ with $k\in\mathbb{Z}$. They are unstable for odd $k$. For even $k$ they are exponentially
   stable if $b>0$, and stable but not asymptotically stable if $b=0$.
1. For $b>0$ the basin of attraction of $(0,0)$ contains all points $(\theta,v)$ with $|\theta|<\pi$ and $\frac12v^2+1-\cos\theta<2$. In
   particular, the pendulum tends to its lowest position if it is released at rest from any position other than the highest one.
:::

:::{prf:proof}
Let $V(\theta,v)=\frac12v^2+1-\cos\theta$, the energy. Then $\dot V=v(-bv-\sin\theta)+v\sin\theta=-bv^2\le0$.

(1) The zeros of the field are the points $(k\pi,0)$. The derivative of the field at this point is

$$
A=\begin{pmatrix}0&1\\-(-1)^k&-b\end{pmatrix},\qquad\operatorname{tr}A=-b,\qquad\det A=(-1)^k .
$$

By {prf:ref}`thm-trace-determinant-plane` $A$ has a positive eigenvalue if $k$ is odd, and both eigenvalues have negative real parts if
$k$ is even and $b>0$. So these cases follow from {prf:ref}`thm-stability-by-linearisation`. Let $k$ be even and $b=0$. On the set of the
points with $|\theta-k\pi|<2\pi$ the function $V$ is a Lyapunov function for $(k\pi,0)$, so this point is stable. Since $V$ is constant
along the solutions, no other solution that starts in this set tends to $(k\pi,0)$.

(2) Let $0<c<2$, and let $N$ be the rectangle of the points with $|\theta|\le\pi$ and $|v|\le2$. On its boundary $V\ge2>c$. Let
$(\theta,v)\colon\mathbb{R}\to N$ be a solution with $V\le c$ and $\dot V=0$ at all times. Then $v=0$ at all times, so $\sin\theta=0$, and
$\theta\in\{-\pi,0,\pi\}$. Since $V(\pm\pi,0)=2>c$, it is the solution $(0,0)$. By {prf:ref}`cor-estimate-of-the-basin` all points of $N$
with $V\le c$ are in the basin. A point with $|\theta|<\pi$ and $V(\theta,v)<2$ is in $N$, because $|v|<2$, and it satisfies
$V(\theta,v)\le c$ for some $c<2$. If the pendulum is released at rest at the angle $\theta$ with $|\theta|<\pi$, then $V=1-\cos\theta<2$.
:::

% history

Khalil and LaSalle trace the method of functions that decrease along the solutions back to work of Lyapunov from 1892. According to
LaSalle it is a memoir that appeared in Russian and was translated into French in 1907 (Section 4.1 of {cite}`Khalil2002`; p. 520 of
{cite}`LaSalle1960`). LaSalle's paper of 1960 is concerned with the extent of asymptotic stability, that is, with the solutions that tend
to an equilibrium. Its first theorem is the invariance principle for a compact set that solutions do not leave, and it is applied there to
the equations of Liénard and van der Pol (Theorems 1 and 2 of {cite}`LaSalle1960`).

Khalil calls the criterion for global asymptotic stability the Barbashin–Krasovskii theorem. According to him, Barbashin and Krasovskii
also proved the criteria in which $\dot V$ may vanish outside the equilibrium, before the invariance principle was introduced (Theorem 4.2
and Section 4.2 of {cite}`Khalil2002`). The proofs of the invariance principle and of Chetaev's theorem on this page follow his book. He
also proves the instability by linearisation with Chetaev's theorem, and he states that exponential stability is equivalent to the
condition on the eigenvalues (Theorems 4.3 and 4.7, Corollary 4.3 of {cite}`Khalil2002`). Here the converse is derived from the
differentiability of the flow.

The estimate of the basin and the pendulum are taken from the textbook of Hirsch, Smale, and Devaney (Section 9.2 of
{cite}`HirschSmaleDevaney2004`). The examples in which the linearisation does not decide are in the books of Teschl (Section 6.5 of
{cite}`Teschl2012`) and of Ahmad and Ambrosetti (Section 12.5 of {cite}`AhmadAmbrosetti2015`). Teschl's book is cited in the preliminary
version that its author has posted.

% formalisation-note

The linked results are formalised in Tau Ceti by the Tau Ceti contributors. The notions of stability are defined there for vector fields on
a whole normed space and without uniqueness of the solutions, in the file `Analysis/ODE/LyapunovStability/Basic.lean`. The file
`Dynamics/Flow/Lyapunov.lean` has the step of the invariance principle in which the function is constant on the orbits of the limit points.
Symmetric forms that increase along the solutions of a linear system are in the folder `Analysis/InnerProductSpace/LyapunovForm`, the files
`LinearAlgebra/Matrix/SylvesterMap.lean` and `Analysis/Matrix/Exponential/Sylvester.lean` have the equation $AX-XB=C$ for matrices, and the
solutions near a hyperbolic equilibrium are studied in `Analysis/ODE/LyapunovPerron`. No formal version of Lyapunov's stability theorem and
of Chetaev's theorem was found.
