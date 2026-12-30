(sec-karush-kuhn-tucker-conditions)=
# Karush–Kuhn–Tucker conditions

At a minimum of a function $f$ under the constraint $g\le0$ the gradients satisfy $\nabla f+\lambda\nabla g=0$ with a multiplier $\lambda\ge0$ that is $0$ if $g<0$ at this point,
provided that the constraint is not degenerate there. The Karush–Kuhn–Tucker conditions express this for finitely many inequalities and equations. They
extend the method of Lagrange multipliers from equations to inequalities.

For example, the minimum of $\frac12\|x-a\|^2$ on the half-space $x_1\le0$ of $\mathbb{R}^n$ satisfies $x-a+\lambda e_1=0$, $\lambda\ge0$, and $\lambda x_1=0$. If $a_1>0$, then
$\lambda=a_1$ and the first coordinate of $x$ is $0$. If $a_1\le0$, then $\lambda=0$ and $x=a$.

This page contains the following statements.

* {prf:ref}`def-nonlinear-program`: nonlinear programs and convex programs.
* {prf:ref}`def-tangent-cone-and-linearised-cone`: the tangent cone and the linearised cone.
* {prf:ref}`prop-tangent-cone-and-local-minimisers`: the necessary condition in terms of the tangent cone.
* {prf:ref}`def-kkt-multipliers`: Karush–Kuhn–Tucker multipliers.
* {prf:ref}`prop-kkt-multipliers-and-the-linearised-cone`: multipliers exist if and only if $f$ does not decrease on the linearised cone.
* {prf:ref}`def-constraint-qualifications`: constraint qualifications.
* {prf:ref}`prop-dual-form-of-the-mangasarian-fromovitz-condition`: the dual form of the Mangasarian–Fromovitz condition.
* {prf:ref}`lem-curves-in-a-level-set`: curves in the set of solutions of a system of equations.
* {prf:ref}`thm-tangent-cone-under-constraint-qualifications`: conditions under which the two cones are equal.
* {prf:ref}`thm-karush-kuhn-tucker`: the necessity of the Karush–Kuhn–Tucker conditions.
* {prf:ref}`thm-fritz-john-conditions`: necessary conditions without a constraint qualification.
* {prf:ref}`thm-set-of-kkt-multipliers`: when the set of multipliers is bounded.
* {prf:ref}`thm-kkt-conditions-for-convex-programs`: the conditions are sufficient for convex programs.
* {prf:ref}`thm-second-order-kkt-conditions`: necessary and sufficient conditions of the second order.
* {prf:ref}`ex-kkt-conditions-can-fail`: minimisers without multipliers, and the role of curvature.
* {prf:ref}`ex-projection-on-the-simplex`: the projection onto the simplex, and water filling.

We use the gradient $\nabla f(x)$ and the Hessian matrix $\nabla^2f(x)$ of {prf:ref}`def-gradient-on-a-hilbert-space`, and the notation for inequalities between vectors of
[](#sec-linear-inequalities-and-farkas-lemma).

:::{prf:definition} Nonlinear program
:label: def-nonlinear-program

Let $U\subseteq\mathbb{R}^n$ be open, and let $f$, $g_1,\dots,g_m$, and $h_1,\dots,h_p$ be functions of class $C^1$ from $U$ to $\mathbb{R}$, with $m,p\ge0$. The corresponding *nonlinear program* is the
problem to minimise $f(x)$ under the constraints

$$
g_i(x)\le0\quad(1\le i\le m),\qquad h_j(x)=0\quad(1\le j\le p).
$$

The set $S$ of the $x\in U$ that satisfy the constraints is the *feasible set*. A point $\bar x\in S$ is a *minimiser* if $f(\bar x)\le f(x)$ for all $x\in S$, and a *local
minimiser* if this holds for all $x\in S$ in a neighbourhood of $\bar x$. It is a *strict local minimiser* if $f(\bar x)<f(x)$ for all $x\ne\bar x$ in $S$ in a neighbourhood of $\bar x$. For $x\in S$ let $I(x)$ be the set of the *active* indices, that is, of the $i$ with $g_i(x)=0$.

The program is *convex* if $U$ is convex, $f$ and $g_1,\dots,g_m$ are convex, and $h_1,\dots,h_p$ are restrictions of affine functions on $\mathbb{R}^n$.
:::

Throughout, $f$, $g_i$, $h_j$, $U$, and $S$ are as in this definition. The feasible set of a convex program is convex. Linear programs, in which all functions are affine, are
treated on [](#sec-linear-programming-duality).

:::{prf:definition} Tangent cone, linearised cone, and critical cone
:label: def-tangent-cone-and-linearised-cone

Let $x\in S$. The *tangent cone* $T_S(x)$ is the set of all $d\in\mathbb{R}^n$ for which there are $x_k\in S$ and $t_k>0$ with $t_k\to0$ and $(x_k-x)/t_k\to d$. The
*linearised cone* $L(x)$ is the set of all $d\in\mathbb{R}^n$ with

$$
\nabla g_i(x)\cdot d\le0\quad(i\in I(x)),\qquad\nabla h_j(x)\cdot d=0\quad(1\le j\le p).
$$

The *critical cone* $C(x)$ is the set of all $d\in L(x)$ with $\nabla f(x)\cdot d=0$.
:::

The tangent cone depends only on the set $S$, but the linearised cone depends on the functions by which $S$ is described.

:::{prf:proposition} Tangent cone and local minimisers
:label: prop-tangent-cone-and-local-minimisers

Let $x\in S$.

1. The set $T_S(x)$ is closed, contains $0$, and contains $\lambda d$ for all $d\in T_S(x)$ and $\lambda>0$. Moreover $T_S(x)\subseteq L(x)$.
1. If $x$ is a local minimiser of the program, then $\nabla f(x)\cdot d\ge0$ for all $d\in T_S(x)$.
:::

:::{prf:proof}
Clearly $0\in T_S(x)$, and if $(x_k-x)/t_k\to d$, then $(x_k-x)/(t_k/\lambda)\to\lambda d$. Let $d_\nu\in T_S(x)$ with $d_\nu\to d$. For every $\nu\ge1$ there are $x_\nu\in S$ and
$t_\nu\in(0,\frac1\nu)$ with $\|(x_\nu-x)/t_\nu-d_\nu\|<\frac1\nu$. So $(x_\nu-x)/t_\nu\to d$, and $d\in T_S(x)$.

Now let $x_k\in S$, $t_k>0$, $t_k\to0$, and $(x_k-x)/t_k\to d$. If $\varphi\colon U\to\mathbb{R}$ is differentiable at $x$, then
$\varphi(x_k)-\varphi(x)-\nabla\varphi(x)\cdot(x_k-x)$ divided by $\|x_k-x\|$ tends to $0$ along the $k$ with $x_k\ne x$, and $\|x_k-x\|/t_k$ is bounded. Hence

$$
\frac{\varphi(x_k)-\varphi(x)}{t_k}\to\nabla\varphi(x)\cdot d.
$$

For $\varphi=g_i$ with $i\in I(x)$ the left-hand side is $\le0$, and for $\varphi=h_j$ it is $0$. So $d\in L(x)$. If $x$ is a local minimiser, then for $\varphi=f$ the left-hand side is
$\ge0$ for all large $k$, which proves (2).
:::

:::{prf:definition} Karush–Kuhn–Tucker multipliers
:label: def-kkt-multipliers

The *Lagrangian function* of the program is

$$
\ell(x,\lambda,\mu)=f(x)+\sum_{i=1}^m\lambda_ig_i(x)+\sum_{j=1}^p\mu_jh_j(x)\qquad(x\in U,\ \lambda\in\mathbb{R}^m,\ \mu\in\mathbb{R}^p).
$$

Let $x\in S$. A pair $(\lambda,\mu)\in\mathbb{R}^m\times\mathbb{R}^p$ is a pair of *Karush–Kuhn–Tucker multipliers* at $x$ if $\lambda\ge0$, if $\lambda_ig_i(x)=0$ for $1\le i\le m$, and if

$$
\nabla f(x)+\sum_{i=1}^m\lambda_i\nabla g_i(x)+\sum_{j=1}^p\mu_j\nabla h_j(x)=0.
$$

The set of these pairs is denoted by $\Lambda(x)$. The *Karush–Kuhn–Tucker conditions* hold at $x$ if $\Lambda(x)\ne\emptyset$.
:::

The condition $\lambda_ig_i(x)=0$ means that $\lambda_i=0$ for all $i\notin I(x)$. Without inequalities, that is, for $m=0$, the conditions are those of {prf:ref}`thm-lagrange-multipliers`. If
$(\lambda,\mu)\in\Lambda(x)$ and $d\in L(x)$, then

$$
\nabla f(x)\cdot d=-\sum_{i\in I(x)}\lambda_i\,\nabla g_i(x)\cdot d,
$$

and all summands $-\lambda_i\nabla g_i(x)\cdot d$ are $\ge0$. So the critical cone $C(x)$ consists of the $d\in L(x)$ with $\nabla g_i(x)\cdot d=0$ for all $i$ with $\lambda_i>0$.

:::{prf:proposition} Multipliers and the linearised cone
:label: prop-kkt-multipliers-and-the-linearised-cone

Let $x\in S$. There are Karush–Kuhn–Tucker multipliers at $x$ if and only if $\nabla f(x)\cdot d\ge0$ for all $d\in L(x)$.
:::

:::{prf:proof}
The condition says that the inequality $-\nabla f(x)\cdot d\le0$ is a consequence of the system of the inequalities $\nabla g_i(x)\cdot d\le0$ for $i\in I(x)$,
$\nabla h_j(x)\cdot d\le0$, and $-\nabla h_j(x)\cdot d\le0$ in the variable $d$. This system has the solution $0$. By {prf:ref}`cor-affine-farkas-lemma` the condition holds if and only if
there are numbers $\lambda_i,\mu_j^+,\mu_j^-\ge0$ with

$$
-\nabla f(x)=\sum_{i\in I(x)}\lambda_i\nabla g_i(x)+\sum_{j=1}^p(\mu_j^+-\mu_j^-)\nabla h_j(x).
$$

This means that $\Lambda(x)\ne\emptyset$, with $\mu_j=\mu_j^+-\mu_j^-$ and $\lambda_i=0$ for $i\notin I(x)$.
:::

So the conditions hold at a local minimiser $x$ if $T_S(x)=L(x)$. {prf:ref}`ex-kkt-conditions-can-fail` shows that they can fail otherwise. A condition on the constraints that
excludes this is called a constraint qualification.

:::{prf:definition} Constraint qualifications
:label: def-constraint-qualifications

Let $x\in S$.

1. The *linear independence condition* holds at $x$ if the vectors $\nabla g_i(x)$ with $i\in I(x)$ and $\nabla h_1(x),\dots,\nabla h_p(x)$ are linearly independent.
1. The *Mangasarian–Fromovitz condition* holds at $x$ if the vectors $\nabla h_j(x)$ with $1\le j\le p$ are linearly independent and there is $d\in\mathbb{R}^n$ with $\nabla h_j(x)\cdot d=0$ for all $j$ and
   $\nabla g_i(x)\cdot d<0$ for all $i\in I(x)$.
1. The *Abadie condition* holds at $x$ if $T_S(x)=L(x)$.
1. A convex program satisfies the *Slater condition* if there is $x_0\in S$ with $g_i(x_0)<0$ for all $i$.
:::

:::{prf:proposition} Dual form of the Mangasarian–Fromovitz condition
:label: prop-dual-form-of-the-mangasarian-fromovitz-condition

Let $x\in S$.

1. The Mangasarian–Fromovitz condition holds at $x$ if and only if $(0,0)$ is the only pair $(\lambda,\mu)\in\mathbb{R}^m\times\mathbb{R}^p$ with $\lambda\ge0$, $\lambda_i=0$ for all $i\notin I(x)$, and

   $$
   \sum_{i=1}^m\lambda_i\nabla g_i(x)+\sum_{j=1}^p\mu_j\nabla h_j(x)=0.
   $$
1. The linear independence condition implies the Mangasarian–Fromovitz condition.
:::

:::{prf:proof}
(1) Let the condition hold with the vector $d$, and let $(\lambda,\mu)$ be as stated. The inner product of the equation with $d$ is
$\sum_{i\in I(x)}\lambda_i\nabla g_i(x)\cdot d=0$. All factors $\nabla g_i(x)\cdot d$ are negative, so $\lambda=0$. Since the vectors $\nabla h_j(x)$ are linearly independent, also
$\mu=0$.

Conversely, let $(0,0)$ be the only such pair. The pairs with $\lambda=0$ show that the vectors $\nabla h_j(x)$ are linearly independent. Suppose that there is no $d$ with
$\nabla g_i(x)\cdot d<0$ for all $i\in I(x)$ and $\nabla h_j(x)\cdot d=0$ for all $j$. We write the equations as pairs of inequalities. By
{prf:ref}`cor-strict-linear-inequalities`, in which all right-hand sides are $0$, there are numbers $\lambda_i\ge0$ for $i\in I(x)$, not all $0$, and numbers $\mu_j^+,\mu_j^-\ge0$
with $\sum_i\lambda_i\nabla g_i(x)+\sum_j(\mu_j^+-\mu_j^-)\nabla h_j(x)=0$. This contradicts the hypothesis.

(2) If the vectors are linearly independent, then $(0,0)$ is the only pair as in (1).
:::

:::{prf:lemma} Curves in a level set
:label: lem-curves-in-a-level-set

Let $k\in\{1,2\}$, let $h=(h_1,\dots,h_p)\colon U\to\mathbb{R}^p$ be of class $C^k$, let $x\in U$ be a point at which $\nabla h_1(x),\dots,\nabla h_p(x)$ are linearly independent, and let
$d\in\mathbb{R}^n$ with $\nabla h_j(x)\cdot d=0$ for all $j$. Then there are $\varepsilon>0$ and a map $\gamma\colon(-\varepsilon,\varepsilon)\to U$ of class $C^k$ with $\gamma(0)=x$, $\gamma'(0)=d$, and
$h(\gamma(t))=h(x)$ for all $t$.
:::

:::{prf:proof}
Let $B$ be the $p\times n$ matrix with the rows $\nabla h_j(x)$. The matrix $BB^{\mathsf T}$ is invertible, because $BB^{\mathsf T}w=0$ implies $\|B^{\mathsf T}w\|^2=0$, and the rows of $B$ are linearly
independent. For $(t,w)$ in a neighbourhood of $(0,0)$ in $\mathbb{R}\times\mathbb{R}^p$ let $F(t,w)=h(x+td+B^{\mathsf T}w)$. The partial derivatives of $F$ at $(0,0)$ are $Bd=0$ with respect to $t$ and
$BB^{\mathsf T}$ with respect to $w$. By {prf:ref}`thm-implicit-function` there is a map $t\mapsto w(t)$ of class $C^k$ on some interval $(-\varepsilon,\varepsilon)$ with $w(0)=0$,
$F(t,w(t))=F(0,0)=h(x)$, and $w'(0)=-(BB^{\mathsf T})^{-1}Bd=0$. The curve $\gamma(t)=x+td+B^{\mathsf T}w(t)$ has the required properties.
:::

:::{prf:theorem} Tangent cone under a constraint qualification
:label: thm-tangent-cone-under-constraint-qualifications

Let $x\in S$. The Abadie condition $T_S(x)=L(x)$ holds at $x$ in each of the following cases.

1. The Mangasarian–Fromovitz condition holds at $x$, for example because the linear independence condition holds.
1. All functions $h_j$, and all functions $g_i$ with $i\in I(x)$, are restrictions of affine functions.
1. The program is convex and satisfies the Slater condition.
:::

:::{prf:proof}
By {prf:ref}`prop-tangent-cone-and-local-minimisers`(1) we must show that $L(x)\subseteq T_S(x)$. Let $d\in L(x)$. For $i\notin I(x)$ we have $g_i(x)<0$, and so $g_i<0$ in a
neighbourhood of $x$. So only the active inequalities and the equations have to be considered.

(2) For all small $t>0$ the point $x+td$ belongs to $S$, since $h_j(x+td)=t\nabla h_j(x)\cdot d=0$ and $g_i(x+td)=t\nabla g_i(x)\cdot d\le0$ for $i\in I(x)$. So $d\in T_S(x)$.

(1) Let $d_0$ be a vector as in the Mangasarian–Fromovitz condition. For $\varepsilon>0$ let $d_\varepsilon=d+\varepsilon d_0$. Then $\nabla h_j(x)\cdot d_\varepsilon=0$ for all $j$, and
$\nabla g_i(x)\cdot d_\varepsilon<0$ for all $i\in I(x)$. Let $\gamma$ be a curve as in {prf:ref}`lem-curves-in-a-level-set` for $d_\varepsilon$. For $i\in I(x)$ the function $g_i\circ\gamma$
vanishes at $0$ and has the derivative $\nabla g_i(x)\cdot d_\varepsilon<0$ there. So $\gamma(t)\in S$ for all small $t>0$, and
$d_\varepsilon=\lim_{t\to0}(\gamma(t)-x)/t\in T_S(x)$. Since $T_S(x)$ is closed, $d\in T_S(x)$.

(3) Let $x_0$ be as in the Slater condition, let $d_0=x_0-x$, and let $d_\varepsilon=d+\varepsilon d_0$ for $\varepsilon>0$. Since $h_j$ is affine and vanishes at $x$ and at $x_0$, $\nabla h_j(x)\cdot d_0=0$
and $h_j(x+td_\varepsilon)=0$ for all $t$ with $x+td_\varepsilon\in U$. For $i\in I(x)$ we have $\nabla g_i(x)\cdot d_0\le g_i(x_0)-g_i(x)<0$ by
{prf:ref}`thm-first-order-criterion-for-convexity`, and so $\nabla g_i(x)\cdot d_\varepsilon<0$. So $x+td_\varepsilon\in S$ for all small $t>0$, and $d_\varepsilon\in T_S(x)$. Again
$d\in T_S(x)$, because this set is closed.
:::

:::{prf:theorem} Karush–Kuhn–Tucker theorem
:label: thm-karush-kuhn-tucker

Let $\bar x$ be a local minimiser of the nonlinear program, and suppose that the Abadie condition holds at $\bar x$, for example because of one of the conditions in
{prf:ref}`thm-tangent-cone-under-constraint-qualifications`. Then there are $\lambda\in\mathbb{R}^m$ and $\mu\in\mathbb{R}^p$ with $\lambda\ge0$, with $\lambda_ig_i(\bar x)=0$ for $1\le i\le m$, and with

$$
\nabla f(\bar x)+\sum_{i=1}^m\lambda_i\nabla g_i(\bar x)+\sum_{j=1}^p\mu_j\nabla h_j(\bar x)=0.
$$
:::

:::{prf:proof}
By {prf:ref}`prop-tangent-cone-and-local-minimisers`(2), $\nabla f(\bar x)\cdot d\ge0$ for all $d\in T_S(\bar x)=L(\bar x)$. So the claim follows from
{prf:ref}`prop-kkt-multipliers-and-the-linearised-cone`.
:::

:::{prf:theorem} Fritz John conditions
:label: thm-fritz-john-conditions

Let $\bar x$ be a local minimiser of the nonlinear program. Then there are numbers $\lambda_0,\dots,\lambda_m\ge0$ and real numbers $\mu_1,\dots,\mu_p$, not all of them $0$, with $\lambda_ig_i(\bar x)=0$ for $1\le i\le m$ and

$$
\lambda_0\nabla f(\bar x)+\sum_{i=1}^m\lambda_i\nabla g_i(\bar x)+\sum_{j=1}^p\mu_j\nabla h_j(\bar x)=0.
$$
:::

:::{prf:proof}
If the Mangasarian–Fromovitz condition holds at $\bar x$, then we take $\lambda_0=1$ and the multipliers of {prf:ref}`thm-karush-kuhn-tucker`. Otherwise
{prf:ref}`prop-dual-form-of-the-mangasarian-fromovitz-condition`(1) gives such numbers with $\lambda_0=0$.
:::

:::{prf:theorem} The set of multipliers
:label: thm-set-of-kkt-multipliers

Let $x\in S$ with $\Lambda(x)\ne\emptyset$.

1. The set $\Lambda(x)$ is a polyhedron in $\mathbb{R}^m\times\mathbb{R}^p$. It is bounded if and only if the Mangasarian–Fromovitz condition holds at $x$.
1. If the linear independence condition holds at $x$, then $\Lambda(x)$ has exactly one element.

In particular, a local minimiser $\bar x$ satisfies the Mangasarian–Fromovitz condition if and only if $\Lambda(\bar x)$ is nonempty and bounded.
:::

:::{prf:proof}
(1) The set $\Lambda(x)$ is defined by linear equations and the inequalities $\lambda_i\ge0$. By {prf:ref}`prop-recession-cone-of-a-polyhedron` it is bounded if and only if
its recession cone is $\{0\}$, and the recession cone is given by the corresponding homogeneous system. So it is the set of the pairs in
{prf:ref}`prop-dual-form-of-the-mangasarian-fromovitz-condition`(1).

(2) The difference of two elements of $\Lambda(x)$ gives a linear relation between the vectors $\nabla g_i(x)$ with $i\in I(x)$ and $\nabla h_j(x)$. So it is $0$.

For the last claim, $\Lambda(\bar x)\ne\emptyset$ by {prf:ref}`thm-karush-kuhn-tucker` if the Mangasarian–Fromovitz condition holds.
:::

:::{prf:theorem} Sufficiency for convex programs
:label: thm-kkt-conditions-for-convex-programs

Let the program be convex, and let $\bar x\in S$.

1. If the Karush–Kuhn–Tucker conditions hold at $\bar x$, then $\bar x$ is a minimiser of the program.
1. If the program satisfies the Slater condition, or if all functions $g_i$ are restrictions of affine functions, then $\bar x$ is a minimiser if and only if the
   Karush–Kuhn–Tucker conditions hold at $\bar x$.
:::

:::{prf:proof}
(1) Let $(\lambda,\mu)\in\Lambda(\bar x)$. The function $k(x)=\ell(x,\lambda,\mu)$ is convex on $U$, and $\nabla k(\bar x)=0$. So $k(\bar x)\le k(x)$ for all $x\in U$ by
{prf:ref}`thm-first-order-criterion-for-convexity`. For $x\in S$ we obtain

$$
f(\bar x)=k(\bar x)\le k(x)=f(x)+\sum_{i=1}^m\lambda_ig_i(x)\le f(x).
$$

(2) This follows from (1), {prf:ref}`thm-karush-kuhn-tucker`, and {prf:ref}`thm-tangent-cone-under-constraint-qualifications`.
:::

:::{prf:theorem} Conditions of the second order
:label: thm-second-order-kkt-conditions

Let $f$, $g_i$, and $h_j$ be of class $C^2$. Let $\bar x\in S$ and $(\lambda,\mu)\in\Lambda(\bar x)$, and let $H$ be the Hessian matrix at $\bar x$ of the function $x\mapsto\ell(x,\lambda,\mu)$.

1. If $\bar x$ is a local minimiser of the program and the linear independence condition holds at $\bar x$, then $d\cdot Hd\ge0$ for all $d$ in the critical cone $C(\bar x)$.
1. If $d\cdot Hd>0$ for all $d\ne0$ in $C(\bar x)$, then there are $\sigma,r>0$ with

   $$
   f(x)\ge f(\bar x)+\sigma\|x-\bar x\|^2\qquad\text{for all }x\in S\text{ with }\|x-\bar x\|<r.
   $$

   In particular $\bar x$ is a strict local minimiser.
:::

:::{prf:proof}
Let $k(x)=\ell(x,\lambda,\mu)$. Then $k(\bar x)=f(\bar x)$ and $\nabla k(\bar x)=0$, and $k(x)\le f(x)$ for all $x\in S$.

(1) Let $d\in C(\bar x)$, and let $J$ be the set of the $i\in I(\bar x)$ with $\nabla g_i(\bar x)\cdot d=0$. If $\lambda_i>0$, then $i\in J$. The gradients of the functions $g_i$ with $i\in J$ and of
$h_1,\dots,h_p$ at $\bar x$ are linearly independent. By {prf:ref}`lem-curves-in-a-level-set` there is a curve $\gamma$ of class $C^2$ on some interval $(-\varepsilon,\varepsilon)$ with
$\gamma(0)=\bar x$ and $\gamma'(0)=d$ on which all these functions vanish. For $i\in I(\bar x)$ with $i\notin J$ we have $\nabla g_i(\bar x)\cdot d<0$, and so $g_i(\gamma(t))<0$ for all small
$t>0$. For $i\notin I(\bar x)$ this holds as well. So $\gamma(t)\in S$ for all small $t\ge0$, and $f(\gamma(t))\ge f(\bar x)$.

Let $\theta(t)=k(\gamma(t))$. Since $\lambda_i=0$ for $i\notin J$, $\theta(t)=f(\gamma(t))$. So $\theta(t)\ge\theta(0)$ for all small $t\ge0$. By the chain rule and $\nabla k(\bar x)=0$ we have $\theta'(0)=0$ and

$$
\theta''(0)=d\cdot Hd+\nabla k(\bar x)\cdot\gamma''(0)=d\cdot Hd.
$$

By {prf:ref}`thm-taylor-peano`, $(\theta(t)-\theta(0))/t^2\to\frac12\theta''(0)$ for $t\to0$, and so $\theta''(0)\ge0$.

(2) Suppose that the claim is false. Then for every $\nu\ge1$ there is $x_\nu\in S$ with $0<\|x_\nu-\bar x\|<\frac1\nu$ and $f(x_\nu)<f(\bar x)+\frac1\nu t_\nu^2$, where $t_\nu=\|x_\nu-\bar x\|$. The vectors
$d_\nu=(x_\nu-\bar x)/t_\nu$ have the norm $1$. After passing to a subsequence we may assume that they converge to a vector $d$ with $\|d\|=1$. Then
$d\in T_S(\bar x)\subseteq L(\bar x)$. Since $f$ is differentiable at $\bar x$, $\nabla f(\bar x)\cdot d$ is the limit of $(f(x_\nu)-f(\bar x))/t_\nu<\frac1\nu t_\nu$, and so it is $\le0$. On the other hand,
$\nabla f(\bar x)\cdot d=-\sum_{i\in I(\bar x)}\lambda_i\nabla g_i(\bar x)\cdot d\ge0$. So $d\in C(\bar x)$.

For large $\nu$ {prf:ref}`thm-taylor-lagrange` for $k$ on the segment from $\bar x$ to $x_\nu$ gives a point $z_\nu$ on this segment with

$$
\tfrac12t_\nu^2\,d_\nu\cdot\nabla^2k(z_\nu)d_\nu=k(x_\nu)-k(\bar x)\le f(x_\nu)-f(\bar x)<\tfrac1\nu t_\nu^2 .
$$

We divide by $t_\nu^2$. For $\nu\to\infty$ we obtain $\frac12d\cdot Hd\le0$, a contradiction.
:::

:::{prf:example} Minimisers without multipliers, and curvature
:label: ex-kkt-conditions-can-fail

The hypotheses of the theorems cannot be omitted, and the functions $g_i$ matter in the conditions of the second order.

1. Minimise $-x_1$ on $\mathbb{R}^2$ under the constraints $x_2-(1-x_1)^3\le0$ and $-x_2\le0$. The feasible points satisfy $x_1\le1$, and so $\bar x=(1,0)$ is the only minimiser. The gradients of
   $f$, $g_1$, and $g_2$ at $\bar x$ are $(-1,0)$, $(0,1)$, and $(0,-1)$. So there are no Karush–Kuhn–Tucker multipliers. The conditions of
   {prf:ref}`thm-fritz-john-conditions` hold with $\lambda_0=0$ and $\lambda_1=\lambda_2=1$. The linearised cone is the line $d_2=0$, and the tangent cone is the half-line of the $d$ with $d_1\le0$ and
   $d_2=0$.
1. Minimise $x$ on $\mathbb{R}$ under the constraints $x\le0$ and $-x\le0$. The only feasible point is $0$. The constraints are affine, and the multipliers are the pairs
   $(\lambda_1,\lambda_1+1)$ with $\lambda_1\ge0$. They form an unbounded set. So the Mangasarian–Fromovitz condition does not hold at $0$. If the same feasible set is described by the single constraint
   $x^2\le0$, then there are no multipliers.
1. Let $\kappa\in\mathbb{R}$. Minimise $x_2$ on $\mathbb{R}^2$ under the constraint $\kappa x_1^2-x_2\le0$. At $0$ the linear independence condition holds, the multiplier is $1$, and the Lagrangian function is
   $\kappa x_1^2$. The critical cone is the line $d_2=0$. So the condition in {prf:ref}`thm-second-order-kkt-conditions`(1) is $\kappa\ge0$, and the condition in part (2) is $\kappa>0$. In fact $0$ is a local minimiser if and only if $\kappa\ge0$, and it is a strict one if and only if $\kappa>0$. The Hessian matrix of $f$
   itself is $0$. It is the curvature of the constraint that matters.
:::

:::{prf:example} Projection onto the simplex, and water filling
:label: ex-projection-on-the-simplex

Let $n\ge1$, and let $\Delta$ be the set of the $x\in\mathbb{R}^n$ with $x\ge0$ and $\sum_ix_i=1$. We consider convex programs with the feasible set $\Delta$. All constraints are affine, so by
{prf:ref}`thm-kkt-conditions-for-convex-programs` the minimisers are the points at which the Karush–Kuhn–Tucker conditions hold. Let $\lambda_i$ be the multiplier of $-x_i\le0$, and let $\mu$ be
the multiplier of $\sum_ix_i-1=0$.

1. Let $a\in\mathbb{R}^n$. The point of $\Delta$ that is nearest to $a$ is the minimiser of $\frac12\|x-a\|^2$. The conditions are $x_i-a_i-\lambda_i+\mu=0$, $\lambda_i\ge0$, and $\lambda_ix_i=0$. If $x_i>0$, then
   $x_i=a_i-\mu$, and if $x_i=0$, then $a_i-\mu=-\lambda_i\le0$. So

   $$
   x_i=\max\{a_i-\mu,0\}\quad(1\le i\le n),\qquad\sum_{i=1}^n\max\{a_i-\mu,0\}=1.
   $$

   The sum is a continuous function of $\mu$ that decreases strictly from $\infty$ to $0$ on the interval of the $\mu\le\max_ia_i$. So there is exactly one such $\mu$. For $a=(1,\frac12,-1)$ we find
   $\mu=\frac14$ and $x=(\frac34,\frac14,0)$.
1. Let $\alpha_1,\dots,\alpha_n>0$, and minimise $-\sum_i\log(\alpha_i+x_i)$ on $\Delta$. This function is convex on the open set of the $x$ with $x_i>-\alpha_i$ for all $i$. The conditions are
   $-(\alpha_i+x_i)^{-1}-\lambda_i+\mu=0$, $\lambda_i\ge0$, and $\lambda_ix_i=0$. They imply that $\mu>0$. As in (1) we obtain

   $$
   x_i=\max\{\mu^{-1}-\alpha_i,0\}\quad(1\le i\le n),\qquad\sum_{i=1}^n\max\{\mu^{-1}-\alpha_i,0\}=1.
   $$

   One can think of a vessel whose bottom has the height $\alpha_i$ above the $i$th of $n$ intervals of length $1$. If one unit of water is filled in, it rises to the level $\mu^{-1}$, and $x_i$ is its depth above the $i$th interval.
:::

% history

Kuhn and Tucker published their theorem in 1951 in a paper with the title “Nonlinear programming”
{cite:p}`KuhnTucker1951`. They considered the maximum of a function on a set of points with
nonnegative coordinates that is given by inequalities, introduced the term constraint
qualification, showed by the example of {prf:ref}`ex-kkt-conditions-can-fail`(1) that such a
condition is needed, and deduced the necessary conditions from Farkas's lemma (pp. 483–484 of
{cite}`KuhnTucker1951`). They also proved that the conditions are sufficient for concave
functions, and that they are equivalent to a saddle point property of the Lagrangian function
(Theorems 2 and 3 of {cite}`KuhnTucker1951`).

The same necessary conditions, under a similar qualification, are in the master's thesis of Karush
of 1939, which was not published. Its content is described by Kjeldsen (pp. 336–337 of
{cite}`Kjeldsen2000`) and by Cottle, according to whom it also treats conditions of the second
order (pp. 257–258 of {cite}`Cottle2012`). Kjeldsen describes as well the paper of John of 1948,
which contains the conditions of {prf:ref}`thm-fritz-john-conditions` for inequalities (pp.
339–340 of {cite}`Kjeldsen2000`). According to Cottle the thesis of Karush contains this theorem
as well (p. 258 of {cite}`Cottle2012`); in the form that Kjeldsen quotes, nothing is said about
the signs of the multipliers (p. 336 of {cite}`Kjeldsen2000`). The name of Karush was added to the
theorem of Kuhn and Tucker only later {cite:p}`Cottle2012`.

Bertsekas and Ozdaglar compare the constraint qualifications. They attribute the condition of
{prf:ref}`def-constraint-qualifications`(2) to Mangasarian and Fromovitz, and for programs without
equations to Arrow, Hurwicz, and Uzawa (pp. 290–291 of {cite}`BertsekasOzdaglar2002`), and they
attribute to Gauvin the result that it holds if and only if the set of multipliers is nonempty and
compact (p. 318 of {cite}`BertsekasOzdaglar2002`). They prove a stronger form of the Fritz John
conditions, from which the existence of multipliers follows under many qualifications (Proposition
2.1 of {cite}`BertsekasOzdaglar2002`). Behling, Haeser, Ramos, and Viana describe the conditions
of the second order. Under the Mangasarian–Fromovitz condition there is for every $d$ in the
critical cone a multiplier for which the inequality of {prf:ref}`thm-second-order-kkt-conditions`(1)
holds, and it may depend on $d$ (Theorem 2.1, p. 4 of {cite}`BehlingHaeserRamosViana2018`). Under
the linear independence condition there is only one multiplier. The survey of Pacaud, a preprint
that has not been refereed, contains these conditions with their consequences for the dependence
of the solutions on parameters (Section 2 of {cite}`Pacaud2025`). The convex case is a part of the duality theory of convex optimization
(Chapter 5 of {cite}`BoydVandenberghe2004`; Section 27.5 of {cite}`BauschkeCombettes2017`).

% formalisation-note

In the directory `Mathlib/Analysis/Calculus` of Mathlib the tangent cone is defined in `TangentCone/Defs.lean` (by Sébastien Gouëzel), and the necessary condition of
{prf:ref}`prop-tangent-cone-and-local-minimisers`(2) is in `LocalExtr/Basic.lean` (by Yury Kudryashov). Mathlib treats equations as constraints, by the method of
Lagrange multipliers. The Karush–Kuhn–Tucker conditions were not found there at this commit.

They are in the library Tau Ceti (by the Tau Ceti contributors), in the directory `TauCeti/Analysis/Optimization/NonlinearProgramming`: the linearised cone and the critical cone are in
`LinearizedCone.lean`, the multipliers in `KKTMultiplier.lean`, the definitions of the conditions on the constraints in `ConstraintQualification.lean`, their
consequence for the tangent cone in `MangasarianFromovitz.lean`, the Fritz John conditions in `FritzJohn.lean`, the set of multipliers in `Gauvin.lean`, and the
sufficient condition of the second order in `SecondOrderSufficient.lean`. The functions are defined on a whole normed space, which for some of the theorems is complete, and they are differentiable only as far as it is needed. The
sufficiency of the conditions for convex programs is in `TauCeti/Analysis/Convex/KKT.lean`, with subgradients. The curves of {prf:ref}`lem-curves-in-a-level-set` are in
`TauCeti/Analysis/Calculus/TangentCone/LevelSet.lean`, for maps between Banach spaces. The Slater condition and the necessary condition of the second order were not found in
either library.
