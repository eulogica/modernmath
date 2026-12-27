(sec-dirichlet-problem-holder-spaces)=
# The Dirichlet problem in Hölder spaces

Let $\Omega\subseteq\mathbb{R}^n$ be a bounded open set, and let $L$ be an elliptic operator in non-divergence form whose coefficients are Hölder continuous with an exponent $\alpha\in(0,1)$. In this page we solve the Dirichlet problem
$$
Lu=f\ \text{ in }\Omega,\qquad u=g\ \text{ on }\partial\Omega
$$
by functions $u$ with continuous second derivatives. If the coefficient $c$ of $u$ is nonnegative and $\partial\Omega$ is of class $C^{2,\alpha}$, then there is exactly one solution in $C^{2,\alpha}(\overline\Omega)$ for all $f\in C^{0,\alpha}(\overline\Omega)$ and $g\in C^{2,\alpha}(\overline\Omega)$. The condition on $c$ cannot be left out. For example, let $\Omega=(0,\pi)$ and $Lu=-u''-u$. Then $L\sin=0$, so the solutions are not unique. If $Lu=f$ and $u(0)=u(\pi)=0$, then two integrations by parts give $\int_0^\pi f(x)\sin x\,dx=0$, so there is no solution for $f=1$.

For the Laplace operator the theorem follows from the regularity of weak solutions. The Schauder estimates allow us to pass from the Laplace operator to $L$ along a segment of operators.

This page contains:

* the regularity of weak solutions in $C^{2,\alpha}(\overline\Omega)$ ({prf:ref}`prop-weak-solution-c2-alpha`) and Kellogg's theorem on the Laplace operator ({prf:ref}`thm-kellogg`);
* the method of continuity ({prf:ref}`thm-method-of-continuity`) and the solution of the Dirichlet problem for $c\ge0$ ({prf:ref}`thm-dirichlet-problem-holder`);
* the regularity of classical solutions up to the boundary ({prf:ref}`cor-classical-solution-boundary-regularity`), the Fredholm alternative without the condition $c\ge0$ ({prf:ref}`thm-dirichlet-fredholm-holder`), and continuous boundary values ({prf:ref}`thm-dirichlet-holder-continuous-data`);
* Poisson's equation with locally Hölder continuous $f$ on more general sets ({prf:ref}`cor-poisson-dirichlet-holder`).

**Conventions.** The conventions of [](#sec-schauder-estimates) are in force. So $0<\alpha<1$, the set $\Omega\subseteq\mathbb{R}^n$ is open and not empty, and
$$
Lu=-\sum_{i,j=1}^na_{ij}\,\partial_{ij}u+b\cdot\nabla u+cu
$$
with $A(x)\xi\cdot\xi\ge\lambda|\xi|^2$ for all $x\in\Omega$ and $\xi\in\mathbb{R}^n$, where $\lambda>0$ is a constant. Let $\Omega$ be bounded with a boundary of class $C^{2,\alpha}$. Then $\Omega$ is a Lipschitz domain, and the functions in $C^{k,\alpha}(\overline\Omega)$ and their derivatives of orders at most $k$ have continuous extensions to $\overline\Omega$. Let
$$
X=\{u\in C^{2,\alpha}(\overline\Omega):u=0\text{ on }\partial\Omega\},\qquad Y=C^{0,\alpha}(\overline\Omega).
$$
These are Banach spaces, because $C^{2,\alpha}(\overline\Omega)$ and $C^{0,\alpha}(\overline\Omega)$ are complete ({prf:ref}`prop-holder-space-basic`(1)) and $X$ is closed. If the coefficients of $L$ belong to $C^{0,\alpha}(\overline\Omega)$, then $L$ is a bounded operator from $C^{2,\alpha}(\overline\Omega)$ to $Y$ by {prf:ref}`prop-holder-space-basic`(3) and {prf:ref}`prop-holder-space-lipschitz`(2).

## Poisson's equation

:::{prf:proposition} Weak solutions in $C^{2,\alpha}(\overline\Omega)$
:label: prop-weak-solution-c2-alpha

Let $\Omega$ be bounded with a boundary of class $C^{2,\alpha}$. Let $a_{ij}\in C^{1,\alpha}(\overline\Omega)$ for all $i$ and $j$, and suppose that $A$ is uniformly elliptic. Let $b_i,c,f\in C^{0,\alpha}(\overline\Omega)$ and $g\in C^{2,\alpha}(\overline\Omega)$. Then every bounded weak solution $u$ of
$$
-\operatorname{div}(A\nabla u)+b\cdot\nabla u+cu=f\ \text{ in }\Omega,\qquad u=g\ \text{ on }\partial\Omega
$$
belongs to $C^{2,\alpha}(\overline\Omega)$, and the equation holds at every point of $\Omega$.
:::

:::{prf:proof}
By {prf:ref}`prop-holder-space-lipschitz`(2) the functions $a_{ij}$ are $\alpha$-Hölder, $g\in C^{1,\alpha}(\overline\Omega)$, and $\Omega$ has a boundary of class $C^{1,\alpha}$. So {prf:ref}`thm-global-gradient-holder`(1) gives $u\in C^{1,\alpha}(\overline\Omega)$. Hence $h=f-b\cdot\nabla u-cu$ belongs to $C^{0,\alpha}(\overline\Omega)$ ({prf:ref}`prop-holder-space-basic`(3)), and $-\operatorname{div}(A\nabla u)=h$ weakly. If we replace $u$ by $u-g$, then $h$ is replaced by $h+\operatorname{div}(A\nabla g)$, which belongs to $C^{0,\alpha}(\overline\Omega)$ too. So we may assume that $g=0$. By {prf:ref}`thm-global-regularity` for $k=0$ we have $u\in H^2(\Omega)$.

*Near the boundary.* Let $a\in\partial\Omega$, let $\Phi\colon B_R\to N$ be the map of {prf:ref}`lem-holder-boundary-flattening` for $C^{2,\alpha}$, and let $\tilde u=u\circ\Phi$ on $B_R^+$. As in the proof of {prf:ref}`thm-global-gradient-holder` the function $\tilde u$ vanishes on the flat boundary and, by {prf:ref}`lem-elliptic-change-of-variables`, satisfies $-\operatorname{div}(\tilde A\nabla\tilde u)=\tilde h$ weakly in $B_R^+$, with $\tilde h=h\circ\Phi$ and $\tilde A=(D\Phi)^{-1}(A\circ\Phi)\bigl((D\Phi)^{-1}\bigr)^{\mathsf T}$. The matrix $\tilde A$ is uniformly elliptic, its entries belong to
$C^{1,\alpha}(\overline{B_R^+})$ ({prf:ref}`prop-holder-space-lipschitz`(3) and (4)), and $\tilde u\in H^2(B_R^+)$ by {prf:ref}`prop-sobolev-change-of-variables`. Moreover $\nabla\tilde u$ and $\tilde h$ are bounded and $\alpha$-Hölder on $B_R^+$.

Let $1\le k\le n-1$ and $w=\partial_k\tilde u\in H^1(B_R^+)$. For a test function $\varphi$ on $B_R^+$ we use the equation with $\partial_k\varphi$ and integrate by parts:
$$
\int_{B_R^+}\tilde A\nabla w\cdot\nabla\varphi\,dx=-\int_{B_R^+}\tilde A\nabla\tilde u\cdot\nabla\partial_k\varphi\,dx-\int_{B_R^+}(\partial_k\tilde A)\nabla\tilde u\cdot\nabla\varphi\,dx=-\int_{B_R^+}F\cdot\nabla\varphi\,dx
$$
with $F=\tilde h\,e_k+(\partial_k\tilde A)\nabla\tilde u$. So $w$ is a weak solution of $-\operatorname{div}(\tilde A\nabla w)=\operatorname{div}F$ in $B_R^+$. It is bounded, it vanishes on the flat boundary by {prf:ref}`lem-tangential-difference-quotients`(4), and $F$ is $\alpha$-Hölder on $B_R^+$. By {prf:ref}`thm-flat-boundary-gradient-holder` the derivatives $\partial_j\partial_k\tilde u$ with $1\le j\le n$ and $1\le k\le n-1$ are bounded and $\alpha$-Hölder on $B_{R/2}^+$. By the last claim of {prf:ref}`thm-interior-h2-regularity`

$$
-\sum_{i,j}\tilde a_{ij}\,\partial_i\partial_j\tilde u-\sum_{i,j}(\partial_i\tilde a_{ij})\,\partial_j\tilde u=\tilde h\qquad\text{almost everywhere on }B_R^+.
$$ (eq-flattened-divergence-equation)

Since $\tilde a_{nn}$ is bounded below by a positive constant, $\partial_n\partial_n\tilde u$ is equal almost everywhere on $B_{R/2}^+$ to a bounded $\alpha$-Hölder function too. So $\tilde u$ and its weak derivatives of orders at most $2$ are equal almost everywhere to continuous functions, and $\tilde u$ is twice continuously differentiable on $B_{R/2}^+$ ({prf:ref}`prop-higher-weak-derivative-properties`(7)). By the chain rule for $u=\tilde u\circ\Phi^{-1}$ the second derivatives of $u$ exist and are bounded and $\alpha$-Hölder on
$\Omega\cap\Phi(B_{R/2})$.

*Conclusion.* The same argument with {prf:ref}`thm-interior-gradient-holder` for balls and all $k\le n$, without a change of variables, shows that the second derivatives of $u$ exist and are bounded and $\alpha$-Hölder on every ball whose closure is contained in $\Omega$. As in the proof of {prf:ref}`thm-global-gradient-holder` we cover $\overline\Omega$ by finitely many of these sets and obtain $u\in C^{2,\alpha}(\overline\Omega)$. The equation holds almost everywhere by the analogue of {eq}`eq-flattened-divergence-equation`, and hence everywhere, because both sides are
continuous.
:::

:::{prf:theorem} Kellogg's theorem
:label: thm-kellogg

Let $\Omega$ be bounded with a boundary of class $C^{2,\alpha}$. For all $f\in C^{0,\alpha}(\overline\Omega)$ and $g\in C^{2,\alpha}(\overline\Omega)$ there is exactly one function $u\in C^{2,\alpha}(\overline\Omega)$ with $-\Delta u=f$ in $\Omega$ and $u=g$ on $\partial\Omega$. In particular the Laplace operator maps $X$ bijectively onto $Y$.
:::

:::{prf:proof}
Let $u$ be the weak solution of the Dirichlet problem ({prf:ref}`thm-dirichlet-problem-nonnegative`). By {prf:ref}`thm-global-gradient-holder`(2) $u$ is bounded, and its continuous extension is equal to $g$ on $\partial\Omega$. By {prf:ref}`prop-weak-solution-c2-alpha` it belongs to $C^{2,\alpha}(\overline\Omega)$, and $-\Delta u=f$ everywhere in $\Omega$. The uniqueness is {prf:ref}`cor-classical-comparison`(2).
:::

## Operators with variable coefficients

:::{prf:theorem} Method of continuity
:label: thm-method-of-continuity

Let $E$ and $F$ be Banach spaces, and let $t\mapsto T_t$ be a map from $[0,1]$ to $B(E,F)$ that is continuous for the operator norm. Suppose that there is a constant $C$ with
$$
\|x\|\le C\,\|T_tx\|\qquad\text{for all }x\in E\text{ and }t\in[0,1].
$$
If $T_0$ is surjective, then $T_t$ is invertible for all $t\in[0,1]$, and $\|T_t^{-1}\|\le C$.
:::

:::{prf:proof}
By the inequality every $T_t$ is injective, and if $T_t$ is surjective, then the inverse is bounded with $\|T_t^{-1}\|\le C$. The map $t\mapsto T_t$ is uniformly continuous. So there is $\delta>0$ with $C\,\|T_s-T_t\|<1$ for $|s-t|\le\delta$. If $T_t$ is invertible and $|s-t|\le\delta$, then $\|T_t^{-1}\|\,\|T_s-T_t\|<1$, and $T_s$ is invertible by {prf:ref}`prop-neumann-series`. We start with $t=0$ and reach every point of $[0,1]$ after finitely many steps.
:::

:::{prf:theorem} The Dirichlet problem for $c\ge0$
:label: thm-dirichlet-problem-holder

Let $\Omega$ be bounded with a boundary of class $C^{2,\alpha}$, let the coefficients of $L$ belong to $C^{0,\alpha}(\overline\Omega)$, and let $c\ge0$. For all $f\in C^{0,\alpha}(\overline\Omega)$ and $g\in C^{2,\alpha}(\overline\Omega)$ there is exactly one function $u\in C^{2,\alpha}(\overline\Omega)$ with
$$
Lu=f\ \text{ in }\Omega,\qquad u=g\ \text{ on }\partial\Omega.
$$
There is a constant $C$ that depends only on $\Omega$, $\alpha$, $\lambda$, and the norms of the coefficients in $C^{0,\alpha}(\overline\Omega)$ such that $\|u\|_{C^{2,\alpha}(\overline\Omega)}\le C\,\bigl(\|f\|_{C^{0,\alpha}(\overline\Omega)}+\|g\|_{C^{2,\alpha}(\overline\Omega)}\bigr)$.
:::

:::{prf:proof}
The estimate is {prf:ref}`thm-global-schauder`, and the uniqueness is {prf:ref}`cor-classical-comparison`(2). For the existence we may replace $u$ by $u-g$ and $f$ by $f-Lg$. So we assume that $g=0$ and show that $L\colon X\to Y$ is surjective. For $t\in[0,1]$ let $L_tu=-(1-t)\Delta u+tLu$. The coefficients of the operators $L_t$ are bounded in $C^{0,\alpha}(\overline\Omega)$ by a constant that does not depend on $t$. The matrix of $L_t$ is $A_t=(1-t)I+tA$ with the unit matrix $I$, so
$A_t(x)\xi\cdot\xi\ge\min(1,\lambda)|\xi|^2$. The coefficient of $u$ is $tc\ge0$. By {prf:ref}`thm-global-schauder` there is a constant $C$ with
$$
\|u\|_{C^{2,\alpha}(\overline\Omega)}\le C\,\|L_tu\|_{C^{0,\alpha}(\overline\Omega)}\qquad\text{for all }u\in X\text{ and }t\in[0,1].
$$
The map $t\mapsto L_t=L_0+t(L_1-L_0)$ is continuous for the norm of $B(X,Y)$, and $L_0=-\Delta$ is surjective by {prf:ref}`thm-kellogg`. By {prf:ref}`thm-method-of-continuity` $L=L_1$ is surjective.
:::

:::{prf:corollary} Classical solutions up to the boundary
:label: cor-classical-solution-boundary-regularity

Let $\Omega$ be bounded with a boundary of class $C^{2,\alpha}$, and let the coefficients of $L$ belong to $C^{0,\alpha}(\overline\Omega)$ with $c\ge0$. Let $f\in C^{0,\alpha}(\overline\Omega)$ and $g\in C^{2,\alpha}(\overline\Omega)$, and let $v\in C^2(\Omega)\cap C(\overline\Omega)$ satisfy $Lv=f$ in $\Omega$ and $v=g$ on $\partial\Omega$. Then $v\in C^{2,\alpha}(\overline\Omega)$.
:::

:::{prf:proof}
The solution $u\in C^{2,\alpha}(\overline\Omega)$ of {prf:ref}`thm-dirichlet-problem-holder` is equal to $v$ by {prf:ref}`cor-classical-comparison`(2).
:::

:::{prf:theorem} Fredholm alternative
:label: thm-dirichlet-fredholm-holder

Let $\Omega$ be bounded with a boundary of class $C^{2,\alpha}$, and let the coefficients of $L$ belong to $C^{0,\alpha}(\overline\Omega)$. Then $L\colon X\to Y$ is a Fredholm operator of index $0$. So exactly one of the following holds.

1. For all $f\in C^{0,\alpha}(\overline\Omega)$ and $g\in C^{2,\alpha}(\overline\Omega)$ there is exactly one $u\in C^{2,\alpha}(\overline\Omega)$ with $Lu=f$ in $\Omega$ and $u=g$ on $\partial\Omega$.
1. There is a function $u\in X$ with $u\ne0$ and $Lu=0$. The space of these functions together with $0$ has a finite dimension $m\ge1$, and the functions $f\in Y$ for which the problem $Lu=f$ in $\Omega$, $u=0$ on $\partial\Omega$ has a solution in $C^{2,\alpha}(\overline\Omega)$ form a closed subspace of codimension $m$.

:::

:::{prf:proof}
Let $\sigma=\sup_\Omega|c|$. By {prf:ref}`thm-dirichlet-problem-holder` the operator $L_\sigma u=Lu+\sigma u$ from $X$ to $Y$ is bijective. The inclusion $i\colon X\to Y$ is compact by {prf:ref}`thm-holder-compact-inclusion`. So $L=L_\sigma-\sigma i$ is a Fredholm operator of index $0$ by {prf:ref}`cor-compact-perturbation`. If the kernel of $L$ is $0$, then $L\colon X\to Y$ is bijective, and we get (1) by considering $u-g$. If the dimension $m$ of the kernel is not $0$, then the range is closed and has the codimension $m$.
:::

:::{prf:theorem} Continuous boundary values
:label: thm-dirichlet-holder-continuous-data

Let $\Omega$ be bounded with a boundary of class $C^{2,\alpha}$, let the coefficients of $L$ belong to $C^{0,\alpha}(\overline\Omega)$ with $c\ge0$, and let $f\in C^{0,\alpha}(\overline\Omega)$. For every continuous function $\varphi$ on $\partial\Omega$ there is exactly one function $u\in C^2(\Omega)\cap C(\overline\Omega)$ with $Lu=f$ in $\Omega$ and $u=\varphi$ on $\partial\Omega$. It belongs to $C^{2,\alpha}(\Omega)$.
:::

:::{prf:proof}
The uniqueness is {prf:ref}`cor-classical-comparison`(2). By {prf:ref}`thm-stone-weierstrass` there is a sequence of polynomials $g_i$ that converges to $\varphi$ uniformly on $\partial\Omega$. Let $u_i\in C^{2,\alpha}(\overline\Omega)$ be the solution of $Lu_i=f$ in $\Omega$, $u_i=g_i$ on $\partial\Omega$ ({prf:ref}`thm-dirichlet-problem-holder`). By {prf:ref}`thm-classical-supremum-bound`(2) for $u_i-u_j$
$$
\max_{\overline\Omega}|u_i-u_j|\le\max_{\partial\Omega}|g_i-g_j|.
$$
So $(u_i)$ converges uniformly on $\overline\Omega$ to a continuous function $u$ with $u=\varphi$ on $\partial\Omega$. By {prf:ref}`cor-compactness-solutions` we have $u\in C^{2,\alpha}(\Omega)$ and $Lu=f$ in $\Omega$.
:::

## Poisson's equation on general sets

For the Laplace operator the condition on the boundary can be weakened, because the Newtonian potential gives a solution of the equation without boundary values.

:::{prf:proposition} Newtonian potentials of Hölder continuous functions
:label: prop-newtonian-potential-holder

Let $\Omega$ be bounded, and let $f\in C^{0,\alpha}(\Omega)$ be bounded. Then the Newtonian potential $Nf$ belongs to $C^{2,\alpha}(\Omega)$, and $-\Delta(Nf)=f$ in $\Omega$.
:::

:::{prf:proof}
Let $B$ be a ball whose closure is contained in $\Omega$. By {prf:ref}`thm-kellogg` there is $v\in C^{2,\alpha}(\overline B)$ with $-\Delta v=f$ in $B$. By {prf:ref}`thm-newtonian-potential` the function $Nf$ is continuous, and $-\Delta(Nf)=f$ weakly in $B$. So $Nf-v$ is harmonic in $B$ by {prf:ref}`thm-weyl-lemma`, and it is infinitely differentiable by {prf:ref}`cor-harmonic-smooth`. Hence $Nf\in C^{2,\alpha}(B)$, and $-\Delta(Nf)=f$ in $B$.
:::

:::{prf:corollary} Poisson's equation on sets with barriers
:label: cor-poisson-dirichlet-holder

Let $\Omega$ be a bounded open set that has a barrier at every point of $\partial\Omega$. For every bounded function $f\in C^{0,\alpha}(\Omega)$ and every continuous function $\varphi$ on $\partial\Omega$ there is exactly one function $u\in C^2(\Omega)\cap C(\overline\Omega)$ with $-\Delta u=f$ in $\Omega$ and $u=\varphi$ on $\partial\Omega$. It belongs to $C^{2,\alpha}(\Omega)$.
:::

:::{prf:proof}
The function $Nf$ is continuous on $\mathbb{R}^n$ by {prf:ref}`thm-newtonian-potential`(2). Let $h\in C(\overline\Omega)$ be harmonic in $\Omega$ with $h=\varphi-Nf$ on $\partial\Omega$ ({prf:ref}`thm-dirichlet-problem-barriers`). The function $h$ is infinitely differentiable in $\Omega$ ({prf:ref}`cor-harmonic-smooth`). By {prf:ref}`prop-newtonian-potential-holder` the function $u=Nf+h$ has the claimed properties. The uniqueness is {prf:ref}`cor-classical-comparison`(2).
:::

For bounded $f\in C^1(\Omega)$ the solution is given by the Green function of $\Omega$ in {prf:ref}`cor-poisson-dirichlet-problem`.

:::{prf:example} Continuous right-hand sides
:label: ex-poisson-continuous-data

Let $n\ge2$ and $0<\varrho<\frac12$, and let $f$ be the continuous function of {prf:ref}`ex-schauder-exponents`(2). The equation $\Delta u=f$ has no solution $u\in C^2(B_\varrho)$. So in {prf:ref}`cor-poisson-dirichlet-holder` it is not enough that $f$ is continuous on $\overline\Omega$, even if $\Omega$ is a ball.
:::

% history

In his dissertation of 1882 Hölder proved that the potential of a mass has second derivatives and
satisfies Poisson's equation if the density satisfies the condition that is named after him
{cite:p}`Hoelder1882`. For equations with variable coefficients it was usual to construct first a
function that is similar to a fundamental solution, and to reduce the Dirichlet problem to an
integral equation. Schauder names Levi, Sternberg, and Giraud for this method.

In 1934 Schauder showed how to avoid these constructions {cite:p}`Schauder1934`. He proves
estimates for the solutions and their derivatives and derives the existence of solutions from
them. For this he joins the equation to Poisson's equation by a family of equations that depends
on a parameter, following Bernstein, and he passes from one value of the parameter to the
neighbouring ones by the successive approximations of Korn. In the same paper he treats continuous
boundary values, and he derives the alternative for equations with terms of lower order from
Riesz's theory of compact operators. He adds that Giraud had informed him in 1932 that the second
derivatives of the solutions are Hölder continuous up to the boundary. For Laplace's equation he
takes the estimates of the second derivatives from a paper of Kellogg of 1931.

The formulation of the method of continuity for operators between normed spaces is that of the
book of Gilbarg and Trudinger {cite:p}`GilbargTrudinger2001`. They call the theorem on the Laplace
operator Kellogg's theorem and deduce it from the solution of the problem in balls. Here it is
deduced from the regularity of weak solutions.

% formalisation-note

The results are formalised in Tau Ceti (by the Tau Ceti contributors). The regularity of weak solutions is in `DivergenceForm.lean`, Kellogg's theorem in `Kellogg.lean`, and the solution of the Dirichlet problem in `Solvability.lean`, in the folder `TauCeti/Analysis/PDE/Regularity/Hessian/Schauder`. The method of continuity is in `TauCeti/Analysis/Normed/Operator/MethodOfContinuity.lean`, and Poisson's equation on sets with barriers in `TauCeti/Analysis/PDE/Perron/Poisson.lean`. In Tau Ceti the operator is written with the opposite sign of the terms of second order.
