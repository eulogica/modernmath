(sec-hamiltonian-systems)=
# Hamiltonian systems

A Hamiltonian system is a system of differential equations for positions $q$ and momenta $p$ that is given by the partial derivatives of
one function $H(q,p)$: the equations are $q'=\frac{\partial H}{\partial p}$ and $p'=-\frac{\partial H}{\partial q}$. For example, the
energy $H(q,p)=\frac{p^2}{2m}+\frac{kq^2}2$ of a mass $m$ on a spring gives $q'=\frac pm$ and $p'=-kq$, and this is Newton's equation
$mq''=-kq$.

The equations of motion of classical mechanics have this form if the forces come from a potential. Some consequences of the form are hard
to see in Newton's equations: the function $H$ is constant along the solutions if it does not depend on the time, the flow preserves
volumes, and a one-parameter group of symmetries gives a further constant of the motion.

This page contains the following statements.

* {prf:ref}`def-hamiltonian-system` and {prf:ref}`ex-oscillator-in-phase-space`: Hamilton's equations, the harmonic oscillator, and
  Newton's equations.
* {prf:ref}`def-legendre-transform` and {prf:ref}`thm-legendre-transform`: the Legendre transform.
* {prf:ref}`def-euler-lagrange-equations` and {prf:ref}`thm-from-lagrange-to-hamilton`: the Euler–Lagrange equations, and their equivalence
  with Hamilton's equations.
* {prf:ref}`thm-hamiltons-principle`: Hamilton's variational principle for both forms of the equations.
* {prf:ref}`prop-conservation-of-the-hamiltonian`: conservation of energy.
* {prf:ref}`def-poisson-bracket` and {prf:ref}`prop-rules-for-the-poisson-bracket`: the Poisson bracket, its rules, and the Jacobi
  identity.
* {prf:ref}`thm-first-integrals-and-poisson-brackets` and {prf:ref}`ex-angular-momentum-and-brackets`: first integrals, Poisson's theorem,
  and the angular momentum.
* {prf:ref}`thm-noether-for-lagrangians`: Noether's theorem.
* {prf:ref}`thm-liouville-and-recurrence-for-hamiltonian-systems`: Liouville's theorem and the recurrence of almost all solutions.
* {prf:ref}`thm-equilibria-of-hamiltonian-systems`: the stability of equilibria.

The changes of variables that preserve the form of Hamilton's equations are treated on [](#sec-canonical-transformations), and the systems
with one degree of freedom on [](#sec-conservative-systems-with-one-degree-of-freedom).

**Conventions.** Let $n\ge1$. The elements of $\mathbb{R}^n$ and $\mathbb{R}^{2n}$ are columns, $\langle x,y\rangle$ is the standard inner
product, and $|x|$ is the Euclidean norm. A point of $\mathbb{R}^{2n}$ is written $z=(q,p)$ with $q,p\in\mathbb{R}^n$. For a function $F$
of $q$, $p$, and possibly other variables, $\partial_qF$ and $\partial_pF$ are the columns of the partial derivatives with respect to
$q_1,\dots,q_n$ and $p_1,\dots,p_n$, and $\nabla F=(\partial_qF,\partial_pF)$. The derivatives with respect to other groups of variables
are written in the same way. For a map $w$ with values in $\mathbb{R}^n$, the matrix of its partial derivatives with respect to $q$ is
$D_qw$. The matrix

$$
J=J_n=\begin{pmatrix}0&1_n\\-1_n&0\end{pmatrix}
$$

is that of {prf:ref}`def-classical-groups`. It satisfies $J^{\mathsf T}=-J=J^{-1}$. An *interval* has more than one point.

(sec-hamiltons-equations)=
## Hamilton's equations

:::{prf:definition} Hamiltonian system
:label: def-hamiltonian-system

Let $W\subseteq\mathbb{R}\times\mathbb{R}^{2n}$ be open. A *Hamiltonian* on $W$ is a function $H\colon W\to\mathbb{R}$,
$(t,q,p)\mapsto H(t,q,p)$, that is continuous together with its partial derivatives of the first and the second order in the variables
$(q,p)$. Its *Hamiltonian vector field* is

$$
X_H\colon W\to\mathbb{R}^{2n},\qquad X_H=J\nabla H=(\partial_pH,-\partial_qH).
$$

*Hamilton's equations*, or the *canonical equations*, are the equations $z'=X_H(t,z)$, that is,

$$
q_i'=\frac{\partial H}{\partial p_i}(t,q,p),\qquad p_i'=-\frac{\partial H}{\partial q_i}(t,q,p)\qquad(i=1,\dots,n).
$$

They form a *Hamiltonian system* with $n$ *degrees of freedom*. The numbers $q_i$ are the *positions*, the numbers $p_i$ are the *momenta*,
and the space of the points $(q,p)$ is the *phase space*. If $W=\mathbb{R}\times U$ for an open set $U\subseteq\mathbb{R}^{2n}$ and $H$
does not depend on $t$, then the system is *autonomous*, and $H$ is regarded as a function of class $C^2$ on $U$.
:::

The field $X_H$ is continuous, and so is its derivative in the variables $z$. So it is locally Lipschitz in the state, every initial value
problem has exactly one maximal solution ({prf:ref}`thm-maximal-solution-ode`), and the solution is continuously differentiable in the
initial values ({prf:ref}`thm-differentiability-of-the-general-solution`). The bilinear form

$$
\Omega(u,v)=u^{\mathsf T}Jv=\langle a,d\rangle-\langle b,c\rangle\qquad\text{for }u=(a,b),\ v=(c,d)\in\mathbb{R}^{2n}
$$

is the *standard symplectic form*. Since $J^{\mathsf T}J=1_{2n}$, the field $X_H$ is determined by the equation
$\Omega(X_H(t,z),v)=\langle\nabla H(t,z),v\rangle$ for all $v\in\mathbb{R}^{2n}$.

:::{prf:example} Harmonic oscillator and Newton's equations
:label: ex-oscillator-in-phase-space

In (1) the position is a number, and in (2) it is a point of $\mathbb{R}^n$.

1. Let $m,\omega>0$, and consider on $\mathbb{R}^2$ the Hamiltonian $H(q,p)=\frac{p^2}{2m}+\frac{m\omega^2q^2}2$. Hamilton's equations are

   $$
   q'=\frac pm,\qquad p'=-m\omega^2q.
   $$

   The solution with the value $(q_0,p_0)$ at the time $0$ is

   $$
   q(t)=q_0\cos\omega t+\frac{p_0}{m\omega}\sin\omega t,\qquad p(t)=p_0\cos\omega t-m\omega q_0\sin\omega t,
   $$

   as one checks by differentiation. All solutions have the period $2\pi/\omega$. Along a solution $H$ has the constant value
   $E=H(q_0,p_0)$. If $E>0$, then the orbit is the ellipse $H=E$, which has the semi-axes $\sqrt{2E/(m\omega^2)}$ and $\sqrt{2mE}$ and
   encloses the area $2\pi E/\omega$. The map $(q_0,p_0)\mapsto(q(t),p(t))$ is linear with the determinant
   $\cos^2\omega t+\sin^2\omega t=1$. So it preserves areas.
1. Let $Q\subseteq\mathbb{R}^n$ be open, let $V\colon Q\to\mathbb{R}$ be of class $C^2$, and let $M$ be a positive definite real matrix,
   for example the diagonal matrix of the masses of point particles. Hamilton's equations for the function

   $$
   H(q,p)=\tfrac12\langle p,M^{-1}p\rangle+V(q)
   $$

   on $Q\times\mathbb{R}^n$ are $q'=M^{-1}p$ and $p'=-\nabla V(q)$. If $(q,p)$ is a solution, then $q$ solves *Newton's equation*
   $Mq''=-\nabla V(q)$. Conversely, if $q$ is a solution of Newton's equation, then $(q,Mq')$ is a solution of Hamilton's equations. The
   function $V$ is the *potential*, and $H$ is the sum of the *kinetic energy* $\frac12\langle q',Mq'\rangle$ and the *potential energy*
   $V(q)$.
:::

(sec-legendre-transform-and-lagrange)=
## The Legendre transform and Lagrange's equations

:::{prf:definition} Legendre transform
:label: def-legendre-transform

Let $D\subseteq\mathbb{R}^n$ be open, and let $f\colon D\to\mathbb{R}$ be a function of class $C^2$ such that the map
$\nabla f\colon D\to\mathbb{R}^n$ is injective and the Hessian matrix $\nabla^2f(v)$ is invertible for every $v\in D$. The *Legendre
transform* of $f$ is the function

$$
f^*\colon\nabla f(D)\to\mathbb{R},\qquad f^*(p)=\langle p,v\rangle-f(v),
$$

where $v\in D$ is the point with $\nabla f(v)=p$.
:::

For example, let $M$ be a positive definite matrix and $c\in\mathbb{R}$. The function $f(v)=\frac12\langle v,Mv\rangle-c$ on $\mathbb{R}^n$
has the gradient $p=Mv$, and $f^*(p)=\frac12\langle p,M^{-1}p\rangle+c$. The function $f(v)=e^v$ on $\mathbb{R}$ has the Legendre transform
$f^*(p)=p\log p-p$ on $(0,\infty)$.

:::{prf:theorem} Properties of the Legendre transform
:label: thm-legendre-transform

Let $f\colon D\to\mathbb{R}$ be as in {prf:ref}`def-legendre-transform`, and let $D'=\nabla f(D)$.

1. The set $D'$ is open, the function $f^*$ is of class $C^2$, and $\nabla f^*\colon D'\to D$ is the inverse map of $\nabla f$. So
   $\nabla^2f^*(\nabla f(v))=\nabla^2f(v)^{-1}$ for all $v\in D$.
1. The Legendre transform of $f^*$ is defined, and it is $f$.
1. Let $D$ be convex, and let $f\colon D\to\mathbb{R}$ be any function of class $C^2$ such that $\nabla^2f(v)$ is positive definite for
   every $v\in D$. Then the conditions of {prf:ref}`def-legendre-transform` hold, and

   $$
   \langle p,v\rangle\le f(v)+f^*(p)\qquad\text{for all }v\in D\text{ and }p\in D',
   $$

   with equality if and only if $p=\nabla f(v)$. So $f^*(p)=\max_{v\in D}(\langle p,v\rangle-f(v))$.
1. If moreover $D=\mathbb{R}^n$ and $f(v)/|v|\to\infty$ as $|v|\to\infty$, then $D'=\mathbb{R}^n$.
:::

:::{prf:proof}
(1) The map $\nabla f$ is of class $C^1$ and injective, and its derivatives $\nabla^2f(v)$ are invertible. By
{prf:ref}`cor-diffeomorphisms` the set $D'$ is open, and the inverse map $w\colon D'\to D$ is of class $C^1$. So
$f^*(p)=\langle p,w(p)\rangle-f(w(p))$ is of class $C^1$, and for $h\in\mathbb{R}^n$

$$
Df^*(p)h=\langle h,w(p)\rangle+\langle p,Dw(p)h\rangle-\langle\nabla f(w(p)),Dw(p)h\rangle=\langle h,w(p)\rangle,
$$

since $\nabla f(w(p))=p$. Hence $\nabla f^*=w$. This map is of class $C^1$, and $Dw(\nabla f(v))$ is the inverse matrix of $\nabla^2f(v)$.

(2) By (1) the function $f^*$ is of class $C^2$, its gradient $w$ is injective, and its Hessian matrices are invertible. Let $v\in D$ and
$p=\nabla f(v)$. Then $\nabla f^*(p)=v$, and the Legendre transform of $f^*$ has at $v$ the value $\langle v,p\rangle-f^*(p)=f(v)$.

(3) By {prf:ref}`thm-second-order-criterion-for-convexity` the function $f$ is strictly convex. So
{prf:ref}`thm-first-order-criterion-for-convexity` gives $\langle\nabla f(u)-\nabla f(v),u-v\rangle>0$ for $u\ne v$ in $D$, and $\nabla f$
is injective. Positive definite matrices are invertible. Let $p\in D'$, and let $v\in D$ be the point with $\nabla f(v)=p$. For $u\in D$
with $u\ne v$ the same theorem gives $f(u)>f(v)+\langle p,u-v\rangle$, and therefore
$\langle p,u\rangle-f(u)<\langle p,v\rangle-f(v)=f^*(p)$.

(4) Let $p\in\mathbb{R}^n$. The function $g(v)=f(v)-\langle p,v\rangle$ is continuous, and $g(v)\ge|v|(f(v)/|v|-|p|)$ tends to $\infty$ as
$|v|\to\infty$. So it has a minimum, at a point $v$. There $0=\nabla g(v)=\nabla f(v)-p$.
:::

:::{prf:definition} Euler–Lagrange equations
:label: def-euler-lagrange-equations

Let $N\subseteq\mathbb{R}\times\mathbb{R}^n\times\mathbb{R}^n$ be open. A *Lagrangian* on $N$ is a continuous function
$L\colon N\to\mathbb{R}$, $(t,q,v)\mapsto L(t,q,v)$, with continuous partial derivatives $\partial_qL$ and $\partial_vL$. A solution of the
*Euler–Lagrange equations* of $L$ is a curve $q\colon I\to\mathbb{R}^n$ of class $C^1$ on an interval $I$ with $(t,q(t),q'(t))\in N$ for
all $t\in I$ such that $t\mapsto\partial_vL(t,q(t),q'(t))$ is differentiable and

$$
\frac d{dt}\Bigl(\partial_vL(t,q(t),q'(t))\Bigr)=\partial_qL(t,q(t),q'(t))\qquad\text{for all }t\in I.
$$
:::

For $L(t,q,v)=\frac12\langle v,Mv\rangle-V(q)$ these equations are Newton's equation $Mq''=-\nabla V(q)$. The equations keep their form if
other coordinates are used for the positions, and for this reason they are convenient for systems with constraints, such as a pendulum.

:::{prf:theorem} Lagrangian and Hamiltonian equations
:label: thm-from-lagrange-to-hamilton

Let $L\colon N\to\mathbb{R}$ be a Lagrangian of class $C^2$ such that for all $t$ and $q$ the map $v\mapsto\partial_vL(t,q,v)$ is injective
on the set of the $v$ with $(t,q,v)\in N$, and such that the matrix $\bigl(\frac{\partial^2L}{\partial v_i\partial v_j}\bigr)$ is
invertible at every point of $N$.

1. The map $(t,q,v)\mapsto(t,q,\partial_vL(t,q,v))$ is a bijection of class $C^1$ from $N$ onto an open set
   $W\subseteq\mathbb{R}\times\mathbb{R}^{2n}$, and its inverse map is of class $C^1$. The function

   $$
   H\colon W\to\mathbb{R},\qquad H(t,q,p)=\langle p,v\rangle-L(t,q,v)\quad\text{for }p=\partial_vL(t,q,v),
   $$

   is of class $C^2$. For $p=\partial_vL(t,q,v)$ we have

   $$
   \partial_pH(t,q,p)=v,\qquad\partial_qH(t,q,p)=-\partial_qL(t,q,v),
   $$

   $$
   \frac{\partial H}{\partial t}(t,q,p)=-\frac{\partial L}{\partial t}(t,q,v).
   $$

1. If $q$ is a solution of the Euler–Lagrange equations of $L$ and $p(t)=\partial_vL(t,q(t),q'(t))$, then $(q,p)$ is a solution of
   Hamilton's equations for $H$. Every solution of Hamilton's equations for $H$ arises in this way from exactly one solution of the
   Euler–Lagrange equations. In particular the solutions of the Euler–Lagrange equations are of class $C^2$.
:::

:::{prf:proof}
(1) The map is of class $C^1$ and injective. Its derivative at a point is a block triangular matrix with the diagonal blocks $1$, $1_n$,
and $\bigl(\frac{\partial^2L}{\partial v_i\partial v_j}\bigr)$. So it is invertible, and the first claim is {prf:ref}`cor-diffeomorphisms`.
The inverse map has the form $(t,q,p)\mapsto(t,q,w(t,q,p))$ with a map $w$ of class $C^1$, and

$$
H(t,q,p)=\langle p,w(t,q,p)\rangle-L(t,q,w(t,q,p)).
$$

For fixed $t$ and $q$ this is the Legendre transform of $v\mapsto L(t,q,v)$, and $\partial_pH=w$ by {prf:ref}`thm-legendre-transform`(1).
By the chain rule

$$
\partial_qH=(D_qw)^{\mathsf T}p-\partial_qL-(D_qw)^{\mathsf T}\partial_vL=-\partial_qL,
$$

where the derivatives of $L$ are taken at $(t,q,w(t,q,p))$, because there $\partial_vL=p$. The derivative with respect to $t$ is computed
in the same way. So the partial derivatives of $H$ are of class $C^1$, and $H$ is of class $C^2$.

(2) Let $q$ be a solution of the Euler–Lagrange equations, and let $p(t)=\partial_vL(t,q(t),q'(t))$. Then
$q'(t)=w(t,q(t),p(t))=\partial_pH(t,q(t),p(t))$ by (1), and $p'(t)=\partial_qL(t,q(t),q'(t))=-\partial_qH(t,q(t),p(t))$. So $(q,p)$ solves
Hamilton's equations.

Conversely let $(q,p)$ be a solution of Hamilton's equations. Then $q'(t)=\partial_pH(t,q(t),p(t))=w(t,q(t),p(t))$. So $q$ is of class
$C^1$, we have $(t,q(t),q'(t))\in N$ and $p(t)=\partial_vL(t,q(t),q'(t))$, and the derivative of this function is

$$
-\partial_qH(t,q(t),p(t))=\partial_qL(t,q(t),q'(t)).
$$

Moreover $q'$ is differentiable with a continuous derivative, since $w$ is of class $C^1$ and $(q,p)$ is of class $C^1$.
:::

By {prf:ref}`thm-legendre-transform`(3) the conditions on $L$ hold if for all $t$ and $q$ the set of the $v$ with $(t,q,v)\in N$ is convex
and the matrix $\bigl(\frac{\partial^2L}{\partial v_i\partial v_j}\bigr)$ is positive definite. Let for example $Q\subseteq\mathbb{R}^n$ be
open, let $A(q)$ be a positive definite matrix whose entries are functions of class $C^2$ of $q\in Q$, and let $V\colon Q\to\mathbb{R}$ be
of class $C^2$. The Lagrangian

$$
L(q,v)=\tfrac12\langle v,A(q)v\rangle-V(q)
$$

gives $p=A(q)v$ and

$$
H(q,p)=\tfrac12\langle p,A(q)^{-1}p\rangle+V(q).
$$

So $H$ is the sum of the kinetic and the potential energy. For a pendulum of the mass $m$ and the length $\ell$, whose position is the
angle $q$ to the vertical, $L(q,v)=\frac12m\ell^2v^2+mg\ell\cos q$ and $H(q,p)=\frac{p^2}{2m\ell^2}-mg\ell\cos q$.

:::{prf:theorem} Hamilton's principle
:label: thm-hamiltons-principle

Let $a<b$ be real numbers.

1. Let $L\colon N\to\mathbb{R}$ be a Lagrangian, and let $q\colon[a,b]\to\mathbb{R}^n$ be a curve of class $C^1$ with $(t,q(t),q'(t))\in N$
   for all $t$. For every map $\xi\colon[a,b]\to\mathbb{R}^n$ of class $C^1$ with $\xi(a)=\xi(b)=0$ the function

   $$
   s\mapsto\int_a^bL\bigl(t,q(t)+s\xi(t),q'(t)+s\xi'(t)\bigr)\,dt
   $$

   is defined for small $|s|$ and differentiable at $s=0$. Its derivative at $0$ vanishes for all these $\xi$ if and only if $q$ is a
   solution of the Euler–Lagrange equations.
1. Let $H\colon W\to\mathbb{R}$ be a Hamiltonian, let $q\colon[a,b]\to\mathbb{R}^n$ be of class $C^1$, and let
   $p\colon[a,b]\to\mathbb{R}^n$ be continuous, with $(t,q(t),p(t))\in W$ for all $t$. For all maps $\xi$ as in (1) and all continuous maps
   $\eta\colon[a,b]\to\mathbb{R}^n$ the function

   $$
   s\mapsto\int_a^b\Bigl(\langle p+s\eta,q'+s\xi'\rangle-H(t,q+s\xi,p+s\eta)\Bigr)\,dt
   $$

   is defined for small $|s|$ and differentiable at $s=0$. Its derivative at $0$ vanishes for all these $\xi$ and $\eta$ if and only if
   $(q,p)$ is a solution of Hamilton's equations.
:::

:::{prf:proof}
We begin with a fact about continuous maps. Let $\alpha,\beta\colon[a,b]\to\mathbb{R}^n$ be continuous. Then

$$
\int_a^b\bigl(\langle\alpha,\xi\rangle+\langle\beta,\xi'\rangle\bigr)\,dt=0
$$ (eq-weak-derivative-of-the-momentum)

for all $\xi$ of class $C^1$ with $\xi(a)=\xi(b)=0$ if and only if $\beta$ is differentiable with $\beta'=\alpha$. Indeed, if
$\beta'=\alpha$, then the integral is $\langle\beta(b),\xi(b)\rangle-\langle\beta(a),\xi(a)\rangle=0$. Conversely suppose that
{eq}`eq-weak-derivative-of-the-momentum` holds for all $\xi$. Let $P(t)=\int_a^t\alpha(r)\,dr$. Integration by parts gives
$\int_a^b\langle\beta-P,\xi'\rangle\,dt=0$ for all $\xi$. Let $c=\frac1{b-a}\int_a^b(\beta-P)\,dt$ and $\xi(t)=\int_a^t(\beta-P-c)\,dr$.
This map is of class $C^1$ and vanishes at $a$ and $b$. Since $\int_a^b\langle c,\xi'\rangle\,dt=0$, we obtain
$\int_a^b|\beta-P-c|^2\,dt=0$. So $\beta=P+c$, and $\beta'=\alpha$.

(1) The set $K=\{(t,q(t),q'(t)):a\le t\le b\}$ is compact. So there is $\delta>0$ such that $N$ contains the compact set $K_\delta$ of all
points $(t,x,y)$ with $a\le t\le b$, $|x-q(t)|\le\delta$, and $|y-q'(t)|\le\delta$. Let $s$ be so small that $|s\xi|\le\delta$ and
$|s\xi'|\le\delta$ on $[a,b]$. The integrand has the derivative $\langle\partial_qL,\xi\rangle+\langle\partial_vL,\xi'\rangle$ with respect
to $s$, where the derivatives of $L$ are taken at a point of $K_\delta$. Since these are bounded on $K_\delta$,
{prf:ref}`thm-integrals-with-parameter`(2) shows that the derivative of the integral at $s=0$ is {eq}`eq-weak-derivative-of-the-momentum`
with $\alpha(t)=\partial_qL(t,q(t),q'(t))$ and $\beta(t)=\partial_vL(t,q(t),q'(t))$. So the claim follows from the fact.

(2) In the same way the derivative at $s=0$ is

$$
\int_a^b\Bigl(\langle\eta,q'-\partial_pH\rangle+\langle p,\xi'\rangle-\langle\partial_qH,\xi\rangle\Bigr)\,dt,
$$

where the derivatives of $H$ are taken at $(t,q(t),p(t))$. By the fact with $\alpha=-\partial_qH$ and $\beta=p$ it vanishes for all $\xi$
and $\eta$ if $(q,p)$ solves Hamilton's equations. Conversely suppose that it vanishes for all $\xi$ and $\eta$. With $\xi=0$ and
$\eta=q'-\partial_pH$ we obtain $\int_a^b|q'-\partial_pH|^2\,dt=0$ and hence $q'=\partial_pH$. With $\eta=0$ the fact gives
$p'=-\partial_qH$.
:::

The integral in (1) is the *action* of the curve. If a curve minimises the action among all curves of class $C^1$ with the same end points,
then the derivative in (1) is $0$, and the curve solves the Euler–Lagrange equations. A solution need not minimise the action.

:::{prf:proposition} Conservation of energy
:label: prop-conservation-of-the-hamiltonian

Let $H\colon W\to\mathbb{R}$ be a Hamiltonian.

1. Let $H$ be of class $C^1$ in all variables, and let $z\colon I\to\mathbb{R}^{2n}$ be a solution of Hamilton's equations. Then

   $$
   \frac d{dt}H(t,z(t))=\frac{\partial H}{\partial t}(t,z(t))\qquad\text{for all }t\in I.
   $$

1. Let $H\colon U\to\mathbb{R}$ be autonomous. Then $H$ is constant along every solution. If the level set $\{z\in U:H(z)=c\}$ is compact,
   then every maximal solution that meets it stays in it and is defined on $\mathbb{R}$.
:::

:::{prf:proof}
(1) The derivative is $\frac{\partial H}{\partial t}+\langle\nabla H,J\nabla H\rangle$ at $(t,z(t))$, and
$\langle x,Jx\rangle=x^{\mathsf T}Jx=0$ for every $x\in\mathbb{R}^{2n}$, because $J^{\mathsf T}=-J$.

(2) The first claim follows from (1). A maximal solution $z$ that meets the compact set $C=\{H=c\}$ stays in it. By
{prf:ref}`thm-solutions-leave-compact-sets`(3) it exists for all later times. The curve $t\mapsto z(-t)$ is a maximal solution of
Hamilton's equations for $-H$, and it stays in $C$. So $z$ exists for all earlier times too.
:::

(sec-poisson-brackets)=
## Poisson brackets and first integrals

:::{prf:definition} Poisson bracket
:label: def-poisson-bracket

Let $U\subseteq\mathbb{R}^{2n}$ be open, and let $F,G\colon U\to\mathbb{R}$ be differentiable. Their *Poisson bracket* is the function

$$
\{F,G\}=\langle\nabla F,J\nabla G\rangle=\sum_{i=1}^n\Bigl(\frac{\partial F}{\partial q_i}\frac{\partial G}{\partial p_i}-\frac{\partial F}{\partial
p_i}\frac{\partial G}{\partial q_i}\Bigr)
$$

on $U$. If $F$ and $G$ also depend on $t$, the bracket is formed for fixed $t$.
:::

:::{prf:proposition} Rules for the Poisson bracket
:label: prop-rules-for-the-poisson-bracket

Let $F,G,K\colon U\to\mathbb{R}$ be differentiable.

1. The bracket $\{F,G\}$ is bilinear, $\{G,F\}=-\{F,G\}$, and $\{F,GK\}=\{F,G\}K+G\{F,K\}$.
1. The coordinates satisfy $\{q_i,q_j\}=\{p_i,p_j\}=0$ and $\{q_i,p_j\}=\delta_{ij}$, where $\delta_{ij}$ is $1$ for $i=j$ and $0$ for
   $i\ne j$. Moreover $\{q_i,F\}=\frac{\partial F}{\partial p_i}$ and $\{p_i,F\}=-\frac{\partial F}{\partial q_i}$. So Hamilton's equations
   are $q_i'=\{q_i,H\}$ and $p_i'=\{p_i,H\}$.
1. Let $F$ and $G$ be of class $C^2$. Then $\{F,G\}=DF\,X_G=\Omega(X_F,X_G)$ for the standard symplectic form
   $\Omega(u,v)=u^{\mathsf T}Jv$.
1. Let $F$, $G$, and $K$ be of class $C^2$. Then the *Jacobi identity*

   $$
   \{\{F,G\},K\}+\{\{G,K\},F\}+\{\{K,F\},G\}=0
   $$

   holds.
1. Let $F$ and $G$ be of class $C^2$. Then the Lie bracket of the fields $X_F$ and $X_G$ is $[X_F,X_G]=-X_{\{F,G\}}$.
:::

:::{prf:proof}
(1) and (2) follow from the definition, from $J^{\mathsf T}=-J$, and from the product rule $\nabla(GK)=K\nabla G+G\nabla K$.

(3) The first equation is the definition. Moreover
$\Omega(J\nabla F,J\nabla G)=\langle J\nabla F,J(J\nabla G)\rangle=\langle\nabla F,J\nabla G\rangle$, because $J^{\mathsf T}J=1_{2n}$.

(4) Let $f$, $g$, and $k$ be the gradients of $F$, $G$, and $K$ at a point, and let $A$, $B$, and $C$ be their Hessian matrices there. They
are symmetric. For $u\in\mathbb{R}^{2n}$ the derivative of $\{F,G\}=\langle\nabla F,J\nabla G\rangle$ in the direction $u$ is

$$
\langle Au,Jg\rangle+\langle f,JBu\rangle=\langle u,AJg-BJf\rangle .
$$

So

$$
\nabla\{F,G\}=AJg-BJf ,
$$ (eq-gradient-of-the-poisson-bracket)

and $\{\{F,G\},K\}=\langle AJg,Jk\rangle-\langle BJf,Jk\rangle$. By cyclic exchange

$$
\{\{G,K\},F\}=\langle BJk,Jf\rangle-\langle CJg,Jf\rangle,
$$

$$
\{\{K,F\},G\}=\langle CJf,Jg\rangle-\langle AJk,Jg\rangle .
$$

The sum of the three expressions is $0$, since $A$, $B$, and $C$ are symmetric.

(5) The derivatives of $X_F=J\nabla F$ and $X_G=J\nabla G$ are $JA$ and $JB$. So by {prf:ref}`def-lie-bracket-of-differentiable-fields` and
{eq}`eq-gradient-of-the-poisson-bracket`

$$
{}[X_F,X_G]=JB\,Jf-JA\,Jg=-J\nabla\{F,G\}=-X_{\{F,G\}} .
$$
:::

:::{prf:theorem} First integrals and Poisson brackets
:label: thm-first-integrals-and-poisson-brackets

Let $H\colon W\to\mathbb{R}$ be a Hamiltonian. A function $F\colon W\to\mathbb{R}$ is a *first integral*, or a *constant of the motion*,
of Hamilton's equations if $t\mapsto F(t,z(t))$ is constant for every solution $z$.

1. Let $F\colon W\to\mathbb{R}$ be of class $C^1$. For every solution $z$ of Hamilton's equations

   $$
   \frac d{dt}F(t,z(t))=\Bigl(\frac{\partial F}{\partial t}+\{F,H\}\Bigr)(t,z(t)) .
   $$

   So $F$ is a first integral if and only if $\frac{\partial F}{\partial t}+\{F,H\}=0$ on $W$.
1. (Poisson's theorem) If $F,G\colon W\to\mathbb{R}$ are first integrals of class $C^2$, then $\{F,G\}$ is a first integral.
1. Let $H\colon U\to\mathbb{R}$ be autonomous, and let $F\colon U\to\mathbb{R}$ be of class $C^2$. The function $F$ is constant along the
   solutions of $z'=X_H(z)$ if and only if $H$ is constant along the solutions of $z'=X_F(z)$. Both are equivalent to $\{F,H\}=0$, and they
   imply $[X_F,X_H]=0$.
:::

:::{prf:proof}
(1) The derivative is $\frac{\partial F}{\partial t}+\langle\nabla F,J\nabla H\rangle$ at $(t,z(t))$. If $F$ is a first integral, this
function vanishes at every point of $W$, because there is a solution through every point.

(2) The function $\{F,G\}$ is of class $C^1$. The second derivatives of $F$ and $G$ are symmetric, and so the definition of the bracket
gives $\frac{\partial}{\partial t}\{F,G\}=\{\frac{\partial F}{\partial t},G\}+\{F,\frac{\partial G}{\partial t}\}$. By (1) we have
$\frac{\partial F}{\partial t}=-\{F,H\}$ and $\frac{\partial G}{\partial t}=-\{G,H\}$. With
{prf:ref}`prop-rules-for-the-poisson-bracket`(1) we obtain

$$
\frac{\partial}{\partial t}\{F,G\}+\{\{F,G\},H\}=\{\{H,F\},G\}+\{\{G,H\},F\}+\{\{F,G\},H\}=0
$$

by the Jacobi identity for fixed $t$. So $\{F,G\}$ is a first integral by (1).

(3) By (1) both conditions are equivalent to $\{F,H\}=-\{H,F\}=0$. The last claim is {prf:ref}`prop-rules-for-the-poisson-bracket`(5).
:::

Item (3) is a form of Noether's theorem: if the Hamiltonian is invariant under the flow of $X_F$, then $F$ is a first integral. Poisson's
theorem can give new first integrals from known ones, as in the next example, but often the bracket is a constant or a function of the
known integrals.

:::{prf:example} Angular momentum
:label: ex-angular-momentum-and-brackets

Let $n=3$. The *angular momentum* of a point with the position $q$ and the momentum $p$ is the vector $\ell=q\times p$ with the components

$$
\ell_1=q_2p_3-q_3p_2,\qquad\ell_2=q_3p_1-q_1p_3,\qquad\ell_3=q_1p_2-q_2p_1 .
$$

1. The gradients of $\ell_1$ and $\ell_2$ give $\{\ell_1,\ell_2\}=p_2q_1-q_2p_1=\ell_3$, and by cyclic exchange $\{\ell_2,\ell_3\}=\ell_1$
   and $\{\ell_3,\ell_1\}=\ell_2$. So if two components of the angular momentum are first integrals of a Hamiltonian system, then the third
   one is a first integral, by {prf:ref}`thm-first-integrals-and-poisson-brackets`(2).
1. The Hamiltonian vector field of $\ell_3$ is $q'=(-q_2,q_1,0)$, $p'=(-p_2,p_1,0)$. Its solutions are the simultaneous rotations of $q$
   and $p$ about the third axis. So if the domain of an autonomous Hamiltonian is invariant under these rotations, then $\ell_3$ is a first
   integral of the system if and only if the Hamiltonian is invariant under them.
1. Let $m>0$, let $V\colon(0,\infty)\to\mathbb{R}$ be of class $C^2$, and let $H(q,p)=\frac{|p|^2}{2m}+V(|q|)$ for $q\ne0$. This
   Hamiltonian is invariant under all rotations. So $\ell$ is constant along every solution. Since $\langle q,\ell\rangle=0$, a solution
   with $\ell\ne0$ stays in the plane through the origin that is orthogonal to $\ell$. The segment from $0$ to $q(t)$ sweeps out area in
   this plane at the constant rate $\frac12|q\times q'|=\frac{|\ell|}{2m}$. For $V(r)=-k/r$ with $k>0$ this is Kepler's second law.
:::

:::{prf:theorem} Noether's theorem
:label: thm-noether-for-lagrangians

Let $L\colon N\to\mathbb{R}$ be a Lagrangian, and let $G\subseteq\mathbb{R}\times\mathbb{R}^n$ be an open set with $(t,q)\in G$ for all
$(t,q,v)\in N$.

1. Let $\xi\colon G\to\mathbb{R}^n$ and $B\colon G\to\mathbb{R}$ be of class $C^1$ such that for all $(t,q,v)\in N$

   $$
   \langle\partial_qL,\xi\rangle+\Bigl\langle\partial_vL,\frac{\partial\xi}{\partial t}+(D_q\xi)v\Bigr\rangle=\frac{\partial B}{\partial t}+\langle\partial_qB,v\rangle,
   $$

   where the derivatives of $L$ are taken at $(t,q,v)$ and the other functions at $(t,q)$. Then

   $$
   t\mapsto\bigl\langle\partial_vL(t,q(t),q'(t)),\xi(t,q(t))\bigr\rangle-B(t,q(t))
   $$

   is constant for every solution $q$ of the Euler–Lagrange equations.
1. Let $N=I\times Q\times\mathbb{R}^n$ for an open interval $I$ and an open set $Q\subseteq\mathbb{R}^n$, and let
   $\xi\colon Q\to\mathbb{R}^n$ be a field of class $C^1$ with the local flow $\varphi_s$. Suppose that
   $L(t,\varphi_s(q),D\varphi_s(q)v)=L(t,q,v)$ for all $(t,q,v)\in N$ and all $s$ for which $\varphi_s(q)$ is defined. Then
   $t\mapsto\langle\partial_vL(t,q(t),q'(t)),\xi(q(t))\rangle$ is constant for every solution $q$ of the Euler–Lagrange equations.
:::

:::{prf:proof}
(1) Let $q$ be a solution. By the product rule, the chain rule, and the Euler–Lagrange equations the function
$t\mapsto\langle\partial_vL(t,q,q'),\xi(t,q)\rangle$ has the derivative

$$
\langle\partial_qL,\xi\rangle+\Bigl\langle\partial_vL,\frac{\partial\xi}{\partial t}+(D_q\xi)q'\Bigr\rangle=\frac{\partial B}{\partial
t}+\langle\partial_qB,q'\rangle ,
$$

and this is the derivative of $t\mapsto B(t,q(t))$.

(2) Let $(t,q,v)\in N$. By {prf:ref}`thm-differentiability-of-the-general-solution` the maps $s\mapsto\varphi_s(q)$ and
$s\mapsto D\varphi_s(q)v$ have at $s=0$ the derivatives $\xi(q)$ and $D\xi(q)v$. So the derivative of the equation for $L$ at $s=0$ is the
condition in (1) with $B=0$.
:::

For example, suppose that $L$ does not depend on the coordinate $q_j$. Then the condition in (1) holds for the constant field $\xi=e_j$ and
$B=0$, and the momentum $\partial L/\partial v_j$ is constant along the solutions. For a particle with $L=\frac m2|v|^2-V(|q|)$ in
$\mathbb{R}^3$ the rotations about the axes give the components of the angular momentum.

(sec-liouville-and-equilibria)=
## Liouville's theorem and equilibria

:::{prf:theorem} Liouville's theorem and recurrence
:label: thm-liouville-and-recurrence-for-hamiltonian-systems

1. Let $H\colon W\to\mathbb{R}$ be a Hamiltonian, and let $\Phi$ be the general solution of Hamilton's equations. For $s,t\in\mathbb{R}$
   let $\Omega_{t,s}$ be the open set of all $z\in\mathbb{R}^{2n}$ for which $\Phi(t,s,z)$ is defined. Then $\det D_z\Phi(t,s,z)=1$ for all
   $z\in\Omega_{t,s}$, and $\lambda(\Phi(t,s,B))=\lambda(B)$ for the Lebesgue measure $\lambda$ and every Borel set
   $B\subseteq\Omega_{t,s}$.
1. Let $H\colon U\to\mathbb{R}$ be autonomous, let $\varphi_t(z)$ be the solution with the value $z$ at the time $0$, and let
   $S\subseteq U$ be a Borel set of finite Lebesgue measure such that $\varphi_t(z)$ is defined and belongs to $S$ for all $z\in S$ and
   $t\in\mathbb{R}$. For almost every $z\in S$ there is a sequence $t_k\to\infty$ with $\varphi_{t_k}(z)\to z$. In particular this holds
   for $S=\{z\in U:H(z)\le c\}$ if this set is compact.
:::

:::{prf:proof}
(1) The divergence of $X_H$ in the variables $z$ is

$$
\sum_{i=1}^n\Bigl(\frac{\partial}{\partial q_i}\frac{\partial H}{\partial p_i}-\frac{\partial}{\partial p_i}\frac{\partial H}{\partial q_i}\Bigr)=0,
$$

and both claims are {prf:ref}`thm-liouville-formula-flow`.

(2) By (1) the map $\varphi_1$ is a bijection of $S$ that preserves the restriction of $\lambda$ to $S$, with the inverse $\varphi_{-1}$.
Let $B_1,B_2,\dots$ be the open balls with rational centres and rational radii. By {prf:ref}`thm-poincare-recurrence`(1) there is for every
$j$ a null set $N_j\subseteq S\cap B_j$ such that for every $z\in S\cap B_j$ outside $N_j$ we have $\varphi_k(z)\in B_j$ for infinitely
many natural numbers $k$. Let $z\in S$ be a point outside the null set $\bigcup_jN_j$. Every neighbourhood of $z$ contains a ball $B_j$
with $z\in B_j$, and so it contains $\varphi_k(z)$ for infinitely many $k$. This gives the sequence.

Let $S=\{H\le c\}$ be compact. Every level set $\{H=c'\}$ with $c'\le c$ is a closed subset of $S$ and hence compact. So $S$ satisfies the
conditions by {prf:ref}`prop-conservation-of-the-hamiltonian`(2).
:::

For an autonomous Hamiltonian on $\mathbb{R}^{2n}$ with bounded second derivatives item (1) is also {prf:ref}`ex-volume-of-flows`(2), where
the Hamiltonian field has the same sign as here.

:::{prf:theorem} Equilibria of Hamiltonian systems
:label: thm-equilibria-of-hamiltonian-systems

Let $H\colon U\to\mathbb{R}$ be an autonomous Hamiltonian.

1. The equilibria of $z'=X_H(z)$ are the critical points of $H$. None of them is asymptotically stable.
1. If $H$ has a strict local minimum or a strict local maximum at $z_*$, then $z_*$ is a stable equilibrium.
1. (Lagrange–Dirichlet theorem) Let $Q\subseteq\mathbb{R}^n$ be open, let $V\colon Q\to\mathbb{R}$ be of class $C^2$, let $B(q)$ be a
   positive definite matrix whose entries are functions of class $C^2$ of $q\in Q$, and let $H(q,p)=\frac12\langle p,B(q)p\rangle+V(q)$ on
   $Q\times\mathbb{R}^n$. The equilibria are the points $(q_*,0)$ with $\nabla V(q_*)=0$. If $V$ has a strict local minimum at $q_*$, then
   $(q_*,0)$ is stable.
:::

:::{prf:proof}
(1) The matrix $J$ is invertible. So $X_H(z)=J\nabla H(z)=0$ if and only if $\nabla H(z)=0$. Suppose that an equilibrium $z_*$ is
asymptotically stable, and let $B$ be its basin of attraction, which is an open set ({prf:ref}`prop-basin-of-attraction`(1)). For $z\in B$
the function $H$ is constant along the solution through $z$, which tends to $z_*$. So $H(z)=H(z_*)$. Hence $H$ is constant on the open set
$B$, and $X_H=0$ on $B$. All points of $B$ are equilibria, and only one of them belongs to the basin of $z_*$. This is a contradiction.

(2) At a strict local minimum or maximum the gradient is $0$. Let $F=H$ or $F=-H$ be the function with a strict local minimum at $z_*$. In
a neighbourhood of $z_*$ it is a Lyapunov function for $z_*$, because $DF\,X_H=\pm\langle\nabla H,J\nabla H\rangle=0$. So $z_*$ is stable
by {prf:ref}`thm-lyapunov-stability-theorem`(1).

(3) We have $\partial_pH=B(q)p$, which is $0$ if and only if $p=0$, and $\partial_qH(q,0)=\nabla V(q)$. This gives the equilibria. If
$V(q)>V(q_*)$ for all $q\ne q_*$ in a neighbourhood $Q_*$ of $q_*$, then $H(q,p)\ge V(q)\ge V(q_*)=H(q_*,0)$ for $q\in Q_*$ and
$p\in\mathbb{R}^n$. Equality in the first place holds only for $p=0$, and equality in the second place only for $q=q_*$. So (3) follows
from (2).
:::

The word *strict* in (2) cannot be omitted. For $H(q,p)=\frac12p^2$ on $\mathbb{R}^2$ every point $(q_0,0)$ is a local minimum, and the
solutions $(q_0+tp_0,p_0)$ with $p_0\ne0$ are unbounded. An equilibrium that is neither a local minimum nor a local maximum can be stable
as well. For $H=\frac12(q_1^2+p_1^2)-\frac12(q_2^2+p_2^2)$ on $\mathbb{R}^4$ all solutions have the period $2\pi$ and a constant distance
from the equilibrium $0$.

% history

Hamilton introduced the function that now bears his name in an essay of 1835. For a system of points that attract or repel each other it is
the difference $H=F-U$ of a function $F$ of the momenta and the force function $U$, and the equations of motion take the form of
{prf:ref}`def-hamiltonian-system` (art. 3 of {cite}`Hamilton1835`). The essay obtains them from the equations of motion in general
coordinates, which it attributes to Lagrange (art. 2 of {cite}`Hamilton1835`), and it derives that $H$ is constant along the motion (art. 6
of {cite}`Hamilton1835`). Hamilton also says there, without a calculation, that the equations in Lagrange's form follow if the variation of
his integral vanishes for fixed times and fixed end positions (art. 4 of {cite}`Hamilton1835`). Jacobi explained the equations and this
principle in his lectures on dynamics, which Clebsch published in 1866, and he says that Hamilton was the first to start from the
principle. He also says that Poisson had introduced the momenta as new variables in a memoir on the variation of the constants, and that he
had not noticed that the right-hand sides are the derivatives of one function (Lectures 8 and 9, pp. 58–71 of {cite}`Jacobi1866`). Cartan
derived the canonical equations in 1922 from a variational problem for curves in the phase space whose positions are fixed at the end
points (Chapter II, § 16 of {cite}`CartanE1922`). In the book of Teta the values of the momenta are fixed there as well (Proposition 1.2 of
{cite}`Teta2018`). Evans treats the Lagrangian form for curves that minimise the action, and the Legendre transform for convex functions
that need not be differentiable (Section 3.3 of {cite}`Evans2010`). Rockafellar shows for which convex functions the Legendre transform,
computed by means of the inverse map of the gradient, is such a supremum and is a one-to-one correspondence (Section 26 of
{cite}`Rockafellar1970`).

In a memoir printed in 1818 Poisson says that he had proved in an earlier memoir, by a proof that he calls very complicated, that his
bracket of two constants of integration does not depend on the time. He states this again, and he proves the corresponding fact for the
expressions that are now called Lagrange brackets (§ I, nos. 1–3 of {cite}`Poisson1816`). The earlier memoir, which he had read in 1809,
was not seen for this page. Jacobi says in his lectures that he had found the theorem himself and then noticed that it had been known for
thirty years, but only as an auxiliary result of the theory of perturbations. He emphasises that it gives in general a third integral from
two known ones (Lecture 34, pp. 268–270 of {cite}`Jacobi1866`). The identity for three functions is in his treatise on partial differential
equations of the first order, which was printed after his death (§ 26 of {cite}`Jacobi1862`). The proof of the identity in the text
computes with Hessian matrices. Katok and Hasselblatt argue instead that the sum contains no second derivatives (Proposition 5.5.17 of
{cite}`KatokHasselblatt1995`). They and Lee treat Hamiltonian systems on symplectic manifolds (Chapter 22 of {cite}`Lee2013`).

Noether's paper of 1918 is about integrals in several independent variables that are invariant under a group of transformations. It proves
that a group with finitely many parameters gives as many identities for the Euler–Lagrange expressions, and it proves the converse (§§ 1–3
of {cite}`Noether1918`). For one independent variable the identities say that certain functions are constant along the solutions. The proof
in the text is that of Teschl, with an additional term $B$ (Theorem 8.9 of {cite}`Teschl2012`). His book is cited in the preliminary
version that its author has posted.

Liouville proved in 1838 a formula for the determinant of the derivatives of the solutions with respect to the constants of integration,
from which the preservation of volume follows (pp. 347–349 of {cite}`Liouville1838`). Poincaré derived the recurrence of the motion from it
in his memoir on the three-body problem (§ 8 of {cite}`Poincare1890TroisCorps`). Arnold and Avez call the preservation of volume by a
Hamiltonian flow Liouville's theorem (1.10, pp. 3–4 of {cite}`ArnoldAvez1968`). Dirichlet proved in 1846 that an equilibrium is stable at a
maximum of the force function, that is, at a minimum of the potential. He objects to the proof of Lagrange, which keeps only the terms of
the second order, and writes that, as far as he knows, all later authors had repeated it without an essential change (pp. 5–8 of the
reprint of {cite}`Dirichlet1846Gleichgewicht`). His own argument uses only the energy and the minimum on the boundary of a neighbourhood,
as the proof in the text does. Ahmad and Ambrosetti prove the theorem for the equation $q''=-\nabla V(q)$ (Section 12.4 of
{cite}`AhmadAmbrosetti2015`).

% formalisation-note

The linked results are formalised in Tau Ceti by the Tau Ceti contributors, except for the determinant of a symplectic matrix, which is in
the file `LinearAlgebra/SymplecticGroup.lean` of Mathlib. Symplectic forms, Hamiltonian vector fields, and Poisson brackets on
finite-dimensional spaces are in the folder `Geometry/Symplectic/Hamiltonian` of Tau Ceti, and for the standard form, with the signs of
this page, in its file `Standard.lean`. Lagrangians on a normed space, where the momenta are elements of the dual space, are in the files
`EulerLagrange.lean`, `LagrangianAction.lean`, and `Noether.lean`, and `Bracket.lean` has the Jacobi identity for functions on manifolds with
a closed nondegenerate two-form. The stability of a strict minimum of the Hamiltonian is in `Stability.lean`. The Legendre transform as a
supremum, for strictly convex functions that grow faster than the norm, is in `Analysis/Convex/Superlinear.lean`. The recurrence for
Hamiltonian flows is in `Geometry/Symplectic/Manifold/Recurrence.lean`. Hamilton's principle for curves in the phase space, as in
{prf:ref}`thm-hamiltons-principle`(2), was not found.
