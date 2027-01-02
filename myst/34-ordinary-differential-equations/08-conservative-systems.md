(sec-conservative-systems-with-one-degree-of-freedom)=
# Conservative systems with one degree of freedom

A conservative system with one degree of freedom is the equation $x''=-V'(x)$ for the position $x$ of a point on a line whose acceleration
is given by a potential $V$. The pendulum $\theta''=-\sin\theta$ with the potential $V(\theta)=-\cos\theta$ is an example.

The sum $\frac12x'^2+V(x)$ of the kinetic and the potential energy is constant along every solution. So one can read off from the graph of
$V$ how the point moves. In a valley of the graph it oscillates between two turning points, and the time that it needs for this is an
integral. Near a hill of the graph it slows down, and if its energy is exactly the height of the hill, then it approaches the top but never
reaches it.

This page contains the following statements.

* {prf:ref}`def-conservative-equation` and {prf:ref}`prop-energy-of-a-conservative-equation`: the equation, its phase plane, the
  conservation of energy, and the symmetry of the motion in time.
* {prf:ref}`thm-solutions-by-quadrature`: the solution of the equation by an integral.
* {prf:ref}`thm-oscillations-between-turning-points`: oscillations between two turning points, and their period.
* {prf:ref}`thm-limits-of-the-period` and {prf:ref}`thm-isochronous-potentials`: the period of small and of very slow oscillations, and the
  potentials for which the period does not depend on the energy.
* {prf:ref}`thm-equilibria-of-conservative-equations`: the equilibria, and the solutions near them.
* {prf:ref}`def-homoclinic-and-heteroclinic-orbits` and {prf:ref}`prop-homoclinic-orbits-of-conservative-equations`: orbits that connect
  equilibria.
* {prf:ref}`thm-planar-hamiltonian-systems` and {prf:ref}`ex-predator-prey-equations`: Hamiltonian systems in the plane, and the
  predator-prey equations.
* {prf:ref}`thm-conservative-equation-with-friction`: the equation with friction.
* {prf:ref}`ex-pendulum-phase-portrait` and {prf:ref}`ex-duffing-equation`: the pendulum without friction, and Duffing's equation.

**Conventions.** On this page $I\subseteq\mathbb{R}$ is a nonempty open interval, which may be unbounded, and $V\colon I\to\mathbb{R}$ is a
function of class $C^2$. A point of the plane is written $(x,y)$. The *orbit* of a point for an autonomous equation is the set of the
values of the maximal solution through this point. Two orbits are equal or disjoint ({prf:ref}`prop-autonomous-solutions-ode`(2)). An orbit
is *closed* if it is the orbit of a periodic solution that is not constant.

(sec-energy-of-a-conservative-equation)=
## The energy

:::{prf:definition} Conservative equation
:label: def-conservative-equation

The *conservative equation* with the *potential* $V$ is

$$
x''=-V'(x).
$$

It is equivalent to the system $x'=y$, $y'=-V'(x)$ on $I\times\mathbb{R}$, whose solutions are the curves $(x,x')$ for the solutions $x$ of
the equation. The set $I\times\mathbb{R}$ is the *phase plane*. The *energy* is the function

$$
E\colon I\times\mathbb{R}\to\mathbb{R},\qquad E(x,y)=\tfrac12y^2+V(x),
$$

and the energy of a solution $x$ is the function $t\mapsto E(x(t),x'(t))$.
:::

Every equation $x''=f(x)$ with a function $f$ of class $C^1$ has this form, with $V(x)=-\int_{c}^xf(s)\,ds$ for a point $c\in I$. If the
point has the mass $m$ and the force is $-U'(x)$, then Newton's equation $mx''=-U'(x)$ is the conservative equation with the potential
$V=U/m$. The system is the Hamiltonian system of the function $E$ with the momentum $y$ ({prf:ref}`def-hamiltonian-system`). Since $V'$ is
of class $C^1$, every initial value problem for the position and the velocity has exactly one maximal solution.

:::{prf:proposition} Energy and reflection
:label: prop-energy-of-a-conservative-equation

Let $x\colon J\to I$ be a maximal solution of $x''=-V'(x)$.

1. The energy of $x$ is constant.
1. For every $c\in\mathbb{R}$ the functions $t\mapsto x(t+c)$ and $t\mapsto x(c-t)$ are maximal solutions with the same energy.
1. Let $x'(t_0)=0$. Then $J$ is symmetric about $t_0$, and $x(t_0+s)=x(t_0-s)$ for all $s$ with $t_0+s\in J$. If also $x'(t_1)=0$ for a
   time $t_1\ne t_0$, then $J=\mathbb{R}$ and $x(t+2(t_1-t_0))=x(t)$ for all $t$.
1. If $I=\mathbb{R}$ and $V$ is bounded below, then $J=\mathbb{R}$.
:::

:::{prf:proof}
(1) The derivative of $\frac12x'^2+V(x)$ is $x'x''+V'(x)x'=0$.

(2) The second derivative of $u(t)=x(c-t)$ is $x''(c-t)=-V'(u(t))$, and $u'(t)=-x'(c-t)$. So $u$ is a solution with the same energy. It is
maximal, since a longer solution would give a longer solution $t\mapsto u(c-t)$ than $x$. The case of $x(t+c)$ is
{prf:ref}`prop-autonomous-solutions-ode`(1).

(3) The functions $s\mapsto x(t_0+s)$ and $s\mapsto x(t_0-s)$ are maximal solutions by (2), and at $s=0$ they have the same value and the
same derivative $0$. So they are equal, with the same interval. This is the first claim. Now let also $x'(t_1)=0$. If $J$ had a finite end
point, then by the symmetry both end points would be finite, and $t_0$ and $t_1$ would be the midpoint of $J$. So $J=\mathbb{R}$. With the
two symmetries we obtain

$$
x(t+2t_1-2t_0)=x(t_1+(t+t_1-2t_0))=x(t_1-(t+t_1-2t_0))=x(2t_0-t)=x(t).
$$

(4) Let $m$ be a lower bound of $V$, and let $E$ be the energy of $x$. By (1) we have $|x'|\le v=\sqrt{2(E-m)}$. Suppose that $J$ has a
finite end point $\beta$, and let $s\in J$. For $t\in J$ between $s$ and $\beta$ the point $(x(t),x'(t))$ belongs to the compact set of all
$(a,b)$ with $|a-x(s)|\le v|\beta-s|$ and $|b|\le v$. This contradicts {prf:ref}`thm-solutions-leave-compact-sets`(1).
:::

:::{prf:theorem} Solution by quadrature
:label: thm-solutions-by-quadrature

Let $E\in\mathbb{R}$, and let $(a,b)\subseteq I$ with $-\infty\le a<b\le\infty$ be an interval on which $V<E$.

1. Let $x$ be a solution with the energy $E$ and with values in $(a,b)$. Then $x'$ has no zeros, and for all times $t_1$ and $t_2$ of its
   interval

   $$
   t_2-t_1=\pm\int_{x(t_1)}^{x(t_2)}\frac{ds}{\sqrt{2(E-V(s))}},
   $$

   where the sign is that of $x'$.
1. Let $x_0\in(a,b)$ and $T(\xi)=\int_{x_0}^\xi\frac{ds}{\sqrt{2(E-V(s))}}$ for $\xi\in(a,b)$. The function $T$ is a bijection from $(a,b)$
   onto an open interval $(T_-,T_+)$, and its inverse function $X\colon(T_-,T_+)\to(a,b)$ is a solution with the energy $E$, with
   $X(0)=x_0$, and with $X'>0$.
1. Suppose that $b\in I$ and $V(b)=E$. If $V'(b)\ne0$, then $T_+<\infty$, and the maximal solution that extends $X$ has at the time $T_+$
   the value $b$ and the derivative $0$. If $V'(b)=0$, then $T_+=\infty$, and $X(t)\to b$ and $X'(t)\to0$ as $t\to\infty$. The same holds
   for $a$ and $T_-$, if $a\in I$ and $V(a)=E$.
:::

:::{prf:proof}
(1) We have $x'(t)^2=2(E-V(x(t)))>0$. So $x'$ has no zeros, its sign is constant, and $\pm x'(t)/\sqrt{2(E-V(x(t)))}=1$. We integrate this
from $t_1$ to $t_2$ and substitute $s=x(t)$.

(2) The function $T$ is of class $C^1$ with a positive derivative. So it is a bijection onto an open interval, and
$X'(t)=1/T'(X(t))=\sqrt{2(E-V(X(t)))}>0$. Therefore $X$ has the energy $E$, and

$$
X''(t)=\frac{-V'(X(t))X'(t)}{\sqrt{2(E-V(X(t)))}}=-V'(X(t)).
$$

(3) Since $V(s)<E=V(b)$ for $s\in(a,b)$, we have $V'(b)\ge0$. Let $V'(b)>0$. There is $c\in(a,b)$ with $V(b)-V(s)\ge\frac12V'(b)(b-s)$ for
$s\in[c,b]$. So the integrand is at most $(V'(b)(b-s))^{-1/2}$ on $[c,b)$, and

$$
T_+=\lim_{\xi\to b}T(\xi)\le T(c)+\int_c^b\frac{ds}{\sqrt{V'(b)(b-s)}}<\infty.
$$

As $t\to T_+$, we have $X(t)\to b$ and $X'(t)=\sqrt{2(E-V(X(t)))}\to0$. By {prf:ref}`thm-solutions-leave-compact-sets`(2) the maximal
solution that extends $X$ is defined at $T_+$, because $(b,0)$ belongs to $I\times\mathbb{R}$, and by continuity it has there the value $b$
and the derivative $0$.

Let $V'(b)=0$. Let $c\in(a,b)$, and let $C>0$ be an upper bound of $|V''|$ on $[c,b]$. By Taylor's formula $V(b)-V(s)\le\frac C2(b-s)^2$
for $s\in[c,b]$. So the integrand is at least $\frac1{\sqrt C(b-s)}$, and its integral over $[c,b)$ is infinite. Hence $T_+=\infty$. Since
$X$ is an increasing bijection onto $(a,b)$, it tends to $b$, and $X'=\sqrt{2(E-V(X))}$ tends to $0$.

The claims for $a$ follow if we apply these to the potential $x\mapsto V(-x)$ and the solution $t\mapsto-X(-t)$.
:::

(sec-oscillations-in-a-potential)=
## Oscillations

:::{prf:theorem} Oscillations between turning points
:label: thm-oscillations-between-turning-points

Consider the conservative equation $x''=-V'(x)$.

1. Let $a<b$ be points of $I$, and let $E$ be a real number with

   $$
   V(a)=V(b)=E,\qquad V<E\text{ on }(a,b),\qquad V'(a)\ne0,\qquad V'(b)\ne0.
   $$

   The maximal solution $x$ with $x(0)=a$ and $x'(0)=0$ is periodic, and its least period is

   $$
   T=2\int_a^b\frac{ds}{\sqrt{2(E-V(s))}}.
   $$ (eq-period-of-an-oscillation)

   It increases on $[0,\frac T2]$ from $a$ to $b$, and it decreases on $[\frac T2,T]$ from $b$ to $a$. Its orbit in the phase plane is the
   set of all points $(x,y)$ with $a\le x\le b$ and $\frac12y^2+V(x)=E$.
1. Conversely, let $x$ be a periodic solution that is not constant, and let $a$ and $b$ be its minimum and its maximum. Then $a$ and $b$
   satisfy the conditions in (1) for the energy $E$ of $x$, and $x$ arises from the solution in (1) by a translation of the time.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-solutions-by-quadrature` there is a solution $X\colon(T_-,T_+)\to(a,b)$ with the energy $E$ that is increasing and
onto. The numbers $T_\pm$ are finite, and the maximal solution that extends $X$ has the value $a$ at $T_-$ and $b$ at $T_+$, both times
with the derivative $0$. So $x(t)=X(t+T_-)$ for $0<t<T_+-T_-$. By (1) of the same theorem $T_+-T_-=\frac T2$ with the number $T$ in
{eq}`eq-period-of-an-oscillation`. Thus $x$ increases on $[0,\frac T2]$ from $a$ to $b$, and $x'$ is $0$ at the times $0$ and $\frac T2$.
By {prf:ref}`prop-energy-of-a-conservative-equation`(3) the function $x$ has the period $T$, and $x(\frac T2+s)=x(\frac T2-s)$. So $x$
decreases on $[\frac T2,T]$. It takes the value $a$ only at the multiples of $T$, and therefore $T$ is its least period.

The orbit is contained in the given set. Let $(\xi,\eta)$ be a point of this set. There is $t\in[0,\frac T2]$ with $x(t)=\xi$. Since $x$
has the energy $E$, we have $x'(t)=|\eta|$. At the time $T-t$ the value of $x$ is $\xi$ and the derivative is $-|\eta|$. So $(\xi,\eta)$
belongs to the orbit.

(2) Since $x$ is not constant, $a<b$. At the times at which $x$ takes the values $a$ and $b$ we have $x'=0$. So $V(a)=V(b)=E$. Since
$V(x(t))\le E$ for all $t$, and $x$ takes all values in $[a,b]$, we have $V\le E$ on $[a,b]$. Let $c\in[a,b]$ be a point with $V(c)=E$. If
$x(t)=c$, then $x'(t)=0$, and if $V'(c)$ were $0$, then $(c,0)$ would be an equilibrium and $x$ would be constant. So $V'(c)\ne0$. If $c$
were in $(a,b)$, then $V$ would have at $c$ a local maximum, and $V'(c)=0$. Hence $V<E$ on $(a,b)$, and $a$ and $b$ satisfy the conditions
in (1). If $x(t_0)=a$, then $t\mapsto x(t+t_0)$ has the initial values $a$ and $0$, and it is the solution in (1).
:::

The points $a$ and $b$ are the *turning points* of the oscillation. For the potential $V(x)=\frac12\omega^2x^2$ of the harmonic oscillator
and $E=\frac12\omega^2A^2$ the turning points are $\pm A$, and the substitution $s=A\sin\theta$ gives

$$
T=\frac2\omega\int_{-A}^A\frac{ds}{\sqrt{A^2-s^2}}=\frac2\omega\int_{-\pi/2}^{\pi/2}d\theta=\frac{2\pi}\omega.
$$

In this case the period does not depend on the energy. For other potentials the same substitution is made in a suitable coordinate.

:::{prf:theorem} Limits of the period
:label: thm-limits-of-the-period

1. Let $p\in I$ be a point with $V'(p)=0$ and $V''(p)=\omega^2$, where $\omega>0$. There are $\varepsilon>0$ and an open interval
   $I_p\subseteq I$ about $p$ such that $V(x)<V(p)+\varepsilon$ for all $x\in I_p$, and such that for every $E\in(V(p),V(p)+\varepsilon)$
   the equation $V(x)=E$ has exactly two solutions $a(E)<b(E)$ in $I_p$. They satisfy $a(E)<p<b(E)$ and the conditions of
   {prf:ref}`thm-oscillations-between-turning-points`(1), and they tend to $p$ as $E\to V(p)$. For the period $T(E)$ of the corresponding
   oscillation

   $$
   \lim_{E\to V(p)}T(E)=\frac{2\pi}\omega.
   $$

1. Let $a<b$ be points of $I$ and $E_0\in\mathbb{R}$ with $V(a)=V(b)=E_0$ and $V<E_0$ on $(a,b)$, and let $V'(a)=0$ or $V'(b)=0$. For
   $k=1,2,\dots$ let $a_k<b_k$ be points of $(a,b)$ that satisfy the conditions of {prf:ref}`thm-oscillations-between-turning-points`(1)
   for an energy $E_k$. If $a_k\to a$ and $b_k\to b$, then the periods of the corresponding oscillations tend to $\infty$.
:::

:::{prf:proof}
(1) Let $I'\subseteq I$ be an open interval about $p$ on which $V''>0$. On $I'$ the derivative $V'$ is strictly increasing. So $V'(x)$ has
the sign of $x-p$, and $V(x)>V(p)$ for $x\ne p$. We define a coordinate $u\colon I'\to\mathbb{R}$ by $u(p)=0$ and

$$
u(x)=\pm\sqrt{2(V(x)-V(p))}\quad\text{with the sign of }x-p .
$$ (eq-square-root-of-the-potential)

For $x\ne p$ it is continuously differentiable with $u'(x)=V'(x)/u(x)>0$. By Taylor's formula $V(x)-V(p)=\frac12\omega^2(x-p)^2(1+r_1(x))$
and $V'(x)=\omega^2(x-p)(1+r_2(x))$ with functions $r_1$ and $r_2$ that tend to $0$ as $x\to p$. So $u(x)/(x-p)\to\omega$ and
$u'(x)\to\omega^2/\omega=\omega$ as $x\to p$. By the first limit $u$ is differentiable at $p$ with $u'(p)=\omega$, and by the second one
$u'$ is continuous at $p$. Hence $u$ is of class $C^1$ on $I'$ with $u'>0$, and it has an inverse function $\xi$ of class $C^1$. Let
$A_0>0$ be such that $\xi$ is defined on $(-A_0,A_0)$, let $I_p=\xi((-A_0,A_0))$, and let $\varepsilon=\frac12A_0^2$. By
{eq}`eq-square-root-of-the-potential`

$$
V(\xi(s))=V(p)+\tfrac12s^2\qquad\text{for }|s|<A_0 .
$$

So $V<V(p)+\varepsilon$ on $I_p$.

Let $E=V(p)+\frac12A^2$ with $0<A<A_0$. The solutions of $V(x)=E$ in $I_p$ are $a(E)=\xi(-A)$ and $b(E)=\xi(A)$, and $V<E$ between them.
Since $V'=uu'$ is not $0$ there, the conditions are satisfied. As $E\to V(p)$, $A$ tends to $0$ and both points tend to $p$. In the
integral for the period we substitute $x=\xi(s)$ and then $s=A\sin\theta$. This gives

$$
T(E)=2\int_{-A}^A\frac{\xi'(s)}{\sqrt{A^2-s^2}}\,ds=2\int_{-\pi/2}^{\pi/2}\xi'(A\sin\theta)\,d\theta .
$$ (eq-period-in-the-normal-coordinate)

Since $\xi'$ is continuous at $0$ and $\xi'(0)=1/\omega$, the limit for $A\to0$ is $2\pi/\omega$.

(2) Let $a<c<d<b$. For large $k$ we have $a_k<c<d<b_k$. Since $a_k\in(a,b)$, we have $E_k=V(a_k)<E_0$. So the period $T_k$ of the
oscillation between $a_k$ and $b_k$ satisfies

$$
T_k\ge2\int_c^d\frac{ds}{\sqrt{2(E_k-V(s))}}\ge2\int_c^d\frac{ds}{\sqrt{2(E_0-V(s))}}.
$$

By {prf:ref}`thm-solutions-by-quadrature`(3) the right-hand side tends to $\infty$ if $c\to a$ and $d\to b$.
:::

:::{prf:theorem} Isochronous potentials
:label: thm-isochronous-potentials

Let $p$, $\omega$, $\varepsilon$, $I_p$, and $T(E)$ be as in {prf:ref}`thm-limits-of-the-period`(1).

1. The period $T(E)$ has the same value for all $E\in(V(p),V(p)+\varepsilon)$ if and only if

   $$
   b(E)-a(E)=\frac2\omega\sqrt{2(E-V(p))}\qquad\text{for all }E\in(V(p),V(p)+\varepsilon).
   $$

1. Suppose that $V$ is symmetric about $p$, that is, $2p-x\in I_p$ and $V(2p-x)=V(x)$ for all $x\in I_p$. Then the period $T(E)$ has the
   same value for all $E\in(V(p),V(p)+\varepsilon)$ if and only if $V(x)=V(p)+\frac12\omega^2(x-p)^2$ for all $x\in I_p$.
:::

:::{prf:proof}
(1) Let $A_0=\sqrt{2\varepsilon}$. We first show that {eq}`eq-square-root-of-the-potential` defines a bijection $u$ of $I_p$ onto
$(-A_0,A_0)$ of class $C^1$ with $u'>0$. Let $x\in I_p$ with $x\ne p$. Then $V(x)>V(p)$. Otherwise by the intermediate value theorem every
value that is slightly greater than $V(p)$ would be taken twice on the same side of $p$, because $V$ has a strict local minimum at $p$. So
$x$ is one of the points $a(E)$ and $b(E)$ for $E=V(x)$, and $V'(x)\ne0$. Hence $V'(x)$ has the sign of $x-p$, and as in the proof of
{prf:ref}`thm-limits-of-the-period` the function $u$ is of class $C^1$ with $u'>0$. Its values belong to $(-A_0,A_0)$, and for
$0<A<A_0$ the values $-A$ and $A$ are taken at the points $a(E)$ and $b(E)$ for $E=V(p)+\frac12A^2$. So the inverse function
$\xi\colon(-A_0,A_0)\to I_p$ is of class $C^1$ with $\xi'(0)=\frac1\omega$, and {eq}`eq-period-in-the-normal-coordinate` holds for it with
the same proof.

Let $w(s)=\xi(s)-\xi(-s)$ for $0\le s<A_0$. For $E=V(p)+\frac12A^2$ we have $b(E)-a(E)=w(A)$. So the condition on $b(E)-a(E)$ is that
$w(A)=\frac{2A}\omega$ for all $A\in(0,A_0)$. By {eq}`eq-period-in-the-normal-coordinate`

$$
T(E)=2\int_0^A\frac{w'(s)}{\sqrt{A^2-s^2}}\,ds .
$$

If $w(s)=\frac{2s}\omega$ for all $s$, then $T(E)=\frac4\omega\cdot\frac\pi2=\frac{2\pi}\omega$.

Conversely let $T(E)$ be constant. By {prf:ref}`thm-limits-of-the-period`(1) the constant is $\frac{2\pi}\omega$. So the continuous
function $h=w'-\frac2\omega$ satisfies $\int_0^A\frac{h(s)}{\sqrt{A^2-s^2}}\,ds=0$ for all $A\in(0,A_0)$. Let $0<B<A_0$. We multiply by
$\frac A{\sqrt{B^2-A^2}}$ and integrate over $A\in(0,B)$. By the theorem of Fubini

$$
0=\int_0^Bh(s)\int_s^B\frac{A\,dA}{\sqrt{(B^2-A^2)(A^2-s^2)}}\,ds .
$$ (eq-inversion-of-the-period-integral)

The substitution $A^2=s^2+(B^2-s^2)\sin^2\theta$ gives $A\,dA=(B^2-s^2)\sin\theta\cos\theta\,d\theta$ and
$(B^2-A^2)(A^2-s^2)=(B^2-s^2)^2\sin^2\theta\cos^2\theta$. So the inner integral is $\int_0^{\pi/2}d\theta=\frac\pi2$. In particular the
integral of the absolute values is finite, since $h$ is bounded on $[0,B]$, and the order of the integrations may be exchanged. By
{eq}`eq-inversion-of-the-period-integral` $\int_0^Bh(s)\,ds=0$ for all $B\in(0,A_0)$. Hence $h=0$, and $w(s)=\frac{2s}\omega$ because
$w(0)=0$.

(2) If $V$ is symmetric, then $a(E)=2p-b(E)$, that is, $\xi(-s)=2p-\xi(s)$. So $w(s)=2(\xi(s)-p)$, and by (1) the period is constant if and
only if $\xi(s)=p+\frac s\omega$ for $0\le s<A_0$ and hence for $|s|<A_0$. This means that the inverse function of $\xi$ is
$u(x)=\omega(x-p)$, that is, $V(x)=V(p)+\frac12\omega^2(x-p)^2$ on $I_p$.
:::

Without the symmetry there are other potentials for which the period is constant. Let for example $V(x)=2(\sqrt{1+x}-1)^2$ on
$I=(-1,\infty)$ and $p=0$. Then $u(x)=2(\sqrt{1+x}-1)$ is the coordinate {eq}`eq-square-root-of-the-potential`, it has the values
$u\in(-2,\infty)$, and its inverse function is $\xi(s)=s+\frac{s^2}4$. So $w(s)=2s$, and all oscillations of

$$
x''=\frac2{\sqrt{1+x}}-2
$$

with an energy in $(0,2)$ have the period $2\pi$.

(sec-equilibria-and-connecting-orbits)=
## Equilibria and the orbits that connect them

:::{prf:theorem} Equilibria of conservative equations
:label: thm-equilibria-of-conservative-equations

The equilibria of the system $x'=y$, $y'=-V'(x)$ are the points $(p,0)$ with $V'(p)=0$. Let $(p,0)$ be an equilibrium.

1. If $V$ has a strict local minimum at $p$, then $(p,0)$ is stable. If moreover $V'\ne0$ on $I'\setminus\{p\}$ for a neighbourhood $I'$ of
   $p$, then $(p,0)$ has a neighbourhood $N$ such that the orbit of every point of $N\setminus\{(p,0)\}$ is closed, that is, the orbit of a
   periodic solution that is not constant.
1. If $V'\ne0$ on $I'\setminus\{p\}$ for a neighbourhood $I'$ of $p$, and $V$ has no local minimum at $p$, then $(p,0)$ is unstable.
1. Let $V''(p)<0$ and $\lambda=\sqrt{-V''(p)}$. The derivative of the vector field at $(p,0)$ has the eigenvalues $\pm\lambda$, so that the
   linearised system is a saddle, and $(p,0)$ is unstable. There are $\delta>0$ and a function $\sigma$ of class $C^1$ on
   $(p-\delta,p+\delta)$ with $\sigma(p)=0$ and $\sigma'(p)=\lambda$ such that the points with $|x-p|<\delta$ and the energy $V(p)$ are the
   points of the two curves $y=\sigma(x)$ and $y=-\sigma(x)$. The solutions that start on the curve $y=-\sigma(x)$ stay on it for $t\ge0$
   and tend to $(p,0)$ as $t\to\infty$. Those that start on $y=\sigma(x)$ stay on it for $t\le0$ and tend to $(p,0)$ as $t\to-\infty$.
:::

:::{prf:proof}
The first claim is clear. The stability in (1) is {prf:ref}`thm-equilibria-of-hamiltonian-systems`(3) for $n=1$.

Suppose that $V'\ne0$ on $[p-r,p+r]\setminus\{p\}\subseteq I$ with $r>0$. Then $V'$ has a constant sign on each side of $p$.

(1) Since $V$ has a local minimum at $p$, it is strictly decreasing on $[p-r,p]$ and strictly increasing on $[p,p+r]$. Let $m$ be the
smaller one of the numbers $V(p-r)$ and $V(p+r)$, and let $N$ be the open set of all points $(x,y)$ with $|x-p|<r$ and $E(x,y)<m$. Let
$(x,y)\in N$ with $(x,y)\ne(p,0)$, and let $E$ be the energy of this point. Then $V(p)<E<m$. So there are unique points $a\in(p-r,p)$ and
$b\in(p,p+r)$ with $V(a)=V(b)=E$, and they satisfy the conditions of {prf:ref}`thm-oscillations-between-turning-points`(1). Since
$V(x)\le E$, we have $a\le x\le b$. By this theorem $(x,y)$ belongs to a closed orbit.

(2) If $V'$ were negative on the left side of $p$ and positive on the right side, then $V$ would have a minimum at $p$. So $V'>0$ on
$[p-r,p)$ or $V'<0$ on $(p,p+r]$. By the reflection $x\mapsto2p-x$ we may suppose the second case. Let $0<\delta<r$, and consider the
maximal solution $x$ with $x(0)=p+\delta$ and $x'(0)=0$. Let $\mu>0$ be the minimum of $-V'$ on $[p+\delta,p+r]$. As long as
$x\in[p+\delta,p+r]$, we have $x''\ge\mu$, and hence $x'(t)\ge\mu t$ and $x(t)\ge p+\delta+\frac12\mu t^2$. If $x$ stayed in this interval
for all $t\ge0$ in its domain, then $x'$ would be bounded, because the energy is constant, and the solution would be defined for all
$t\ge0$ ({prf:ref}`thm-solutions-leave-compact-sets`(3)), a contradiction. So $x$ takes the value $p+r$ at a later time. Since $\delta$ can
be arbitrarily small, $(p,0)$ is unstable.

(3) The derivative of the field at $(p,0)$ is the matrix $\begin{pmatrix}0&1\\-V''(p)&0\end{pmatrix}$ with the eigenvalues $\pm\lambda$.
Since $V''(p)<0$, there is $\delta>0$ with $V''<0$ on $(p-\delta,p+\delta)$. So $V'\ne0$ for $0<|x-p|<\delta$, $V$ has a strict maximum at
$p$, and $(p,0)$ is unstable by (2). Let $\sigma(x)=\pm\sqrt{2(V(p)-V(x))}$ with the sign of $x-p$. This is the coordinate
{eq}`eq-square-root-of-the-potential` for the potential $-V$. So it is of class $C^1$ with $\sigma'(p)=\lambda$. A point with
$|x-p|<\delta$ has the energy $V(p)$ if and only if $y^2=\sigma(x)^2$.

Consider a solution that starts at $(x_0,-\sigma(x_0))$ with $p<x_0<p+\delta$. Its velocity at the time $0$ is negative, and $V<V(p)$ on
$(p,p+\delta)$. We apply {prf:ref}`thm-solutions-by-quadrature` to the interval $(p,p+\delta)$ and the energy $V(p)$. The solution
$t\mapsto X(-t)$ has the same initial values as the given one. Since $V'(p)=0$, this solution is defined for all $t\ge0$, decreases, and
tends to $p$, and its velocity tends to $0$. The other cases follow by the reflections $x\mapsto2p-x$ and $t\mapsto-t$.
:::

For $V(x)=\frac12\omega^2x^2$ and $V(x)=-\frac12\lambda^2x^2$ the orbits in (1) and (3) are ellipses and branches of hyperbolas. If $p$ is
a limit of other zeros of $V'$, then $(p,0)$ may be stable although $V$ has no strict local minimum at $p$, for example if $V$ has between
$p$ and every point near $p$ a hill that is higher than $V(p)$.

:::{prf:definition} Homoclinic and heteroclinic orbit
:label: def-homoclinic-and-heteroclinic-orbits

Let $O\subseteq\mathbb{R}^n$ be open, let $f\colon O\to\mathbb{R}^n$ be locally Lipschitz, and let $z_-,z_+\in O$ be equilibria of
$z'=f(z)$. Let $z\colon\mathbb{R}\to O$ be a solution that is not constant, with $z(t)\to z_-$ as $t\to-\infty$ and $z(t)\to z_+$ as
$t\to\infty$. Its orbit is *homoclinic* if $z_-=z_+$, and *heteroclinic* if $z_-\ne z_+$.
:::

:::{prf:proposition} Connecting orbits of conservative equations
:label: prop-homoclinic-orbits-of-conservative-equations

Let $a<b$ be points of $I$ and $E\in\mathbb{R}$ with $V(a)=V(b)=E$ and $V<E$ on $(a,b)$.

1. If $V'(a)=V'(b)=0$, then the sets of all points $(x,y)$ with $a<x<b$, $\frac12y^2+V(x)=E$, and $y>0$ or $y<0$ are heteroclinic orbits.
   The first one leads from $(a,0)$ to $(b,0)$, and the second one from $(b,0)$ to $(a,0)$.
1. If $V'(a)\ne0$ and $V'(b)=0$, then the set of all points $(x,y)$ with $a\le x<b$ and $\frac12y^2+V(x)=E$ is a homoclinic orbit, which
   leads from $(b,0)$ to $(b,0)$. The same holds if $a$ and $b$ are exchanged.
1. Every homoclinic or heteroclinic orbit of $x'=y$, $y'=-V'(x)$ is one of the orbits in (1) and (2).
:::

:::{prf:proof}
(1) By {prf:ref}`thm-solutions-by-quadrature` there is a solution $X$ with the energy $E$ that maps $\mathbb{R}$ onto $(a,b)$, with $X'>0$,
and such that $(X(t),X'(t))$ tends to $(a,0)$ and $(b,0)$ as $t\to-\infty$ and $t\to\infty$. Its orbit is the first set. The orbit of
$t\mapsto X(-t)$ is the second one.

(2) Now $T_+=\infty$ and $T_->-\infty$, and the maximal solution $x$ that extends $X$ has the value $a$ and the derivative $0$ at $T_-$. By
{prf:ref}`prop-energy-of-a-conservative-equation`(3) it is defined on $\mathbb{R}$, and $x(T_--s)=x(T_-+s)$. So $(x,x')$ tends to $(b,0)$
as $t\to\pm\infty$, and its orbit is the given set.

(3) Let $x\colon\mathbb{R}\to I$ be a solution that is not constant, and let $(x,x')$ tend to equilibria $(p,0)$ and $(q,0)$ as
$t\to-\infty$ and $t\to\infty$. Then the energy of $x$ is $E=V(p)=V(q)$, and $V'(p)=V'(q)=0$. Suppose that $x'$ has no zeros. Then $x$ is a
monotone bijection from $\mathbb{R}$ onto the open interval between $p$ and $q$. There $V<E$, because $x'\ne0$. So this is a case of (1).
Now let $x'(t_0)=0$. By {prf:ref}`prop-energy-of-a-conservative-equation`(3) we have $x(t_0+s)=x(t_0-s)$ for all $s$, and $t_0$ is the only
zero of $x'$, because otherwise $x$ would be periodic and would not have a limit. So $p=q$, and $x$ is strictly monotone on $[t_0,\infty)$
with the values between $c=x(t_0)$ and $p$. We have $V(c)=E$, and $V<E$ between $c$ and $p$, and $V'(c)\ne0$, because $(c,0)$ is not an
equilibrium. This is a case of (2).
:::

(sec-hamiltonian-systems-in-the-plane)=
## Hamiltonian systems in the plane

:::{prf:theorem} Planar Hamiltonian systems
:label: thm-planar-hamiltonian-systems

Let $U\subseteq\mathbb{R}^2$ be open, let $H\colon U\to\mathbb{R}$ be of class $C^2$, and consider the system

$$
x'=\frac{\partial H}{\partial y}(x,y),\qquad y'=-\frac{\partial H}{\partial x}(x,y).
$$

1. Let $C$ be a connected component of a level set $\{z\in U:H(z)=h\}$ that contains no critical point of $H$. Then $C$ is an orbit. If $C$
   is compact, then this orbit is closed.
1. Let $z_*$ be a critical point of $H$ with $\det\nabla^2H(z_*)>0$. Then the linearised system at $z_*$ is a centre, $z_*$ is stable, and
   it has a neighbourhood $N$ such that the orbit of every point of $N\setminus\{z_*\}$ is closed.
1. Let $z_*$ be a critical point of $H$ with $\det\nabla^2H(z_*)<0$. Then the linearised system at $z_*$ is a saddle, and $z_*$ is
   unstable.
1. Let $U$ be star-shaped with respect to a point, and let $f\colon U\to\mathbb{R}^2$ be a vector field of class $C^1$ with the divergence
   $\frac{\partial f_1}{\partial x}+\frac{\partial f_2}{\partial y}=0$. Then there is a function $H$ of class $C^2$ on $U$ for which
   $z'=f(z)$ is the system above.
:::

:::{prf:proof}
Let $f=(\partial H/\partial y,-\partial H/\partial x)$.

(1) Let $L=\{H=h\}$, and let $z_0\in L$ be a point that is not critical. We claim that for every $\varepsilon>0$ the points
$\varphi_t(z_0)$ of the solution through $z_0$ with $|t|<\varepsilon$ contain a neighbourhood of $z_0$ in $L$. Let for example
$\frac{\partial H}{\partial y}(z_0)\ne0$. By the implicit function theorem $z_0=(x_0,y_0)$ has an open neighbourhood $G$ such that
$L\cap G$ is the graph of a function $y=g(x)$ on an open interval about $x_0$. We may suppose that $\varphi_t(z_0)\in G$ for
$|t|<\varepsilon$. Then $\varphi_t(z_0)=(x(t),g(x(t)))$ for these $t$, where $x(t)$ is the first component. It has at $t=0$ the derivative
$\frac{\partial H}{\partial y}(z_0)\ne0$. So it takes for $|t|<\varepsilon$ all values in a neighbourhood of $x_0$. This proves the claim.
The case $\frac{\partial H}{\partial x}(z_0)\ne0$ is the same.

The function $H$ is constant along the solutions, and orbits are connected. So the orbit of a point of $C$ is contained in $C$, and by the
claim it is open in $C$. Since different orbits are disjoint and $C$ is connected, $C$ is one orbit.

Let $C$ be compact. Then the solution $z$ with the orbit $C$ is defined on $\mathbb{R}$. Suppose that it is injective. The sequence $z(k)$,
$k=1,2,\dots$, has a limit point $z(s)\in C$. By the claim the set of the points $z(t)$ with $|t-s|<1$ contains a neighbourhood of $z(s)$
in $L$. It contains $z(k)$ for infinitely many $k$, which is impossible for $k\ge s+1$. So $z$ is not injective. Since $C$ contains no
equilibrium, $z$ is not constant, and by {prf:ref}`prop-autonomous-solutions-ode`(3) it is periodic.

(2) The derivative of $f$ at a critical point $z_*$ is $J\nabla^2H(z_*)$ with the matrix $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. It has
the trace $0$ and the determinant $\det\nabla^2H(z_*)$. So by {prf:ref}`thm-trace-determinant-plane`(1) the linearised system is a centre
if the determinant is positive, and a saddle if it is negative.

Let $\det\nabla^2H(z_*)>0$. We may suppose that $z_*=0$ and $H(0)=0$. The matrix $\nabla^2H(0)$ is positive or negative definite. If we
replace $H$ by $-H$, the solutions are traversed in the opposite direction, and the orbits are the same. So let it be positive definite.
Let $r>0$ be such that the closed ball $\overline B$ of radius $r$ about $0$ is contained in $U$ and $\nabla^2H$ is positive definite on
$\overline B$. For a unit vector $e$ and $0<\varrho\le r$

$$
\frac d{d\varrho}H(\varrho e)=\langle\nabla H(\varrho e),e\rangle=\int_0^1\varrho\,\langle\nabla^2H(s\varrho e)e,e\rangle\,ds>0 .
$$ (eq-derivative-along-rays)

Let $m>0$ be the minimum of $H$ on the circle $|z|=r$, and let $0<h<m$. By {eq}`eq-derivative-along-rays` every ray from $0$ contains
exactly one point of the set $C_h=\{z\in\overline B:H(z)=h\}$. So $z\mapsto z/|z|$ is a continuous bijection from the compact set $C_h$
onto the unit circle, and hence a homeomorphism. Therefore $C_h$ is connected. It is closed in $U$, and it is open in the level set
$\{H=h\}$, because $|z|<r$ for all $z\in C_h$. So it is a connected component of the level set. It contains no critical point by
{eq}`eq-derivative-along-rays`, and it is a closed orbit by (1). The set $N$ of the points $z$ with $|z|<r$ and $H(z)<m$ is an open
neighbourhood of $0$, and each of its points except $0$ belongs to one of the sets $C_h$. By {eq}`eq-derivative-along-rays` the original
function $H$ has a strict local minimum or a strict local maximum at $0$. So $0$ is stable
({prf:ref}`thm-equilibria-of-hamiltonian-systems`(2)).

(3) The linearised system was determined in (2). It has a positive eigenvalue, and $z_*$ is unstable by
{prf:ref}`thm-stability-by-linearisation`(2).

(4) By {prf:ref}`thm-liouville-formula-flow` the derivatives of the maps $z\mapsto\varphi_t(z)$ of the equation $z'=f(z)$ have the
determinant $1$. A real matrix $M$ with two rows and columns satisfies $M^{\mathsf T}JM=(\det M)J$. So these derivatives are symplectic,
and the claim is {prf:ref}`thm-hamiltonian-flows-are-canonical`(3).
:::

:::{prf:example} Predator-prey equations
:label: ex-predator-prey-equations

Let $\alpha,\beta,\gamma,\delta>0$. The equations

$$
x'=x(\alpha-\beta y),\qquad y'=y(\delta x-\gamma)
$$

for the numbers $x>0$ of prey and $y>0$ of predators have the equilibrium $(\frac\gamma\delta,\frac\alpha\beta)$. All other orbits in the
quadrant $x,y>0$ are closed. If $(x,y)$ is a solution with the period $T$, then

$$
\frac1T\int_0^Tx(t)\,dt=\frac\gamma\delta,\qquad\frac1T\int_0^Ty(t)\,dt=\frac\alpha\beta .
$$
:::

:::{prf:proof}
The functions $u=\log x$ and $v=\log y$ satisfy $u'=\alpha-\beta e^v$ and $v'=\delta e^u-\gamma$. This is the system of
{prf:ref}`thm-planar-hamiltonian-systems` for the function $H(u,v)=\alpha v-\beta e^v+\gamma u-\delta e^u$ on $\mathbb{R}^2$. The Hessian
matrix of $-H$ is diagonal with the positive entries $\delta e^u$ and $\beta e^v$, and the only critical point is
$z_*=(\log\frac\gamma\delta,\log\frac\alpha\beta)$. Moreover $-H(u,v)\to\infty$ as $|(u,v)|\to\infty$, because the functions
$\delta e^u-\gamma u$ and $\beta e^v-\alpha v$ are bounded below and tend to $\infty$ as $|u|\to\infty$ or $|v|\to\infty$. So $-H$ is
strictly increasing on every ray from $z_*$, from the value $-H(z_*)$ to $\infty$, and its level sets are compact. As in the proof of
{prf:ref}`thm-planar-hamiltonian-systems`(2), a level set that contains a point other than $z_*$ is homeomorphic to a circle and contains
no critical point. So it is a closed orbit.

If $u$ has the period $T$, then $0=u(T)-u(0)=\int_0^T(\alpha-\beta y(t))\,dt$. This gives the mean value of $y$, and the integral of $v'$
gives that of $x$.
:::

(sec-conservative-equation-with-friction)=
## Friction

:::{prf:theorem} Conservative equation with friction
:label: thm-conservative-equation-with-friction

Let $c>0$, and consider the equation

$$
x''+cx'+V'(x)=0,\qquad\text{that is,}\qquad x'=y,\quad y'=-cy-V'(x)\quad\text{on }I\times\mathbb{R}.
$$

Along a solution the energy $E(x,x')=\frac12x'^2+V(x)$ has the derivative $-cx'^2\le0$.

1. Let $x$ be a maximal solution with an initial value at the time $0$. If $(x(t),x'(t))$ belongs to a compact subset of
   $I\times\mathbb{R}$ for all $t\ge0$ in its domain, then $x$ is defined for all $t\ge0$, and there is a point $p\in I$ with $V'(p)=0$ and

   $$
   \lim_{t\to\infty}x(t)=p,\qquad\lim_{t\to\infty}x'(t)=0 .
   $$

1. If $I=\mathbb{R}$ and $V(x)\to\infty$ as $|x|\to\infty$, then the condition in (1) holds for every solution.
1. The equilibria are the points $(p,0)$ with $V'(p)=0$. If $V$ has a strict local minimum at $p$, and $p$ has a neighbourhood that
   contains no other zero of $V'$, then $(p,0)$ is asymptotically stable. If $V''(p)<0$, then the linearised system at $(p,0)$ is a saddle,
   and $(p,0)$ is unstable.
:::

:::{prf:proof}
The derivative of the energy is $x'x''+V'(x)x'=-cx'^2$.

(1) By {prf:ref}`thm-solutions-leave-compact-sets`(3) the solution is defined for all $t\ge0$. Let $S$ be the closure of the set of the
points $(x(t),x'(t))$ with $t\ge0$. It is a compact subset of $I\times\mathbb{R}$. By the continuity of the solutions in the initial values
it is forward invariant. We apply LaSalle's invariance principle ({prf:ref}`thm-lasalle-invariance-principle`) to $S$ and the function $E$.
A point of the set $M$ of this theorem lies on a solution with $y=0$ for all times. So $x$ is constant on this solution, and $y'=0=-V'(x)$.
Hence $M$ is contained in the set of the points $(p,0)$ with $V'(p)=0$, and the distance of $(x(t),x'(t))$ from this set tends to $0$. In
particular $x'(t)\to0$.

Suppose that $x(t)$ does not converge as $t\to\infty$, and let $\alpha<\beta$ be its lower and its upper limit. By the intermediate value
theorem every $p\in(\alpha,\beta)$ is a value of $x$ at arbitrarily large times. So $(p,0)$ belongs to the closed set $M$, and $V'(p)=0$.
Let $\alpha<\alpha'<\beta'<\beta$. There are arbitrarily large times $s<t$ with $x(s)=\alpha'$ and $x(t)=\beta'$ such that
$\alpha'\le x\le\beta'$ on $[s,t]$. On this interval $x''+cx'=0$, so that $x'+cx$ is constant, and

$$
c(\beta'-\alpha')=x'(s)-x'(t).
$$

The right-hand side tends to $0$ as $s\to\infty$, a contradiction. So $x(t)$ has a limit $p$. Since $S$ is compact, $p\in I$, and since
$(p,0)\in M$, we have $V'(p)=0$.

(2) The function $V$ has a lower bound $m$. For $t\ge0$ we have $V(x(t))\le E(x(0),x'(0))$ and $\frac12x'(t)^2\le E(x(0),x'(0))-m$. So
$x(t)$ and $x'(t)$ are bounded.

(3) The first claim is clear. Let $V$ have a strict local minimum at $p$, and let $I'$ be a neighbourhood of $p$ in which $p$ is the only
zero of $V'$ and $V>V(p)$ on $I'\setminus\{p\}$. The energy is a Lyapunov function for $(p,0)$ on the interior of $I'\times\mathbb{R}$. A
solution in this set along which $cy^2=0$ for all times is an equilibrium, and hence it is $(p,0)$. So $(p,0)$ is asymptotically stable by
{prf:ref}`thm-lyapunov-stability-theorem`(2). The derivative of the field at $(p,0)$ is $\begin{pmatrix}0&1\\-V''(p)&-c\end{pmatrix}$ with
the determinant $V''(p)$. If this is negative, then the linearised system is a saddle, and $(p,0)$ is unstable by
{prf:ref}`thm-stability-by-linearisation`(2).
:::

Along a solution that is not constant the energy decreases strictly, because $x'$ is not $0$ on a whole interval. So the equation with
friction has no closed and no homoclinic orbits, and a heteroclinic orbit leads from a higher to a lower level of the potential.

(sec-pendulum-and-duffing)=
## Examples

:::{prf:example} Phase portrait of the pendulum
:label: ex-pendulum-phase-portrait

Let $\omega>0$. The angle $\theta$ of a pendulum to the downward vertical satisfies $\theta''=-\omega^2\sin\theta$, where $\omega^2=g/\ell$
for the length $\ell$ and the gravitational acceleration $g$. The potential is $V(\theta)=-\omega^2\cos\theta$, and the energy is
$E=\frac12\theta'^2-\omega^2\cos\theta\ge-\omega^2$. All solutions are defined on $\mathbb{R}$. If $\theta$ is a solution, then so is
$\theta+2m\pi$ for $m\in\mathbb{Z}$.

1. The equilibria are the points $(m\pi,0)$ with $m\in\mathbb{Z}$. For even $m$ they have the energy $-\omega^2$ and are stable. For odd $m$
   they have the energy $\omega^2$ and are unstable.
1. Let $-\omega^2<E<\omega^2$, and let $0<\alpha<\pi$ with $E=-\omega^2\cos\alpha$. Up to the addition of $2m\pi$ with $m\in\mathbb{Z}$ the
   pendulum oscillates between $-\alpha$ and $\alpha$. The period is

   $$
   T(\alpha)=\frac4\omega\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1-k^2\sin^2\varphi}}\qquad\text{with }k=\sin\frac\alpha2 .
   $$

   It is a strictly increasing function of $\alpha$, and it tends to $\frac{2\pi}\omega$ as $\alpha\to0$ and to $\infty$ as $\alpha\to\pi$.
   Moreover $T(\alpha)=\frac{2\pi}\omega\bigl(1+\frac{\alpha^2}{16}+O(\alpha^4)\bigr)$.
1. Let $E=\omega^2$. Up to the addition of $2m\pi$ with $m\in\mathbb{Z}$, a translation of the time, and a change of the sign, the
   solutions that are not constant are

   $$
   \theta(t)=4\arctan(e^{\omega t})-\pi,\qquad\theta'(t)=\frac{2\omega}{\cosh\omega t} .
   $$

   Their orbits are heteroclinic. They connect $(-\pi,0)$ and $(\pi,0)$, which are the same position of the pendulum.
1. Let $E>\omega^2$. The pendulum rotates: $\theta'$ has no zeros, and $\theta(t+S)=\theta(t)\pm2\pi$ with the sign of $\theta'$ and

   $$
   S=\int_{-\pi}^\pi\frac{d\theta}{\sqrt{2(E+\omega^2\cos\theta)}} .
   $$
:::

:::{prf:proof}
Since $V$ is bounded below, all solutions are defined on $\mathbb{R}$. The claims on the sum $\theta+2m\pi$ and (1) follow from the
equation and from {prf:ref}`thm-equilibria-of-conservative-equations`, because $V''(m\pi)=(-1)^m\omega^2$.

(2) The set of the $\theta$ with $V(\theta)\le E$ is the union of the intervals $[2m\pi-\alpha,2m\pi+\alpha]$ with $m\in\mathbb{Z}$, and
$V'(\pm\alpha)=\pm\omega^2\sin\alpha\ne0$. So {prf:ref}`thm-oscillations-between-turning-points` applies. Since
$\cos\theta=1-2\sin^2\frac\theta2$,

$$
2(E-V(\theta))=2\omega^2(\cos\theta-\cos\alpha)=4\omega^2\Bigl(k^2-\sin^2\frac\theta2\Bigr).
$$

We substitute $\sin\frac\theta2=k\sin\varphi$ with $|\varphi|\le\frac\pi2$. Then $\frac12\cos\frac\theta2\,d\theta=k\cos\varphi\,d\varphi$
and $\cos\frac\theta2=\sqrt{1-k^2\sin^2\varphi}$, and the root of $2(E-V(\theta))$ is $2\omega k\cos\varphi$. So

$$
T=2\int_{-\alpha}^\alpha\frac{d\theta}{\sqrt{2(E-V(\theta))}}=\frac2\omega\int_{-\pi/2}^{\pi/2}\frac{d\varphi}{\sqrt{1-k^2\sin^2\varphi}},
$$

which is the formula. The integrand increases with $k$. The limits are those of {prf:ref}`thm-limits-of-the-period` for the minimum $0$ of
$V$ and for the interval $(-\pi,\pi)$. Since $(1-u)^{-1/2}=1+\frac u2+O(u^2)$ for small $u$ and
$\int_0^{\pi/2}\sin^2\varphi\,d\varphi=\frac\pi4$, the integral is $\frac\pi2(1+\frac{k^2}4+O(k^4))$, and
$k^2=\frac{\alpha^2}4+O(\alpha^4)$.

(3) By {prf:ref}`prop-homoclinic-orbits-of-conservative-equations`(1) the points with $-\pi<\theta<\pi$, $\theta'>0$, and the energy
$\omega^2$ form one heteroclinic orbit, and the points with $\theta'<0$ form the other one. It is the orbit of the given function. Indeed,
let $\theta(t)=4\arctan(e^{\omega t})-\pi$. Then $\theta'(t)=\frac{4\omega e^{\omega t}}{1+e^{2\omega t}}=\frac{2\omega}{\cosh\omega t}$
and $\cos\frac{\theta(t)}2=\sin(2\arctan e^{\omega t})=\frac1{\cosh\omega t}$. So $\theta'=2\omega\cos\frac\theta2$, and

$$
\theta''=-\omega\sin\tfrac\theta2\,\theta'=-2\omega^2\sin\tfrac\theta2\cos\tfrac\theta2=-\omega^2\sin\theta .
$$

At the time $0$ the energy is $\frac12(2\omega)^2-\omega^2=\omega^2$. The points with $\theta\in\pi+2\pi\mathbb{Z}$ and the energy
$\omega^2$ are equilibria.

(4) We have $\theta'^2=2(E+\omega^2\cos\theta)\ge2(E-\omega^2)>0$. So $\theta'$ has a constant sign, say $\theta'>0$, and $\theta$ maps
$\mathbb{R}$ onto $\mathbb{R}$. By {prf:ref}`thm-solutions-by-quadrature`(1) the time in which $\theta$ increases by $2\pi$ is the integral
of a function with the period $2\pi$ over an interval of the length $2\pi$, and this is $S$.
:::

For the amplitude $\alpha=\frac\pi6$, that is, $30$ degrees, the formula in (2) gives $T\approx1.0174\cdot\frac{2\pi}\omega$. So the
approximation $\frac{2\pi}\omega$ for small oscillations has an error of less than two per cent. The integral in (2) is the complete
elliptic integral of the first kind with the modulus $k$.

:::{prf:example} Duffing's equation
:label: ex-duffing-equation

1. The equation $x''=x-x^3$ has the potential $V(x)=\frac14x^4-\frac12x^2$ with two valleys. Its minimum $-\frac14$ is taken at $\pm1$, and
   there is a local maximum at $0$ with the value $0$. For $-\frac14<E<0$ the points of the energy $E$ form two closed orbits, one in each
   of the half-planes $x<0$ and $x>0$. For $E=0$ they form the equilibrium $(0,0)$ and two homoclinic orbits, which belong to the solutions

   $$
   x(t)=\pm\frac{\sqrt2}{\cosh t} .
   $$

   For $E>0$ they form one closed orbit, which surrounds the three equilibria.
1. For $c>0$ every solution of $x''+cx'=x-x^3$ tends to one of the equilibria $(0,0)$, $(1,0)$, and $(-1,0)$ as $t\to\infty$. The last two
   are asymptotically stable, and $(0,0)$ is unstable.
1. For the equation $x''=-x-x^3$ all solutions except $0$ are periodic. The period of the oscillation between $-A$ and $A$ is

   $$
   T(A)=4\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1+\frac12A^2(1+\sin^2\varphi)}} .
   $$

   It decreases strictly from $2\pi$ to $0$ as $A$ increases from $0$ to $\infty$.
:::

:::{prf:proof}
(1) The equation $V(x)=E$ is $(x^2-1)^2=1+4E$. For $-\frac14<E<0$ it has the solutions $\pm\sqrt{1\pm\sqrt{1+4E}}$, and $V\le E$ on the two
intervals between the two positive and the two negative solutions. At these points $V'(x)=x(x^2-1)\ne0$. For $E>0$ there are two solutions
$\pm b$ with $b>\sqrt2$, and $V<E$ between them. So these cases follow from {prf:ref}`thm-oscillations-between-turning-points`. For $E=0$
we have $V\le0$ on $[-\sqrt2,\sqrt2]$ with equality only at $0$ and $\pm\sqrt2$, and $V'(\pm\sqrt2)\ne0=V'(0)$. So by
{prf:ref}`prop-homoclinic-orbits-of-conservative-equations`(2) there are two homoclinic orbits. The function $x(t)=\sqrt2/\cosh t$
satisfies

$$
x'=-\frac{\sqrt2\sinh t}{\cosh^2t},\qquad x''=\sqrt2\Bigl(\frac1{\cosh t}-\frac2{\cosh^3t}\Bigr)=x-x^3,
$$

and $x(0)=\sqrt2$ and $x'(0)=0$.

(2) This is {prf:ref}`thm-conservative-equation-with-friction`, since $V(x)\to\infty$ as $|x|\to\infty$, $V''(\pm1)=2$, and $V''(0)=-1$.

(3) The potential is $V(x)=\frac12x^2+\frac14x^4$, and $V'(x)=x(1+x^2)$ vanishes only at $0$. So every energy $E>0$ belongs to one
oscillation, with turning points $\pm A$. With $x=A\sin\varphi$ we have

$$
2(E-V(x))=A^2-x^2+\tfrac12(A^4-x^4)=A^2\cos^2\varphi\,\bigl(1+\tfrac12A^2(1+\sin^2\varphi)\bigr),
$$

and the formula follows from {eq}`eq-period-of-an-oscillation`. The integrand decreases strictly in $A$. It is at most $1$, and it tends to
$1$ as $A\to0$ and to $0$ as $A\to\infty$, uniformly in $\varphi$.
:::

% history

Abel studied in 1826 the time in which a heavy point descends along a curve, as a function of the height from which it starts. He solved
the inverse problem, to find the curve from this function, by a second integration, and obtained the cycloid as the curve for which the
time does not depend on the height (pp. 153–156 of {cite}`Abel1826`). The proof of {prf:ref}`thm-isochronous-potentials` uses the same
integration.

Weierstrass considered in 1866 the equation $x'^2=F(x)$, to which, he says, geometrical and mechanical problems lead not rarely. He showed
that $x$ is periodic if it moves between two simple zeros $a<b$ of $F$ between which $F$ is positive, and he developed $x$ into a Fourier
series (pp. 1–6 of the reprint of {cite}`Weierstrass1866`). For $F=2(E-V)$ the zeros are simple if and only if $V'(a)$ and $V'(b)$ are not
$0$. His substitution $x=\frac{a+b}2+\frac{a-b}2\cos v$ shows at the same time that the integral for the period converges.

Lyapunov's memoir on stability, which appeared in Russian in 1892, was translated into French in 1907. For an analytic equation whose
linear part has two imaginary eigenvalues $\pm\lambda i$ it determines when there is a family of periodic solutions near the equilibrium,
and it gives their period as a power series in the amplitude with the constant term $\frac{2\pi}\lambda$. For a canonical system in the
plane all solutions near the equilibrium are periodic (Sections 36 and 39 of {cite}`Liapounoff1907`). García-Saldaña and Gasull compute
further terms of this series for equations $x''=-V'(x)$ and prove that the period decreases if $V'(x)=x+x^{2m-1}$ with $m\ge2$ (Theorem 1.1
and Proposition 7.1 of {cite}`GarciaSaldanaGasull2015`).

Robnik and Romanovski give a short proof of criteria of Urabe for a constant period. They attribute the criterion in
{prf:ref}`thm-isochronous-potentials`(1) to a book of Landau and Pyatigorsky and to Keller, and they also describe potentials that are not
symmetric and have a constant period, such as the one in the text ({cite}`RobnikRomanovski1999`).

The phase plane of the equation $x''=f(x)$ is a standard subject of the textbooks. Ahmad and Ambrosetti treat it with the examples
$x''=x-x^3$ and $x''=-x+x^3$ (Chapter 8 of {cite}`AhmadAmbrosetti2015`), Teschl with the pendulum (Section 6.7 of {cite}`Teschl2012`), and
Hirsch, Smale, and Devaney as a case of Hamiltonian systems in the plane and of conservative systems with several degrees of freedom
(Sections 9.4 and 13.2 of {cite}`HirschSmaleDevaney2004`). Katok and Hasselblatt describe the orbits of the pendulum on the cylinder, where
the two heteroclinic orbits are homoclinic (Section 5.2 of {cite}`KatokHasselblatt1995`). The book of Teschl is cited in the preliminary
version that its author has posted, and the articles of García-Saldaña and Gasull and of Robnik and Romanovski in the versions on arXiv.
That every bounded solution of the equation with friction converges is proved in the book of Haraux and Jendoubi, also for other laws of
friction, and they show that it fails if the friction is too weak at small velocities (Section 9.2 of {cite}`HarauxJendoubi2015`).

% formalisation-note

The linked results are formalised in Tau Ceti by the Tau Ceti contributors. The motion in a central field, whose distance from the centre
satisfies a conservative equation with one degree of freedom, is in the folder `Geometry/Symplectic/Hamiltonian/CentralForce`: the time as
an integral is in its file `TurningPoint.lean`, and the oscillation between two turning points in `Oscillation.lean`. The pendulum is
treated with the elliptic functions of Jacobi in the file `Analysis/SpecialFunctions/JacobiElliptic/Pendulum.lean`. The orbits that connect
two given points for a flow are in the files `Stable.lean` and `ConnectingOrbit.lean` of the folder `Dynamics/Flow`, and for an equation
$x'=f(x)$ on the line in `Analysis/ODE/Heteroclinic.lean`. If the solutions exist for all times,
{prf:ref}`thm-planar-hamiltonian-systems`(1) is a case of theorems on commuting functions on symplectic manifolds, which are in the folder
`Geometry/Symplectic/Hamiltonian/Liouville`. Formal versions of the theorems on isochronous potentials and on friction, and of the
predator-prey equations, were not found.
