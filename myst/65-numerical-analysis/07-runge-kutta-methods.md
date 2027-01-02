(sec-runge-kutta-methods)=
# Runge–Kutta methods

A Runge–Kutta method computes one step of an approximate solution of a differential equation from the slopes at a few points near the current one. Its coefficients are chosen such that
the result agrees with the Taylor polynomial of the exact solution up to a high order. So the method reaches a high accuracy without the derivatives of the right-hand side.

For example, the classical method with four slopes for the equation $x'=x$ computes, from the value $1$ and with the step $h=0.1$, the slopes $1$, then $1+0.05\cdot1=1.05$, then
$1+0.05\cdot1.05=1.0525$, and finally $1+0.1\cdot1.0525=1.10525$. The next value is

$$
1+\frac{0.1}6\,(1+2\cdot1.05+2\cdot1.0525+1.10525)=1.10517083,
$$

and the exact value is $e^{0.1}=1.10517092$. After ten steps the value at the time $1$ is $2.7182797$, where $e=2.7182818$. Euler's method with the same step gives $2.5937$.

This page contains:

* Runge–Kutta methods, the existence of their stages, and their order ({prf:ref}`def-runge-kutta-method`, {prf:ref}`prop-runge-kutta-stages`,
  {prf:ref}`lem-local-runge-kutta-stages`, {prf:ref}`def-order-of-a-runge-kutta-method`, and {prf:ref}`prop-bounds-for-the-order-of-runge-kutta-methods`), and the
  reduction to autonomous equations ({prf:ref}`thm-reduction-to-autonomous-equations`);
* the conditions for the order: rooted trees ({prf:ref}`def-rooted-trees-and-elementary-weights`), elementary differentials ({prf:ref}`lem-symmetry-of-higher-derivatives` and
  {prf:ref}`def-elementary-differentials`), the expansions of the exact solution and of the approximate one
  ({prf:ref}`thm-expansion-in-rooted-trees`), the theorem on order and trees ({prf:ref}`thm-order-and-rooted-trees`), and the eight conditions for order $4$
  ({prf:ref}`cor-runge-kutta-order-conditions`);
* convergence ({prf:ref}`thm-convergence-of-runge-kutta-methods`);
* explicit methods with two stages and the classical method of order $4$ ({prf:ref}`prop-explicit-methods-with-two-stages`, {prf:ref}`thm-classical-runge-kutta-method`, and
  {prf:ref}`ex-runge-kutta-methods`);
* implicit methods of high order: simplifying assumptions ({prf:ref}`thm-simplifying-assumptions`), collocation ({prf:ref}`thm-collocation-methods`), and the methods of Gauss,
  Radau, and Lobatto type ({prf:ref}`cor-gauss-radau-lobatto-methods`).

**Conventions.** On this page $E$ is a real Banach space, and $s\ge1$ is an integer. We write $O(h^k)$ for a vector or a number that depends on $h>0$ and whose norm is at most $Ch^k$ for all small
$h$, with a constant $C$. A family indexed by $1,\dots,s$ has the index $i$, $j$, or $l$, and the sums over these indices run from $1$ to $s$. We set $0^0=1$, and an empty product is $1$.

(sec-runge-kutta-stages)=
## The methods and their stages

:::{prf:definition} Runge–Kutta method
:label: def-runge-kutta-method

A *Runge–Kutta method* with $s$ stages is given by a real matrix $A=(a_{ij})$ with $s$ rows and $s$ columns and by real numbers $b_1,\dots,b_s$ and $c_1,\dots,c_s$. Let $f\colon W\to E$ be a
map on a set $W\subseteq\mathbb{R}\times E$, and let $(t,y)\in W$ and $h>0$. Points $X_1,\dots,X_s\in E$ are *stages* at $(t,y)$ with the step $h$ for the equation $x'=f(t,x)$ if
$(t+c_ih,X_i)\in W$ and

$$
X_i=y+h\sum_ja_{ij}\,f(t+c_jh,X_j)\qquad(1\le i\le s).
$$

The *next value* that belongs to these stages is

$$
z=y+h\sum_ib_i\,f(t+c_ih,X_i).
$$

The method is *explicit* if $a_{ij}=0$ for all $j\ge i$, and otherwise it is *implicit*. The *row sum condition* says that $c_i=\sum_ja_{ij}$ for all $i$.
:::

One writes the coefficients in a table with the numbers $c_i$ on the left, the matrix $A$ on the right, and the numbers $b_i$ below it. It is called the *Butcher tableau* of the
method. If the stages are unique, then the map $F(t,y,h)=\sum_ib_if(t+c_ih,X_i)$ is a one-step method in the sense of {prf:ref}`def-one-step-method`, because $z=y+h\,F(t,y,h)$.
In an explicit method $X_1=y$, and each stage is computed from the earlier ones. In an implicit method the stages are the solution of a system of equations.

:::{prf:proposition} Existence of the stages
:label: prop-runge-kutta-stages

Let $0\le c_i\le1$ for all $i$, and let $f\colon[t_0,T]\times E\to E$ be continuous and Lipschitz in $y$ with the constant $L$. Let $a=\max_i\sum_j|a_{ij}|$ and $\beta=\sum_i|b_i|$.

1. If $haL<1$, then there is exactly one family of stages at $(t,y)$ with the step $h$ for all $y\in E$ and $t_0\le t\le T-h$, and $F$ is Lipschitz in $y$ with the constant $\beta L/(1-haL)$ for this
   $h$.
1. If the method is explicit, then there is exactly one family of stages for every $h>0$, and $F$ is Lipschitz in $y$ with the constant $\beta L(1+haL)^{s-1}$ for this $h$.
1. Let $h_*>0$, and let the method be explicit or $h_*aL<1$. Then $F$ has a continuous extension to the points $(t,y,0)$, with the value $\bigl(\sum_ib_i\bigr)f(t,y)$. The method is consistent for a
   solution $x$ of $x'=f(t,x)$ on $[t_0,T]$ if and only if $\sum_ib_i=1$ or $x$ is constant.
:::

:::{prf:proof}
Let $E^s$ have the maximum norm, and for $X\in E^s$ let $\Psi(X)\in E^s$ have the components $y+h\sum_ja_{ij}f(t+c_jh,X_j)$. Stages are fixed points of $\Psi$.

(1) The map $\Psi$ is Lipschitz with the constant $q=haL<1$, so it has exactly one fixed point ({prf:ref}`thm-banach-fixed-point`). Let $X$ and $X'$ be the stages for $y$ and $y'$. Then
$\|X-X'\|\le\|y-y'\|+q\|X-X'\|$, so $\|X-X'\|\le\frac1{1-q}\|y-y'\|$, and $\|F(t,y,h)-F(t,y',h)\|\le\beta L\|X-X'\|$.

(2) The equations determine $X_1=y$ and then $X_2,\dots,X_s$ one after the other. Let $q=haL$. We show $\|X_i-X_i'\|\le(1+q)^{i-1}\|y-y'\|$ by induction on $i$. This is clear for $i=1$. For $i\ge2$ the inductive
hypothesis gives

$$
\|X_i-X'_i\|\le\bigl(1+q(1+q)^{i-2}\bigr)\|y-y'\|\le(1+q)^{i-1}\|y-y'\| .
$$

The bound for $F$ follows as in (1).

(3) For $h=0$ we set $X_i=y$ and $F(t,y,0)=\sum_ib_if(t,y)$. We show that the stages depend continuously on $(t,y,h)$ with $0\le h\le h_*$. For an explicit method this holds because they are compositions of
continuous maps. For $q=h_*aL<1$ let $X$ and $X^0$ be the stages for $(t,y,h)$ and $(t^0,y^0,h^0)$, and let $\Psi$ belong to $(t,y,h)$. Then $\|X-X^0\|\le\|\Psi(X)-\Psi(X^0)\|+\|\Psi(X^0)-X^0\|$, so

$$
\|X-X^0\|\le\frac1{1-q}\,\|\Psi(X^0)-X^0\| .
$$

For fixed $X^0$ the right-hand side is continuous in $(t,y,h)$, and it is $0$ for $(t^0,y^0,h^0)$. So $F$ is continuous. By {prf:ref}`prop-consistency-criterion` the method is consistent for $x$ if and only
if $(\sum_ib_i-1)\,f(t,x(t))=0$ for all $t$, and $f(t,x(t))=x'(t)$.
:::

If $f$ is not Lipschitz on the whole space, or if some $c_i$ lie outside $[0,1]$, then the stages near the current point are used.

:::{prf:lemma} Stages near a given point
:label: lem-local-runge-kutta-stages

Let $W\subseteq\mathbb{R}\times E$ be open, let $f\colon W\to E$ be of class $C^1$, and let $K\subseteq W$ be compact. For $r>0$ let $K_r$ be the set of all $(t,y)\in\mathbb{R}\times E$ such that $\|y-z\|\le r$ for some
$(t,z)\in K$. There are $r,h_0>0$ and $L\ge0$ with $K_r\subseteq W$ and with the following properties for all $(t,y)\in K_r$ and $0<h\le h_0$.

1. There is exactly one family of stages at $(t,y)$ with the step $h$ such that $\|X_i-y\|\le r$ for all $i$. We call them the stages *near $y$*. They satisfy $\|X_i-y\|\le Lh$.
1. Let $F(t,y,h)=\sum_ib_if(t+c_ih,X_i)$ with the stages near $y$. Then $\|F(t,y,h)-F(t,y',h)\|\le L\|y-y'\|$ if $(t,z)\in K$, $\|y-z\|\le r$, and $\|y'-z\|\le r$.
:::

:::{prf:proof}
Every point of $K$ is the centre of a ball in $\mathbb{R}\times E$ with the maximum norm whose closure is contained in $W$ and on which $f$ and the partial derivative $D_2f$ are bounded. Finitely many of the balls with half the radii cover
$K$. So there are $\rho>0$ and $M\ge0$ such that $(t',y')\in W$, $\|f(t',y')\|\le M$, and $\|D_2f(t',y')\|\le M$ whenever $|t'-t|\le\rho$ and $\|y'-z\|\le\rho$ for some $(t,z)\in K$. Let $r=\frac\rho2$ and
$a=\max_i\sum_j|a_{ij}|$, and choose $h_0$ with $h_0\max_i|c_i|\le\rho$, $h_0aM\le r$, and $h_0aM\le\frac12$.

Let $(t,z)\in K$, $\|y-z\|\le r$, and $0<h\le h_0$. Let $B$ be the set of all $X\in E^s$ with $\|X_i-y\|\le r$ for all $i$. Then $\|X_i-z\|\le\rho$ for $X\in B$. So the map $\Psi(X)=\bigl(y+h\sum_ja_{ij}f(t+c_jh,X_j)\bigr)_i$ is
defined on $B$, and $\|\Psi(X)_i-y\|\le haM\le r$. By the mean value inequality ({prf:ref}`thm-mean-value-inequality-normed`) on the ball with the centre $z$ and the radius $\rho$, the map $\Psi$ is Lipschitz with the constant
$haM\le\frac12$. So it has exactly one fixed point in $B$ ({prf:ref}`thm-banach-fixed-point`), which satisfies $\|X_i-y\|\le aMh$. This is (1) for every $L\ge aM$.

(2) Let $X$ and $X'$ be the stages near $y$ and near $y'$. They lie in the ball with the centre $z$ and the radius $\rho$, and as in the proof of {prf:ref}`prop-runge-kutta-stages`(1) we get
$\|X_i-X_i'\|\le2\|y-y'\|$. So the claim holds with $L=\max\bigl(aM,2M\sum_i|b_i|\bigr)$.
:::

By the last claim in (1), another choice of $r$ gives the same stages for all sufficiently small $h$.

:::{prf:definition} Order of a Runge–Kutta method
:label: def-order-of-a-runge-kutta-method

Let $p\ge1$ be an integer. A Runge–Kutta method has *order at least* $p$ if for every real Banach space $E$, every open set $W\subseteq\mathbb{R}\times E$, every map $f\colon W\to E$ of class $C^\infty$, and every point
$(t_0,x_0)\in W$

$$
x(t_0+h)-z(h)=O(h^{p+1})\qquad\text{for }h\to0,\ h>0 .
$$

Here $x$ is the solution of $x'=f(t,x)$ with $x(t_0)=x_0$ on an interval around $t_0$, and $z(h)$ is the next value for the stages near $x_0$ with the step $h$. The *order* of the method is the largest $p$ with this
property.
:::

The solution exists and is unique near $t_0$ by {prf:ref}`thm-maximal-solution-ode`, because a map of class $C^1$ is locally Lipschitz in the state. If the row sum condition holds, then it suffices to consider the spaces $\mathbb{R}^n$ with $n\le p$, by
{prf:ref}`thm-order-and-rooted-trees`.

:::{prf:proposition} Bounds for the order
:label: prop-bounds-for-the-order-of-runge-kutta-methods

Let a Runge–Kutta method with $s$ stages have order at least $p$.

1. We have $\sum_ib_ic_i^{k-1}=\frac1k$ for $1\le k\le p$, and $p\le2s$.
1. If the method is explicit, then $p\le s$.
:::

:::{prf:proof}
(1) Let $1\le k\le p$. The equation $x'=t^{k-1}$ in $\mathbb{R}$ with $x(0)=0$ has the solution $\frac{t^k}k$, and the next value is $h\sum_ib_i(c_ih)^{k-1}$. So $h^k\bigl(\frac1k-\sum_ib_ic_i^{k-1}\bigr)=O(h^{p+1})$, and the difference in
the brackets is $0$. This means that $g\mapsto\sum_ib_ig(c_i)$ is a quadrature formula for $\int_0^1g(\theta)\,d\theta$ whose degree of exactness is at least $p-1$. It has at most $s$ different nodes. So $p-1\le2s-1$ by
{prf:ref}`prop-interpolatory-quadrature`(3).

(2) For the equation $x'=x$ in $\mathbb{R}$ with $x(0)=1$ the stages of an explicit method are polynomials in $h$, and by induction $X_i$ has degree at most $i-1$. So $z(h)$ is a polynomial in $h$ of degree at most $s$. If the order were at least
$s+1$, then $e^h-z(h)=O(h^{s+2})$, and the coefficient $\frac1{(s+1)!}$ of $h^{s+1}$ in the power series of this difference would be $0$.
:::

:::{prf:theorem} Reduction to autonomous equations
:label: thm-reduction-to-autonomous-equations

Let a Runge–Kutta method satisfy the row sum condition. Let $W\subseteq\mathbb{R}\times E$, let $f\colon W\to E$ be a map, and let $g\colon W\to\mathbb{R}\times E$ be the map $g(t,x)=(1,f(t,x))$.

1. Let $(t,y)\in W$ and $h>0$. The families of stages at $(t,y)$ for the autonomous equation $(\vartheta,x)'=g(\vartheta,x)$ are the families $(t+c_ih,X_i)$, where $X_1,\dots,X_s$ are stages at $(t,y)$ for the equation $x'=f(t,x)$. If $z$ is the
   next value for the second equation, then $(t+h\sum_ib_i,z)$ is the next value for the first one.
1. The method has order at least $p$ if and only if the condition of {prf:ref}`def-order-of-a-runge-kutta-method` holds for all autonomous equations $x'=f(x)$, where $f$ is a map of class
   $C^\infty$ from an open subset $U$ of a real Banach space to this space. Here $W=\mathbb{R}\times U$.
:::

:::{prf:proof}
(1) Let $(\vartheta_i,X_i)$ be stages for the autonomous equation. The first component of the equations is $\vartheta_i=t+h\sum_ja_{ij}=t+c_ih$. The second component then says that the $X_i$ are stages for $f$. The converse and the claim on the next value are seen in
the same way.

(2) One direction is clear. Suppose that the condition holds for autonomous equations, and let $f$, $x$, and $(t_0,x_0)$ be as in the definition. Then $g$ is of class $C^\infty$, and $t\mapsto(t,x(t))$ is a solution of the autonomous equation by
{prf:ref}`prop-rules-for-solutions-ode`(5). Let $X_i$ be the stages near $x_0$. For small $h$ the points $(t_0+c_ih,X_i)$ are the stages near $(t_0,x_0)$ for $g$, because their distance from $(t_0,x_0)$ is $O(h)$. So the second component of the condition for
$g$ is the condition for $f$.
:::

(sec-runge-kutta-order-conditions)=
## The conditions for the order

:::{prf:definition} Rooted trees and elementary weights
:label: def-rooted-trees-and-elementary-weights

*Rooted trees* are defined recursively. The tree $\bullet$ consists of one vertex, its root. If $\tau_1,\dots,\tau_m$ are rooted trees with $m\ge1$, then $[\tau_1,\dots,\tau_m]$ is the tree that consists of these trees and a new vertex, its root, which is joined to
the roots of $\tau_1,\dots,\tau_m$. These roots are the *children* of the new vertex. The order of $\tau_1,\dots,\tau_m$ does not matter, but equal trees are counted with their multiplicity. We write $\bullet=[\;]$ for $m=0$. A vertex without children is a
*leaf*.

Let $\tau=[\tau_1,\dots,\tau_m]$. The following numbers are defined recursively.

1. The *number of vertices* is $|\tau|=1+|\tau_1|+\dots+|\tau_m|$.
1. The *density* is $\gamma(\tau)=|\tau|\,\gamma(\tau_1)\dotsm\gamma(\tau_m)$.
1. The *symmetry* is $\sigma(\tau)=m_1!\dotsm m_r!\,\sigma(\tau_1)\dotsm\sigma(\tau_m)$, where $m_1,\dots,m_r$ are the multiplicities of the different trees among $\tau_1,\dots,\tau_m$.
1. For a Runge–Kutta method the *stage weights* are

   $$
   w_i(\tau)=\prod_{k=1}^m\Bigl(\sum_ja_{ij}\,w_j(\tau_k)\Bigr)\qquad(1\le i\le s),
   $$

   and the *elementary weight* is $w(\tau)=\sum_ib_i\,w_i(\tau)$.

So $|\bullet|=\gamma(\bullet)=\sigma(\bullet)=w_i(\bullet)=1$ and $w(\bullet)=\sum_ib_i$.
:::

The density is the product, over all vertices $v$, of the number of vertices of the part of $\tau$ that consists of $v$ and everything above it. For example, the tree $\tau=[\bullet,[\bullet]]$ has $4$ vertices, and $\gamma(\tau)=4\cdot1\cdot2\cdot1=8$.
If the row sum condition holds, then $\sum_ja_{ij}w_j(\bullet)=c_i$, so every child that is a leaf contributes a factor $c_i$. For this tree $w(\tau)=\sum_{i,j}b_ic_ia_{ij}c_j$.

The derivatives of a map at a point are multilinear maps. In the next definition the order of their arguments must not matter.

:::{prf:lemma} Symmetry of the higher derivatives
:label: lem-symmetry-of-higher-derivatives

Let $X$ and $Y$ be real normed spaces, let $U\subseteq X$ be open, let $m\ge2$, and let $f\colon U\to Y$ be of class $C^m$. For every $y\in U$ the $m$-linear map $D^mf(y)$ of {prf:ref}`def-frechet-derivative` is symmetric: the value
$D^mf(y)(v_1,\dots,v_m)$ does not change if the vectors $v_1,\dots,v_m\in X$ are permuted.
:::

:::{prf:proof}
We use induction on $m$. Let $m\ge2$, and if $m\ge3$, suppose that the claim holds for $m-1$. The map $g=D^{m-2}f$ is of class $C^2$, and $D^mf(y)(v_1,\dots,v_m)$ is the value of $D^2g(y)(v_1,v_2)$ at $(v_3,\dots,v_m)$. So $v_1$ and $v_2$ can be exchanged, by
{prf:ref}`thm-symmetric-second-derivative`(2). For $m=2$ this is the claim. For $m\ge3$ we have

$$
D^mf(y)(v_1,\dots,v_m)=\lim_{t\to0}\frac1t\bigl(D^{m-1}f(y+tv_1)-D^{m-1}f(y)\bigr)(v_2,\dots,v_m)
$$

by {prf:ref}`prop-frechet-derivative-rules`(1), and by the inductive hypothesis the right-hand side does not change if $v_2,\dots,v_m$ are permuted. These permutations and the exchange of the first two arguments generate all permutations, because the transposition of $1$ and
$k\ge3$ is the product $(2\,k)(1\,2)(2\,k)$.
:::

:::{prf:definition} Elementary differentials
:label: def-elementary-differentials

Let $U\subseteq E$ be open, and let $f\colon U\to E$ be of class $C^p$ with $p\ge1$. The *elementary differential* of $f$ for a rooted tree $\tau=[\tau_1,\dots,\tau_m]$ with $|\tau|\le p$ is the map $f_\tau\colon U\to E$ that is defined recursively by

$$
f_\tau(y)=D^mf(y)\bigl(f_{\tau_1}(y),\dots,f_{\tau_m}(y)\bigr),\qquad f_\bullet=f .
$$

It does not depend on the order of $\tau_1,\dots,\tau_m$, by {prf:ref}`lem-symmetry-of-higher-derivatives`.
:::

For example, $f_{[\bullet]}(y)=Df(y)f(y)$ is the second derivative of a solution $x$ of $x'=f(x)$ at a time where $x$ has the value $y$.

:::{prf:theorem} Expansions in rooted trees
:label: thm-expansion-in-rooted-trees

Let $U\subseteq E$ be open, let $f\colon U\to E$ be of class $C^p$ with $p\ge1$, and let $K\subseteq U$ be compact. Let a Runge–Kutta method be given. There are $h_0>0$ and $C\ge0$ such that the following holds for all $y\in K$ and $0<h\le h_0$, where the sums
run over all rooted trees with at most $p$ vertices.

1. If $x\colon[0,h]\to U$ is a solution of $x'=f(x)$ with $x(0)=y$, then

   $$
   \Bigl\|x(h)-y-\sum_{|\tau|\le p}\frac{h^{|\tau|}}{\sigma(\tau)\gamma(\tau)}\,f_\tau(y)\Bigr\|\le C\,h^{p+1}.
   $$

1. The next value $z$ of the Runge–Kutta method for the stages near $y$ with the step $h$ satisfies

   $$
   \Bigl\|z-y-\sum_{|\tau|\le p}\frac{h^{|\tau|}w(\tau)}{\sigma(\tau)}\,f_\tau(y)\Bigr\|\le C\,h^{p+1}.
   $$
:::

:::{prf:proof}
As in the proof of {prf:ref}`lem-local-runge-kutta-stages` there are $\rho>0$ and $M\ge0$ such that $u\in U$ and $\|D^mf(u)\|\le M$ for $0\le m\le p$ whenever $\|u-y\|\le\rho$ for some $y\in K$. So the vectors $f_\tau(y)$ with $|\tau|\le p$ are bounded for $y\in K$.
In this proof the constants in $O(h^k)$ do not depend on $y\in K$, and they hold for $0<h\le h_0$, where $h_0$ is chosen small enough.

*Step 1.* Let $0\le q<p$, let $\alpha$ be a real function on the set of rooted trees with at most $q$ vertices, and let

$$
u=y+\delta+O(h^{q+1}),\qquad\delta=\sum_{|\tau|\le q}\frac{h^{|\tau|}\alpha(\tau)}{\sigma(\tau)}\,f_\tau(y).
$$

We claim that

$$
h\,f(u)=\sum_{|\tau|\le q+1}\frac{h^{|\tau|}\alpha'(\tau)}{\sigma(\tau)}\,f_\tau(y)+O(h^{q+2}),\qquad\alpha'([\tau_1,\dots,\tau_m])=\prod_{k=1}^m\alpha(\tau_k).
$$

Let $v=u-y$. Then $v=O(h)$, and $\|v\|\le\rho$ for small $h$. The function $s\mapsto f(y+sv)$ on $[0,1]$ has the derivatives $D^mf(y+sv)(v,\dots,v)$ for $m\le q+1$, by the chain rule. So {prf:ref}`thm-taylor-bound`(1) gives

$$
f(u)=\sum_{m=0}^q\frac1{m!}\,D^mf(y)(v,\dots,v)+O(h^{q+1}).
$$

For $m\ge1$ we can replace $v$ by $\delta$ in all $m$ arguments, one after the other. Since $v$ and $\delta$ are $O(h)$ and $v-\delta=O(h^{q+1})$, this changes the sum by $O(h^{q+1})$. By multilinearity

$$
D^mf(y)(\delta,\dots,\delta)=\sum_{(\tau_1,\dots,\tau_m)}\Bigl(\prod_{k=1}^m\frac{h^{|\tau_k|}\alpha(\tau_k)}{\sigma(\tau_k)}\Bigr)D^mf(y)\bigl(f_{\tau_1}(y),\dots,f_{\tau_m}(y)\bigr),
$$

where the sum runs over all $m$-tuples of trees with at most $q$ vertices. The tuples with $|\tau_1|+\dots+|\tau_m|>q$ contribute $O(h^{q+1})$. The other tuples give the trees $\tau=[\tau_1,\dots,\tau_m]$ with $|\tau|\le q+1$, and all these trees occur, with $m\le q$.
If $m_1,\dots,m_r$ are the multiplicities of the different trees among the $\tau_k$, then $\tau$ comes from $\frac{m!}{m_1!\dotsm m_r!}$ tuples, and by {prf:ref}`lem-symmetry-of-higher-derivatives` all of them give the same vector $f_\tau(y)$. So the coefficient of $f_\tau(y)$ in $f(u)$ is

$$
\frac1{m!}\cdot\frac{m!}{m_1!\dotsm m_r!}\prod_{k=1}^m\frac{h^{|\tau_k|}\alpha(\tau_k)}{\sigma(\tau_k)}=\frac{h^{|\tau|-1}\alpha'(\tau)}{\sigma(\tau)} .
$$

This proves the claim.

*Step 2.* Let $x$ be as in (1), and let $h_0M<\rho$. Then $\|x(t)-y\|\le Mt$ for $0\le t\le h$: otherwise $\|x(t)-y\|$ would reach the value $\rho$ for the first time at some $t_1\le h$, although $\|x'\|\le M$ on $[0,t_1]$ and $Mt_1<\rho$. We show by induction on $q$
that for $0\le q\le p$ and $0<t\le h$

$$
x(t)=y+\sum_{|\tau|\le q}\frac{t^{|\tau|}}{\sigma(\tau)\gamma(\tau)}\,f_\tau(y)+O(t^{q+1}).
$$

For $q=0$ this is the bound just shown. Suppose that it holds for some $q<p$. By Step 1 with $t$ in place of $h$ and $\alpha=\frac1\gamma$, where $\alpha'(\tau)=\frac{|\tau|}{\gamma(\tau)}$,

$$
x'(t)=f(x(t))=\sum_{|\tau|\le q+1}\frac{|\tau|\,t^{|\tau|-1}}{\sigma(\tau)\gamma(\tau)}\,f_\tau(y)+O(t^{q+1}).
$$

Integration gives the formula for $q+1$. For $q=p$ and $t=h$ it is (1).

*Step 3.* Let $X_i$ be the stages near $y$. Let $\alpha_i(\tau)=\sum_ja_{ij}w_j(\tau)$. We show by induction on $q$ that for $0\le q<p$

$$
X_i=y+\sum_{|\tau|\le q}\frac{h^{|\tau|}\alpha_i(\tau)}{\sigma(\tau)}\,f_\tau(y)+O(h^{q+1})\qquad(1\le i\le s).
$$

For $q=0$ this holds by {prf:ref}`lem-local-runge-kutta-stages`(1). If it holds for $q$, then Step 1 gives

$$
h\,f(X_j)=\sum_{|\tau|\le q+1}\frac{h^{|\tau|}w_j(\tau)}{\sigma(\tau)}\,f_\tau(y)+O(h^{q+2}),
$$

because $\prod_k\alpha_j(\tau_k)=w_j([\tau_1,\dots,\tau_m])$. If $q+1<p$, we insert this into $X_i=y+\sum_ja_{ij}hf(X_j)$ and get the formula for $q+1$. For $q=p-1$ we insert it into $z=y+\sum_jb_jhf(X_j)$ and get (2).
:::

:::{prf:theorem} Order and rooted trees
:label: thm-order-and-rooted-trees

Let a Runge–Kutta method satisfy the row sum condition, and let $p\ge1$. The following are equivalent.

1. The method has order at least $p$.
1. For every rooted tree $\tau$ with at most $p$ vertices $w(\tau)=\dfrac1{\gamma(\tau)}$.
1. The condition of {prf:ref}`def-order-of-a-runge-kutta-method` holds for all autonomous equations $x'=f(x)$ in $\mathbb{R}^n$ with $n\le p$ and $x_0=0$ for which every component of $f$ is a product of coordinates.
:::

:::{prf:proof}
(2)$\Rightarrow$(1) By {prf:ref}`thm-reduction-to-autonomous-equations`(2) it suffices to consider autonomous equations. For these the claim follows from the two parts of {prf:ref}`thm-expansion-in-rooted-trees` with $K=\{x_0\}$. (1)$\Rightarrow$(3) is clear.

(3)$\Rightarrow$(2) Let $\tau$ be a rooted tree with $n\le p$ vertices. We write $\tau_v$ for the tree that consists of a vertex $v$ of $\tau$ and everything above it. So $\tau_v=[\tau_u\mid u\in N(v)]$, where $N(v)$ is the set of children of $v$. Consider the equation

$$
x_v'=\prod_{u\in N(v)}x_u\qquad(v\text{ a vertex of }\tau)
$$

in $\mathbb{R}^n$, whose coordinates are indexed by the vertices, with $x(0)=0$. For a leaf $v$ it is $x_v'=1$. The solution is $x_v(t)=\frac{t^{|\tau_v|}}{\gamma(\tau_v)}$. Indeed, since $|\tau_v|-1=\sum_{u\in N(v)}|\tau_u|$, the derivative of this function is

$$
\frac{|\tau_v|\,t^{|\tau_v|-1}}{\gamma(\tau_v)}=\prod_{u\in N(v)}\frac{t^{|\tau_u|}}{\gamma(\tau_u)} .
$$

The points $X_i$ with the coordinates $X_{i,v}=h^{|\tau_v|}\sum_ja_{ij}w_j(\tau_v)$ are stages at $0$ with the step $h$, because

$$
h\sum_ja_{ij}\prod_{u\in N(v)}X_{j,u}=h^{|\tau_v|}\sum_ja_{ij}\prod_{u\in N(v)}\Bigl(\sum_la_{jl}w_l(\tau_u)\Bigr)=X_{i,v} .
$$

They tend to $0$ for $h\to0$, so they are the stages near $0$ for small $h$. In the same way the coordinate of the next value at the root is $h^n\sum_ib_iw_i(\tau)=h^nw(\tau)$. So (3) gives $h^n\bigl(\frac1{\gamma(\tau)}-w(\tau)\bigr)=O(h^{p+1})$, and since $n\le p$, this implies
$w(\tau)=\frac1{\gamma(\tau)}$.
:::

:::{prf:corollary} Conditions for the orders $1$ to $4$
:label: cor-runge-kutta-order-conditions

Let a Runge–Kutta method satisfy the row sum condition. It has order at least $p$, where $1\le p\le4$, if and only if the following equations hold for all trees with at most $p$ vertices.

1. For $\bullet$: $\sum_ib_i=1$.
1. For $[\bullet]$: $\sum_ib_ic_i=\frac12$.
1. For $[\bullet,\bullet]$: $\sum_ib_ic_i^2=\frac13$. For $[[\bullet]]$: $\sum_{i,j}b_ia_{ij}c_j=\frac16$.
1. For $[\bullet,\bullet,\bullet]$: $\sum_ib_ic_i^3=\frac14$. For $[\bullet,[\bullet]]$: $\sum_{i,j}b_ic_ia_{ij}c_j=\frac18$. For $[[\bullet,\bullet]]$: $\sum_{i,j}b_ia_{ij}c_j^2=\frac1{12}$. For $[[[\bullet]]]$: $\sum_{i,j,l}b_ia_{ij}a_{jl}c_l=\frac1{24}$.
:::

:::{prf:proof}
These are all rooted trees with at most four vertices. The densities of the trees in (4) are $4$, $4\cdot2=8$, $4\cdot3=12$, and $4\cdot3\cdot2=24$, and those in (3) are $3$ and $3\cdot2=6$. The elementary weights are computed with $\sum_ja_{ij}w_j(\bullet)=c_i$. So this is
{prf:ref}`thm-order-and-rooted-trees`.
:::

The number of conditions grows fast: there are $9$, $20$, and $48$ rooted trees with $5$, $6$, and $7$ vertices.

:::{prf:theorem} Convergence of Runge–Kutta methods
:label: thm-convergence-of-runge-kutta-methods

1. Let $\sum_ib_i=1$ and $0\le c_i\le1$ for all $i$, let $f\colon[t_0,T]\times E\to E$ be continuous and Lipschitz in $y$, and let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$. Let $x_0,\dots,x_N$ be the points that the method gives for a grid with the mesh $H$ on $[t_0,T]$.
   Then $\max_n\|x(t_n)-x_n\|\to0$ for $H\to0$ and $x_0\to x(t_0)$.
1. Let the method satisfy the row sum condition, and let it have order at least $p$. Let $W\subseteq\mathbb{R}\times E$ be open, let $f\colon W\to E$ be of class $C^p$, and let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$. There are $C,h_1,\delta_1>0$ such that for every grid on
   $[t_0,T]$ with the mesh $H\le h_1$ and every $x_0\in E$ with $\|x_0-x(t_0)\|\le\delta_1$ the points $x_1,\dots,x_N$ of the method are defined, with the stages of
   {prf:ref}`lem-local-runge-kutta-stages` for the graph of $x$, and they satisfy

   $$
   \max_{0\le n\le N}\|x(t_n)-x_n\|\le C\bigl(\|x(t_0)-x_0\|+H^p\bigr).
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`prop-runge-kutta-stages` the increment function for $0<h\le h_*$ with a small $h_*$ is Lipschitz in $y$ with a constant that does not depend on $h$, and the method is consistent for $x$. So {prf:ref}`thm-convergence-of-one-step-methods`(3) applies.

(2) The graph $K=\{(t,x(t)):t_0\le t\le T\}$ is compact. Let $r$, $h_0$, $L$, and $F$ be as in {prf:ref}`lem-local-runge-kutta-stages` for this set. The map $g(t,y)=(1,f(t,y))$ on $W$ is of class $C^p$, and $u\mapsto(t+u,x(t+u))$ is a solution of the autonomous equation for $g$. By
{prf:ref}`thm-reduction-to-autonomous-equations`(1) the next value for $g$ at the point $(t,x(t))$ with the step $h$ has the second component $x(t)+h\,F(t,x(t),h)$. The stages for $g$ are at the distance $O(h)$ from $(t,x(t))$, uniformly in $t$, so they are the
stages near this point for small $h$. By {prf:ref}`thm-order-and-rooted-trees` the two sums in
{prf:ref}`thm-expansion-in-rooted-trees`, applied to $g$ and $K$, are equal. So there are $C_1$ and $h_2>0$ with

$$
\|x(t+h)-x(t)-h\,F(t,x(t),h)\|\le C_1h^{p+1}\qquad(0<h\le h_2,\ t_0\le t\le T-h).
$$

Hence the local truncation errors are at most $C_1H^p$ for $H\le h_2$, and {prf:ref}`cor-convergence-near-a-solution` gives the bound $G\bigl(\|x(t_0)-x_0\|,L,C_1H^p,T-t_0\bigr)$ for small $H$ and $\|x(t_0)-x_0\|$. By the definition of $G$ this is
$e^{L(T-t_0)}\|x(t_0)-x_0\|+C_1H^p\,G(0,L,1,T-t_0)$.
:::

(sec-explicit-runge-kutta-methods)=
## Explicit methods

:::{prf:proposition} Explicit methods with two stages
:label: prop-explicit-methods-with-two-stages

Consider an explicit method with two stages that satisfies the row sum condition. So $c_1=0$ and $a_{21}=c_2$.

1. The method has order $2$ if and only if $c_2\ne0$, $b_2=\frac1{2c_2}$, and $b_1=1-b_2$. The order is never larger than $2$.
1. For $c_2=1$ this is *Heun's method*

   $$
   z=y+\frac h2\bigl(f(t,y)+f(t+h,y+h\,f(t,y))\bigr),
   $$

   and for $c_2=\frac12$ it is the *modified Euler method*

   $$
   z=y+h\,f\bigl(t+\tfrac h2,y+\tfrac h2f(t,y)\bigr).
   $$
:::

:::{prf:proof}
By {prf:ref}`cor-runge-kutta-order-conditions` the order is at least $2$ if and only if $b_1+b_2=1$ and $b_2c_2=\frac12$. It is at most $2$ by {prf:ref}`prop-bounds-for-the-order-of-runge-kutta-methods`(2). In (2) we have $b_2=\frac12$ and $b_2=1$.
:::

:::{prf:theorem} Classical Runge–Kutta method
:label: thm-classical-runge-kutta-method

The explicit method with four stages

$$
\begin{aligned}
k_1&=f(t,y), & k_2&=f\bigl(t+\tfrac h2,y+\tfrac h2k_1\bigr),\\
k_3&=f\bigl(t+\tfrac h2,y+\tfrac h2k_2\bigr), & k_4&=f(t+h,y+h\,k_3),\\
z&=y+\tfrac h6\,(k_1+2k_2+2k_3+k_4)
\end{aligned}
$$

has order $4$. If $f$ does not depend on $y$, then $z-y$ is the value of Simpson's rule for the integral of $f$ over $[t,t+h]$.
:::

:::{prf:proof}
Here $c=(0,\frac12,\frac12,1)$, $b=(\frac16,\frac13,\frac13,\frac16)$, and the only coefficients $a_{ij}$ different from $0$ are $a_{21}=a_{32}=\frac12$ and $a_{43}=1$. So the row sum condition holds. The sums in {prf:ref}`cor-runge-kutta-order-conditions` with one index are

$$
\begin{aligned}
\sum_ib_i&=1, & \sum_ib_ic_i&=\tfrac16+\tfrac16+\tfrac16=\tfrac12,\\
\sum_ib_ic_i^2&=\tfrac1{12}+\tfrac1{12}+\tfrac16=\tfrac13, & \sum_ib_ic_i^3&=\tfrac1{24}+\tfrac1{24}+\tfrac16=\tfrac14 .
\end{aligned}
$$

The numbers $d_i=\sum_ja_{ij}c_j$ are $0,0,\frac14,\frac12$. So

$$
\sum_ib_id_i=\tfrac1{12}+\tfrac1{12}=\tfrac16,\qquad\sum_ib_ic_id_i=\tfrac1{24}+\tfrac1{12}=\tfrac18 .
$$

The numbers $\sum_ja_{ij}c_j^2$ are $0,0,\frac18,\frac14$, and $\sum_ja_{ij}d_j$ are $0,0,0,\frac14$. So the last two sums are $\frac1{24}+\frac1{24}=\frac1{12}$ and $\frac16\cdot\frac14=\frac1{24}$. Hence the order is at least $4$, and it is at most $4$ by
{prf:ref}`prop-bounds-for-the-order-of-runge-kutta-methods`(2). If $f=f(t)$, then $z-y=\frac h6\bigl(f(t)+4f(t+\frac h2)+f(t+h)\bigr)$.
:::

:::{prf:example} Orders in practice
:label: ex-runge-kutta-methods

For $x'=x$ with $x(0)=1$ one step of Heun's method multiplies the value by $1+h+\frac{h^2}2$, and one step of the classical method by $1+h+\frac{h^2}2+\frac{h^3}6+\frac{h^4}{24}$. These are the Taylor polynomials of $e^h$ of degrees $2$ and $4$. The errors $e-x_N$ at the time $1$ with
the step $h=\frac1N$ are as follows.

1. Heun's method: $0.015574$ for $N=5$, $0.004201$ for $N=10$, and $0.001091$ for $N=20$.
1. The classical method: $3.07\cdot10^{-5}$ for $N=5$, $2.08\cdot10^{-6}$ for $N=10$, and $1.36\cdot10^{-7}$ for $N=20$.

If the step is halved, the error is divided by about $2^2=4$ in the first case and by about $2^4=16$ in the second one. The classical method with $5$ steps and Heun's method with $10$ steps both compute $20$ values of $f$. The first result has five correct digits, and the second one has
three.
:::

(sec-collocation-methods)=
## Collocation and implicit methods of high order

:::{prf:theorem} Simplifying assumptions
:label: thm-simplifying-assumptions

For a Runge–Kutta method and integers $p,q,r\ge0$ consider the following conditions.

$$
\begin{aligned}
B(p)\colon&&\sum_ib_ic_i^{k-1}&=\frac1k&&(1\le k\le p),\\
C(q)\colon&&\sum_ja_{ij}c_j^{k-1}&=\frac{c_i^k}k&&(1\le i\le s,\ 1\le k\le q),\\
D(r)\colon&&\sum_ib_ic_i^{k-1}a_{ij}&=\frac{b_j}k\,(1-c_j^k)&&(1\le j\le s,\ 1\le k\le r).
\end{aligned}
$$

If $B(p)$, $C(q)$, and $D(r)$ hold with $p\ge1$, $q\ge1$, $p\le q+r+1$, and $p\le2q+2$, then the method has order at least $p$.
:::

:::{prf:proof}
The condition $C(1)$ is the row sum condition. By {prf:ref}`thm-order-and-rooted-trees` we have to show $w(\tau)=\frac1{\gamma(\tau)}$ for every rooted tree $\tau$ with at most $p$ vertices. We use induction on the number of *inner* vertices of $\tau$, that is, of vertices that are not
leaves. If there are none, or if the root is the only one, then the root has $k-1$ children for some $k\le p$, all of them leaves. So $w(\tau)=\sum_ib_ic_i^{k-1}=\frac1k=\frac1{\gamma(\tau)}$ by $B(p)$. Now suppose that the root has a child that is an inner vertex.

*First case.* There is an inner vertex $v$ different from the root whose children are all leaves and whose number $m$ of children is at most $q-1$. Let $\tau'$ be the tree in which the children of $v$ are joined to the parent of $v$ instead of $v$. Then the child $v$ of this parent is
replaced by $m+1$ leaves. In the stage weight of the parent with the index $i$, the vertex $v$ contributes the factor $\sum_ja_{ij}c_j^m$, which is $\frac1{m+1}c_i^{m+1}$ by $C(q)$. So $w(\tau)=\frac1{m+1}w(\tau')$. In the product for the density the factor $m+1$ of $v$ is replaced by $1$, and the factors
of all other vertices do not change. So $\gamma(\tau)=(m+1)\,\gamma(\tau')$. The tree $\tau'$ has as many vertices as $\tau$ and one inner vertex less, and the claim follows from the inductive hypothesis.

*Second case.* There is no such vertex. Let $u$ be a child of the root that is an inner vertex. Among the inner vertices of the tree that consists of $u$ and everything above it, one with the largest distance from $u$ has only leaves as children. Their number is at least $q$, so this tree has at
least $q+1$ vertices. Two such children $u$ would give $|\tau|\ge1+2(q+1)>p$. So there is exactly one, and $\tau=[\tau_1,\bullet,\dots,\bullet]$ with $|\tau_1|\ge q+1$ and with $k-1$ leaves, where $k\ge1$. Since $|\tau|=k+|\tau_1|\le p\le q+r+1$, we have $k\le r$. By $D(r)$

$$
w(\tau)=\sum_{i,j}b_ic_i^{k-1}a_{ij}w_j(\tau_1)=\frac1k\sum_jb_j(1-c_j^k)\,w_j(\tau_1)=\frac{w(\tau_1)-w(\tau_1')}k ,
$$

where $\tau_1'$ is the tree $\tau_1$ with $k$ additional leaves at the root. Both $\tau_1$ and $\tau_1'$ have one inner vertex less than $\tau$ and at most $p$ vertices. Let $n=|\tau|=|\tau_1'|$, so that $|\tau_1|=n-k$. Then $\gamma(\tau_1')=\frac n{n-k}\gamma(\tau_1)$ and
$\gamma(\tau)=n\,\gamma(\tau_1)$. By the inductive hypothesis

$$
w(\tau)=\frac1{k\,\gamma(\tau_1)}\Bigl(1-\frac{n-k}n\Bigr)=\frac1{n\,\gamma(\tau_1)}=\frac1{\gamma(\tau)} .
$$
:::

:::{prf:theorem} Collocation methods
:label: thm-collocation-methods

Let $c_1,\dots,c_s$ be different real numbers, and let $\ell_1,\dots,\ell_s$ be the polynomials of degree $s-1$ with $\ell_j(c_i)=1$ for $i=j$ and $\ell_j(c_i)=0$ for $i\ne j$. The Runge–Kutta method with

$$
a_{ij}=\int_0^{c_i}\ell_j(\theta)\,d\theta,\qquad b_j=\int_0^1\ell_j(\theta)\,d\theta
$$

is called the *collocation method* with the nodes $c_1,\dots,c_s$.

1. Let $f\colon W\to E$ be a map on a set $W\subseteq\mathbb{R}\times E$, let $(t,y)\in W$ and $h>0$, and let $X_1,\dots,X_s\in E$ with $(t+c_ih,X_i)\in W$. These points are stages at $(t,y)$ with the step $h$ if and only if there is a polynomial $u$ with coefficients in $E$ and of degree at most $s$ such that

   $$
   \begin{aligned}
   u(t)&=y, & u(t+c_ih)&=X_i,\\
   && u'(t+c_ih)&=f\bigl(t+c_ih,u(t+c_ih)\bigr)\qquad(1\le i\le s).
   \end{aligned}
   $$

   Then $u$ is unique, and the next value is $u(t+h)$.
1. A Runge–Kutta method with these numbers $c_1,\dots,c_s$ is the collocation method if and only if $B(s)$ and $C(s)$ hold.
1. Let $p\ge1$. The collocation method has order at least $p$ if and only if it satisfies $B(p)$, that is, if the quadrature formula $\sum_ib_ig(c_i)$ for $\int_0^1g(\theta)\,d\theta$ has degree of exactness at least $p-1$. So the order is at least $s$ and at most $2s$.
:::

:::{prf:proof}
For $0\le k<s$ we have $\theta^k=\sum_jc_j^k\ell_j(\theta)$ ({prf:ref}`thm-lagrange-interpolation`). So every polynomial $g$ with coefficients in $E$ and of degree less than $s$ satisfies

$$
g(\theta)=\sum_j\ell_j(\theta)\,g(c_j).
$$

(1) Let $X_i$ be stages, and let $k_j=f(t+c_jh,X_j)$. The polynomial $u$ with $u(t+\theta h)=y+h\sum_jk_j\int_0^\theta\ell_j$ has the values $u(t)=y$ and $u(t+c_ih)=X_i$, and $u'(t+\theta h)=\sum_jk_j\ell_j(\theta)$ has the value $k_i$ for $\theta=c_i$. Conversely, let $u$ be a polynomial as
described, and let $k_j=u'(t+c_jh)$. Then $u'(t+\theta h)=\sum_j\ell_j(\theta)\,k_j$, and integration gives $u(t+\theta h)=y+h\sum_jk_j\int_0^\theta\ell_j$. For $\theta=c_i$ this is the equation of the stages. So $u$ is determined by the $X_i$, and for $\theta=1$ we get the next value.

(2) Integration of $\theta^{k-1}=\sum_jc_j^{k-1}\ell_j(\theta)$ over $[0,c_i]$ and over $[0,1]$ gives $C(s)$ and $B(s)$ for the collocation method. For given nodes, $B(s)$ is a system of $s$ linear equations for $b_1,\dots,b_s$, and $C(s)$ is such a system for each row of $A$. The matrix $(c_j^{k-1})$ of these systems is invertible
by {prf:ref}`prop-vandermonde-determinant`. So there is only one method with these properties.

(3) If the order is at least $p$, then $B(p)$ holds and $p\le2s$ by {prf:ref}`prop-bounds-for-the-order-of-runge-kutta-methods`(1). Conversely, let $B(p)$ hold. Since $B(s)$ holds, we can assume $p\ge s$. Let $r=p-s$. We show $D(r)$. Let $1\le k\le r$ and

$$
d_j=\sum_ib_ic_i^{k-1}a_{ij}-\frac{b_j}k\,(1-c_j^k).
$$

For $1\le m\le s$ we have $k+m\le p$, so $C(s)$ and $B(p)$ give

$$
\begin{aligned}
\sum_jd_jc_j^{m-1}&=\frac1m\sum_ib_ic_i^{k+m-1}-\frac1k\Bigl(\frac1m-\frac1{k+m}\Bigr)\\
&=\frac1{m(k+m)}-\frac1{m(k+m)}=0 .
\end{aligned}
$$

So $d_j=0$ for all $j$, again by {prf:ref}`prop-vandermonde-determinant`. Since $B(p)$ says that the quadrature formula has degree of exactness at least $p-1$, we have $p\le2s$ ({prf:ref}`prop-interpolatory-quadrature`(3)). Now {prf:ref}`thm-simplifying-assumptions` with $q=s$ applies, because $p=q+r$ and
$p\le2q$.
:::

So the order of a collocation method is the number that one would expect from the quadrature formula alone, for an equation $x'=f(t)$. The best formulas are those of [](#sec-gaussian-quadrature).

:::{prf:corollary} Gauss, Radau, and Lobatto methods
:label: cor-gauss-radau-lobatto-methods

Consider quadrature formulas with $s$ nodes for the integral $\int_0^1g(\theta)\,d\theta$.

1. The collocation method whose nodes are those of the Gaussian formula has order $2s$. It is called the *Gauss method* with $s$ stages.
1. The collocation method whose nodes are those of the Gauss–Radau formula with the node $1$ has order $2s-1$. It is called the *Radau IIA method* with $s$ stages.
1. For $s\ge2$ the collocation method whose nodes are those of the Gauss–Lobatto formula has order $2s-2$. It is called the *Lobatto IIIA method* with $s$ stages.

For $s=1$ the Gauss method is the *implicit midpoint method* $z=y+h\,f\bigl(t+\frac h2,\frac{y+z}2\bigr)$, and the Radau IIA method is the implicit Euler method. For $s=2$ the Lobatto IIIA method is the trapezoidal method, and the coefficients of the Gauss method and of the Radau IIA method are

$$
\begin{aligned}
c&=\Bigl(\frac12-\frac{\sqrt3}6,\ \frac12+\frac{\sqrt3}6\Bigr), & b&=\Bigl(\frac12,\frac12\Bigr), &
A&=\begin{pmatrix}\frac14&\frac14-\frac{\sqrt3}6\\[2pt]\frac14+\frac{\sqrt3}6&\frac14\end{pmatrix},\\
c&=\Bigl(\frac13,1\Bigr), & b&=\Bigl(\frac34,\frac14\Bigr), &
A&=\begin{pmatrix}\frac5{12}&-\frac1{12}\\[2pt]\frac34&\frac14\end{pmatrix}.
\end{aligned}
$$
:::

:::{prf:proof}
The quadrature formula $\sum_ib_ig(c_i)$ of a collocation method is the interpolatory one. So by {prf:ref}`thm-collocation-methods`(3) the order is $d+1$, where $d$ is the degree of exactness of the formula with these nodes. By {prf:ref}`thm-gaussian-quadrature` and {prf:ref}`thm-gauss-radau-lobatto-quadrature` $d$
is at least $2s-1$, $2s-2$, and $2s-3$ in the three cases. It is not larger. For let $\omega_1$ be the product of the factors $\theta-c_i$ over all nodes $c_i$ that are not prescribed. The polynomials $\omega_1^2$, $(1-\theta)\,\omega_1^2$, and $\theta(1-\theta)\,\omega_1^2$ have the degrees $2s$, $2s-1$, and $2s-2$. They
vanish at all nodes, but their integrals over $[0,1]$ are positive.

For $s=1$ we have $\ell_1=1$ and $a_{11}=c_1$, $b_1=1$. The Gauss method has $c_1=\frac12$, so $X_1=y+\frac h2f(t+\frac h2,X_1)$ and $z=y+h\,f(t+\frac h2,X_1)$, and hence $X_1=\frac{y+z}2$. The Radau IIA method has $c_1=1$, so $X_1=z$. For $s=2$ the Lobatto nodes are $0$ and $1$, so $\ell_1=1-\theta$ and
$\ell_2=\theta$, and the rows of $A$ are $(0,0)$ and $(\frac12,\frac12)$, with $b=(\frac12,\frac12)$. So $X_1=y$ and $X_2=z$, and this is the trapezoidal method.

The nodes of the Gauss method with two stages are the zeros of $\theta^2-\theta+\frac16$, because this polynomial is orthogonal to $1$ and to $\theta$ on $[0,1]$. The nodes of the Radau IIA method are $1$ and $\frac13$, because $\int_0^1(\theta-1)(\theta-\frac13)\,d\theta=0$. In both cases the numbers above satisfy the
equations of $B(2)$ and $C(2)$, which are $b_1+b_2=1$, $b_1c_1+b_2c_2=\frac12$, $a_{i1}+a_{i2}=c_i$, and $a_{i1}c_1+a_{i2}c_2=\frac{c_i^2}2$. By {prf:ref}`thm-collocation-methods`(2) they are the coefficients of the collocation methods.
:::

For $x'=x$ one step of the Gauss method with two stages multiplies the value by $\bigl(1+\frac h2+\frac{h^2}{12}\bigr)/\bigl(1-\frac h2+\frac{h^2}{12}\bigr)$. A single step of the length $1$ gives $\frac{19}7=2.7143$ for $e=2.7183$, and two steps of the length $\frac12$ give $\bigl(\frac{61}{37}\bigr)^2=2.71804$.

% history

Runge's paper of 1895 starts from the midpoint rule and the trapezoidal rule for integrals and
replaces the unknown value of the solution by an approximate one, which gives the two methods of
{prf:ref}`prop-explicit-methods-with-two-stages`(2). He then combines such expressions to obtain
an agreement with the Taylor series up to the third order, and he also treats systems (pp. 168–174
of {cite}`Runge1895`).

McLachlan, Modin, Munthe-Kaas, and Verdier tell the history of the trees (Section 2 of
{cite}`McLachlanModinMuntheKaasVerdier2017`). They report that Cayley used rooted trees for the
elementary differentials in 1857, that Merson used them for Runge–Kutta methods in 1957, and that
Butcher found in 1963 the expansion of an arbitrary Runge–Kutta method, and with it the conditions
for the order in general. Bornemann gives a short recursive proof that these conditions are
sufficient (Theorem 3 of {cite}`Bornemann2002`).

Mitsui and Sugiura attribute the simplifying assumptions and
{prf:ref}`thm-simplifying-assumptions` to Butcher, and they use $B(s)$ and $C(s)$ as the
definition of a collocation method (Section 2 of {cite}`MitsuiSugiura1988`). Quarteroni, Sacco,
and Saleri describe the methods of Gauss, Radau, and Lobatto type with their coefficients for few
stages, and they state the orders without proofs (Section 11.8.3, pp. 514–516 of
{cite}`QuarteroniSaccoSaleri2000`).

An explicit method of order $p\ge5$ needs more than $p$ stages. Atkinson and Quarteroni, Sacco,
and Saleri give tables for small orders, without proofs, and refer to Butcher (Table 6.23, p. 424
of {cite}`Atkinson1989`) (Property 11.4, pp. 510–511 of {cite}`QuarteroniSaccoSaleri2000`).

% formalisation-note

Runge–Kutta methods are in the folder `RungeKutta` of `TauCeti/Analysis/ODE`: tableaux and stages, the Lipschitz condition and the error bound for explicit methods, the order and its reduction to autonomous equations, the elementary weights, the conditions $B$ and $C$, and collocation. The rooted trees with their densities and symmetries are in
the file `Basic.lean` of the folder `TauCeti/Combinatorics/ButcherTree`, and the symmetry of the higher derivatives is in the file `SymmetricFinite.lean` of the folder `TauCeti/Analysis/Calculus/IteratedFDeriv`. These files are by the Tau Ceti contributors. No declaration was found for the theorem that connects the order with the elementary weights, for the condition $D$, for the orders of the classical method and of the Gauss methods, or for the order of
collocation methods in terms of their quadrature formulas.
