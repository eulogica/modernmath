(sec-bifurcations-of-equilibria)=
# Bifurcations of equilibria

Many differential equations contain a parameter, such as a temperature, a load, or a rate of growth. A bifurcation is a change in the
number or in the stability of the equilibria when the parameter passes through a certain value.

If the derivative of the vector field at an equilibrium is invertible, then the equilibrium moves with the parameter, and there are no
others near it. So the number of the equilibria near a given equilibrium can change only if its linear part has the eigenvalue $0$. In the
simplest cases two equilibria meet and vanish (fold), two equilibria cross and exchange their stability (transcritical bifurcation), or one
equilibrium splits into three (pitchfork). If a pair of eigenvalues crosses the imaginary axis away from $0$, then the equilibrium remains,
but its stability can change, and small closed orbits appear. This is the Hopf bifurcation. It is proved here for two equations. For $n$
equations see the History.

This page contains the following statements.

* {prf:ref}`def-bifurcation-of-equilibria` and {prf:ref}`prop-persistence-of-equilibria`: bifurcation points, and the persistence of
  equilibria.
* {prf:ref}`thm-fold-bifurcation`, {prf:ref}`thm-transcritical-bifurcation`, and {prf:ref}`thm-pitchfork-bifurcation`: the fold, the
  transcritical bifurcation, and the pitchfork of an equation in one variable.
* {prf:ref}`ex-normal-forms-of-bifurcations` and {prf:ref}`ex-bead-on-a-rotating-hoop`: normal forms, a population with a constant harvest,
  and a bead on a rotating hoop.
* {prf:ref}`thm-lyapunov-schmidt-reduction`, {prf:ref}`cor-stability-after-reduction`, {prf:ref}`thm-bifurcation-from-a-simple-eigenvalue`,
  and {prf:ref}`ex-buckling-of-a-rod`: the reduction to one variable, bifurcation from a simple eigenvalue, and the buckling of a rod.
* {prf:ref}`def-first-lyapunov-coefficient`, {prf:ref}`lem-formula-for-the-first-lyapunov-coefficient`, and
  {prf:ref}`thm-stability-of-a-weak-focus`: the first Lyapunov coefficient, and stability when the linear part is a centre.
* {prf:ref}`thm-hopf-bifurcation` and {prf:ref}`ex-hopf-bifurcation`: the Hopf bifurcation in the plane, the van der Pol equation, and a
  chemical reaction.

**Conventions.** On this page $O\subseteq\mathbb{R}^n$ is nonempty and open, $I\subseteq\mathbb{R}$ is an open interval, and
$f\colon O\times I\to\mathbb{R}^n$ is a map of class $C^k$ with $k\ge1$. We consider the family of differential equations

$$
x'=f(x,a)
$$ (eq-family-with-a-parameter)

with the parameter $a\in I$. Partial derivatives are written as indices: for example $f_a$ is the derivative with respect to $a$, and
$D_xf$ is the derivative with respect to $x$. An *equilibrium* for the parameter $a$ is a point $x$ with $f(x,a)=0$. Stable, asymptotically
stable, and unstable equilibria are those of {prf:ref}`def-stability-of-equilibria`. We write $o(h)$ for a function with $o(h)/h\to0$.

(sec-persistence-of-equilibria)=
## Persistence

:::{prf:definition} Bifurcation of equilibria
:label: def-bifurcation-of-equilibria

Let $Z$ be the set of all $(x,a)\in O\times I$ with $f(x,a)=0$. A point $(x_0,a_0)\in Z$ is a *bifurcation point of equilibria* if it has
no neighbourhood $U\times J$ such that $Z\cap(U\times J)$ is the graph of a continuous function $J\to U$. Then $a_0$ is called a
*bifurcation value*.
:::

If $f(0,a)=0$ for all $a\in I$, then $(0,a_0)$ is a bifurcation point if and only if every neighbourhood of $(0,a_0)$ contains a point
$(x,a)\in Z$ with $x\ne0$. The word bifurcation is also used when only the stability changes, as in Subsection [](#sec-hopf-bifurcation). A
picture of the set $Z$, in which the stable and the unstable equilibria are drawn differently, is called a *bifurcation diagram*.

:::{prf:proposition} Persistence
:label: prop-persistence-of-equilibria

Let $f(x_0,a_0)=0$, and let the matrix $A=D_xf(x_0,a_0)$ be invertible.

1. The point $(x_0,a_0)$ is not a bifurcation point. Near $(x_0,a_0)$ the set $Z$ is the graph $\{(\xi(a),a)\}$ of a function $\xi$ of
   class $C^k$ with $\xi(a_0)=x_0$ and $\xi'(a_0)=-A^{-1}f_a(x_0,a_0)$.
1. If all eigenvalues of $A$ have negative real parts, then $\xi(a)$ is asymptotically stable for all $a$ near $a_0$. If $A$ has an
   eigenvalue with a positive real part, then $\xi(a)$ is unstable for all $a$ near $a_0$.
:::

:::{prf:proof}
(1) This is the implicit function theorem ({prf:ref}`thm-implicit-function`).

(2) Let $A(a)=D_xf(\xi(a),a)$, which depends continuously on $a$. By {prf:ref}`thm-stability-by-linearisation` it suffices to show that the
condition on the eigenvalues of $A$ holds for $A(a)$ if $a$ is near $a_0$. Let $a_k\to a_0$. The eigenvalues of the matrices $A(a_k)$ are
bounded.

Suppose that every $A(a_k)$ has an eigenvalue $\mu_k$ with $\operatorname{Re}\mu_k\ge0$. A subsequence of $(\mu_k)$ has a limit $\mu$. Then
$\det(\mu-A)=0$ and $\operatorname{Re}\mu\ge0$, and not all eigenvalues of $A$ have negative real parts.

Let $\mu$ be an eigenvalue of $A$ with $\operatorname{Re}\mu>0$, and suppose that the eigenvalues $\lambda_{k,1},\dots,\lambda_{k,n}$ of
every $A(a_k)$ have real parts $\le0$. Then $|\det(\mu-A(a_k))|=\prod_j|\mu-\lambda_{k,j}|\ge(\operatorname{Re}\mu)^n$, and in the limit
$\det(\mu-A)\ne0$, a contradiction.
:::

(sec-bifurcations-in-one-variable)=
## One variable

In this subsection $n=1$ and $O$ is an open interval. An equilibrium $x$ for the parameter $a$ is asymptotically stable if $f_x(x,a)<0$,
and unstable if $f_x(x,a)>0$ ({prf:ref}`thm-stability-by-linearisation`).

:::{prf:theorem} Fold
:label: thm-fold-bifurcation

Let $f$ be of class $C^2$, let $f(x_0,a_0)=0$ and $f_x(x_0,a_0)=0$, and suppose that

$$
p=f_a(x_0,a_0)\ne0,\qquad q=f_{xx}(x_0,a_0)\ne0 .
$$

1. Near $(x_0,a_0)$ the set $Z$ is the graph $a=\varphi(x)$ of a function $\varphi$ of class $C^2$ with $\varphi(x_0)=a_0$,
   $\varphi'(x_0)=0$, and $\varphi''(x_0)=-q/p$.
1. There are open intervals $U$ about $x_0$ and $J$ about $a_0$ such that for $a\in J$ the number of equilibria in $U$ is $2$ if
   $pq(a-a_0)<0$, $1$ if $a=a_0$, and $0$ if $pq(a-a_0)>0$. In the first case the equilibria are

   $$
   x_\pm(a)=x_0\pm\sqrt{-\frac{2p(a-a_0)}q}\;(1+o(1))\qquad(a\to a_0).
   $$

1. If $U$ and $J$ are small and $q<0$, then $x_+(a)$ is asymptotically stable and $x_-(a)$ is unstable. If $q>0$, then it is the other way
   round.
:::

:::{prf:proof}
(1) Since $p\ne0$, the implicit function theorem gives $\varphi$. We differentiate $f(x,\varphi(x))=0$ and obtain

$$
f_x(x,\varphi(x))+f_a(x,\varphi(x))\,\varphi'(x)=0 .
$$ (eq-fold-derivative)

For $x=x_0$ this is $p\varphi'(x_0)=0$. We differentiate once more at $x_0$ and obtain $q+p\varphi''(x_0)=0$.

(2) By (1) there are open intervals $U_0$ about $x_0$ and $J_0$ about $a_0$ such that for $(x,a)\in U_0\times J_0$ we have $f(x,a)=0$ if
and only if $a=\varphi(x)$. Let $\delta>0$ be so small that $[x_0-\delta,x_0+\delta]\subseteq U_0$ and that $\varphi'(x)$ has the sign of
$-(q/p)(x-x_0)$ for $0<|x-x_0|\le\delta$. Then $\varphi$ is strictly monotone on both sides of $x_0$. Let $U=(x_0-\delta,x_0+\delta)$, and
let $J\subseteq J_0$ be an open interval with the centre $a_0$ whose radius is less than $|\varphi(x_0\pm\delta)-a_0|$. By the intermediate
value theorem every $a\in J$ with $pq(a-a_0)<0$ is a value of $\varphi$ exactly once on each side of $x_0$, and the values $a$ with
$pq(a-a_0)>0$ are not taken. By Taylor's formula $a-a_0=-\frac q{2p}(x_\pm(a)-x_0)^2(1+o(1))$, and this gives the formula for $x_\pm(a)$.

(3) By {eq}`eq-fold-derivative` we have $f_x(x,\varphi(x))=-p\,\varphi''(x_0)(x-x_0)(1+o(1))=q(x-x_0)(1+o(1))$ as $x\to x_0$. So $f_x$ has
the sign of $q$ at $x_+(a)$ and the sign of $-q$ at $x_-(a)$.
:::

If one adds the equation $y'=-y$ to the equation in one variable, then one of the two equilibria becomes a saddle and the other one a node.
This explains the name saddle-node bifurcation.

:::{prf:theorem} Transcritical bifurcation
:label: thm-transcritical-bifurcation

Let $f$ be of class $C^2$, let $0\in O$ and $f(0,a)=0$ for all $a\in I$, let $f_x(0,a_0)=0$, and suppose that

$$
m=f_{xa}(0,a_0)\ne0,\qquad q=f_{xx}(0,a_0)\ne0 .
$$

1. Near $(0,a_0)$ the set $Z$ is the union of the line $x=0$ and the graph of a function $x=\psi(a)$ of class $C^1$ with $\psi(a_0)=0$ and
   $\psi'(a_0)=-2m/q$.
1. For $a\ne a_0$ near $a_0$ one of the two equilibria $0$ and $\psi(a)$ is asymptotically stable and the other one is unstable. The point
   $0$ is asymptotically stable if $m(a-a_0)<0$, and unstable if $m(a-a_0)>0$.
:::

:::{prf:proof}
We may suppose that $O$ is an interval. Let

$$
g(x,a)=\int_0^1f_x(\sigma x,a)\,d\sigma .
$$ (eq-divided-by-x)

Then $f(x,a)=xg(x,a)$, and $g$ is of class $C^1$ with $g(0,a)=f_x(0,a)$. So $g(0,a_0)=0$, $g_a(0,a_0)=m$, and
$g_x(0,a_0)=\int_0^1\sigma q\,d\sigma=\frac q2$. The points of $Z$ with $x\ne0$ are zeros of $g$.

(1) Since $g_x(0,a_0)\ne0$, the implicit function theorem gives $\psi$, and $\psi'(a_0)=-g_a/g_x=-2m/q$.

(2) We have $f_x(0,a)=m(a-a_0)+o(a-a_0)$. We have $f_x=g+xg_x$ and $g(\psi(a),a)=0$. Since $\psi(a)=-\frac{2m}q(a-a_0)+o(a-a_0)$ and
$g_x(\psi(a),a)\to\frac q2$ as $a\to a_0$, we obtain

$$
f_x(\psi(a),a)=\psi(a)\,g_x(\psi(a),a)=-m(a-a_0)+o(a-a_0).
$$

So these two derivatives have different signs for $a\ne a_0$ near $a_0$.
:::

:::{prf:theorem} Pitchfork bifurcation
:label: thm-pitchfork-bifurcation

Let $O=(-c,c)$, let $f$ be of class $C^3$, and let $f(-x,a)=-f(x,a)$ for all $(x,a)$. Let $f_x(0,a_0)=0$, and suppose that

$$
m=f_{xa}(0,a_0)\ne0,\qquad\kappa=f_{xxx}(0,a_0)\ne0 .
$$

1. There are open intervals $U$ about $0$ and $J$ about $a_0$ such that for $a\in J$ the equilibria in $U$ are $0$ and, if
   $m\kappa(a-a_0)<0$, two further points $\pm x(a)$ with

   $$
   x(a)=\sqrt{-\frac{6m(a-a_0)}\kappa}\;(1+o(1))\qquad(a\to a_0).
   $$

1. Let $U$ and $J$ be small. The point $0$ is asymptotically stable if $m(a-a_0)<0$, and unstable if $m(a-a_0)>0$. The points $\pm x(a)$
   are asymptotically stable if $\kappa<0$, and unstable if $\kappa>0$.
:::

:::{prf:proof}
Since $f$ is odd in $x$, we have $f(0,a)=0$. Let $g$ be the function in {eq}`eq-divided-by-x`. It is of class $C^2$ and even in $x$, and
$f(x,a)=xg(x,a)$. We have $g(0,a_0)=0$, $g_a(0,a_0)=m$, $g_x(0,a_0)=0$, and $g_{xx}(0,a_0)=\int_0^1\sigma^2\kappa\,d\sigma=\frac\kappa3$.

(1) The function $g$ satisfies the assumptions of {prf:ref}`thm-fold-bifurcation` at $(0,a_0)$ with $p=m$ and $q=\frac\kappa3$. So for $a$
near $a_0$ it has two zeros near $0$ if $m\kappa(a-a_0)<0$, and no zero near $0$ other than $0$ itself if $m\kappa(a-a_0)\ge0$. Since $g$
is even in $x$, the two zeros are $\pm x(a)$ with $x(a)>0$. The formula for $x(a)$ is that of {prf:ref}`thm-fold-bifurcation`(2).

(2) We have $f_x(0,a)=m(a-a_0)+o(a-a_0)$. At the points $x=\pm x(a)$ we have $g=0$, and hence $f_x=g+xg_x=xg_x$. The proof of
{prf:ref}`thm-fold-bifurcation`(3) shows that $g_x=\frac\kappa3x\,(1+o(1))$ at these points. So $f_x=\frac\kappa3x(a)^2(1+o(1))$ has the
sign of $\kappa$.
:::

The pitchfork is called *supercritical* if $\kappa<0$. Then the new equilibria are stable, and they exist for the parameters for which $0$
is unstable. It is called *subcritical* if $\kappa>0$. Then the new equilibria are unstable, and they exist for the parameters for which
$0$ is stable. When $0$ loses its stability in a supercritical pitchfork, the system moves to an equilibrium near $0$. In the subcritical
case there is then no stable equilibrium near $0$, and the solutions that start near $0$, but not at $0$, go away from $0$.

:::{prf:example} Normal forms
:label: ex-normal-forms-of-bifurcations

Let $(x_0,a_0)=(0,0)$.

1. The equation $x'=a-x^2$ has a fold. For $a>0$ the equilibrium $\sqrt a$ is asymptotically stable, and $-\sqrt a$ is unstable. For $a<0$
   there are no equilibria.
1. The equation $x'=ax-x^2$ has a transcritical bifurcation with the equilibria $0$ and $a$. The larger one of the two is asymptotically
   stable.
1. The equation $x'=ax-x^3$ has a supercritical pitchfork with the equilibria $0$ and $\pm\sqrt a$ for $a>0$. The equation $x'=ax+x^3$ has
   a subcritical pitchfork with the equilibria $0$ and $\pm\sqrt{-a}$ for $a<0$.
1. The equation $x'=x(1-x)-h$ describes a population with a constant harvest $h\ge0$. It has a fold at $x=\frac12$, $h=\frac14$. For
   $h<\frac14$ its equilibria are

   $$
   x_\pm=\tfrac12\bigl(1\pm\sqrt{1-4h}\bigr) .
   $$

   The point $x_+$ is asymptotically stable, and $x_-$ is unstable. For $h>\frac14$ every solution with a positive initial value reaches
   the value $0$.
:::

:::{prf:proof}
In (1) to (3) the equilibria are the zeros of the right-hand side, and the stability follows from the sign of the derivative. For example,
in (3) the derivative of $ax-x^3$ at $\pm\sqrt a$ is $-2a$. The numbers in the theorems are $p=1$, $q=-2$ in (1), $m=1$, $q=-2$ in (2), and
$m=1$, $\kappa=\mp6$ in (3).

(4) At $(\frac12,\frac14)$ the right-hand side $f$ and the derivative $f_x=1-2x$ are $0$, and $f_h=-1$, $f_{xx}=-2$. The derivative at
$x_\pm$ is $\mp\sqrt{1-4h}$. For $h>\frac14$ we have $f=-(x-\frac12)^2-(h-\frac14)\le-(h-\frac14)<0$.
:::

For $h=\frac3{16}$ the equilibria in (4) are $\frac34$ and $\frac14$. For $h=\frac14$ there is an equilibrium at the level $\frac12$, and a
small increase of the harvest makes the population die out.

:::{prf:example} A bead on a rotating hoop
:label: ex-bead-on-a-rotating-hoop

A bead slides with friction on a vertical circular hoop that rotates about its vertical diameter. In suitable units the angle $x$ from the
lowest point satisfies

$$
x''=-\delta x'-\sin x+a\sin x\cos x
$$

with $\delta>0$, where $a\ge0$ is proportional to the square of the speed of rotation. Consider the equilibria $(x,0)$ of the system for
$(x,x')$ with $|x|<\pi$. For $a\le1$ the only one is $(0,0)$. For $a>1$ there are also $(\pm\arccos\frac1a,0)$. The point $(0,0)$ is
asymptotically stable for $a<1$ and unstable for $a>1$, and the other two are asymptotically stable.
:::

:::{prf:proof}
Let $F(x,a)=\sin x\,(a\cos x-1)$. The system is $x'=y$, $y'=-\delta y+F(x,a)$, and its equilibria are the points $(x,0)$ with $F(x,a)=0$.
This gives the list. The matrix of the linear part has the trace $-\delta<0$ and the determinant $-F_x(x,a)$. So the equilibrium is
asymptotically stable if $F_x<0$, and it is unstable if $F_x>0$. We have $F_x(x,a)=\cos x\,(a\cos x-1)-a\sin^2x$. So $F_x(0,a)=a-1$, and
$F_x=-a\sin^2x<0$ at the points with $\cos x=\frac1a$, $a>1$.
:::

The function $F$ is odd in $x$ with $F_x=0$, $F_{xa}=1$, and $F_{xxx}=-3$ at $(0,1)$. So $x'=F(x,a)$ has a supercritical pitchfork at
$a=1$, and the angle is approximately $\sqrt{2(a-1)}$. For $a=2$ it is exactly $\frac\pi3$.

(sec-reduction-to-one-variable)=
## Reduction to one variable

Let $X$ and $Y$ be real Banach spaces, for example $X=Y=\mathbb{R}^n$, let $\Omega\subseteq X\times\mathbb{R}$ be open with
$(0,0)\in\Omega$, and let $F\colon\Omega\to Y$ be of class $C^k$ with $k\ge1$ and $F(0,0)=0$. Let $L=D_xF(0,0)$, and suppose that

$$
\ker L=\mathbb{R}v\ \text{ with }v\ne0,\qquad\operatorname{ran}L=\ker\psi\ \text{ with }\psi\in Y^*,\ \psi\ne0 .
$$ (eq-simple-kernel)

For $X=Y=\mathbb{R}^n$ this says that the kernel of $L$ has the dimension $1$, and $\psi$ is a left eigenvector of $L$ for the eigenvalue
$0$. Let $X_1$ be a closed complement of $\mathbb{R}v$ in $X$ ({prf:ref}`prop-finite-complemented`), and let $w\in Y$ with $\psi(w)=1$.

:::{prf:theorem} Lyapunov–Schmidt reduction
:label: thm-lyapunov-schmidt-reduction

1. There are $\varepsilon>0$, an open neighbourhood $N\subseteq\Omega$ of $(0,0)$, and a map
   $\eta\colon(-\varepsilon,\varepsilon)^2\to X_1$ of class $C^k$ with $\eta(0,0)=0$ and the following property. Let

   $$
   g(s,a)=\psi\bigl(F(sv+\eta(s,a),a)\bigr)\qquad(|s|,|a|<\varepsilon) .
   $$

   Then $(s,a)\mapsto(sv+\eta(s,a),a)$ is a bijection from the set of the zeros of $g$ onto the set of the zeros of $F$ in $N$.
1. At $(0,0)$ we have $\eta_s=0$, $g=g_s=0$, and $g_a=\psi(F_a)$. If $k\ge2$, then $g_{ss}=\psi(D_x^2F(v,v))$.
1. Let $F(0,a)=0$ for all $a$ near $0$. Then $\eta(0,a)=0$ and $g(0,a)=0$ for all $a$ near $0$. If $k\ge2$, then
   $g_{sa}(0,0)=\psi(\partial_aD_xF(0,0)v)$.
1. Let $F(-x,a)=-F(x,a)$ for all $(x,a)$ near $(0,0)$. Then $\eta$ and $g$ are odd in $s$ for small $(s,a)$. If $k\ge3$, then
   $g_{sss}(0,0)=\psi(D_x^3F(0,0)(v,v,v))$.
:::

:::{prf:proof}
(1) Let $Qy=y-\psi(y)w$. This is a bounded projection of $Y$ onto $R=\operatorname{ran}L$, and $F(x,a)=0$ if and only if $QF(x,a)=0$ and
$\psi(F(x,a))=0$. The map $H(s,a,u)=QF(sv+u,a)$ is defined near $0$ in $\mathbb{R}\times\mathbb{R}\times X_1$ and has values in the Banach
space $R$. Its derivative with respect to $u$ at $0$ is the restriction $L|_{X_1}\colon X_1\to R$. This operator is bijective, and its
inverse is bounded by the inverse mapping theorem. So the implicit function theorem gives $\varepsilon>0$, an open neighbourhood $V$ of $0$
in $X_1$, and $\eta\colon(-\varepsilon,\varepsilon)^2\to V$ such that for $|s|,|a|<\varepsilon$ and $u\in V$ we have $H(s,a,u)=0$ if and
only if $u=\eta(s,a)$. Let $N$ be the set of all $(sv+u,a)$ with $|s|,|a|<\varepsilon$ and $u\in V$. It is open, and the claim follows.

(2) We differentiate $QF(sv+\eta(s,a),a)=0$ with respect to $s$ at $(0,0)$ and obtain $L\eta_s=QL(v+\eta_s)=0$. Since $\eta_s\in X_1$, this
gives $\eta_s=0$. Since $\psi\circ L=0$, we obtain $g_s=\psi(L(v+\eta_s))=0$ and $g_a=\psi(L\eta_a+F_a)=\psi(F_a)$. In the same way
$g_{ss}=\psi(D_x^2F(v,v)+L\eta_{ss})=\psi(D_x^2F(v,v))$.

(3) We have $H(0,a,0)=0$, and hence $\eta(0,a)=0$ by the uniqueness in (1). So $\eta_a(0,0)=0$, and

$$
g_{sa}=\psi\bigl(D_x^2F(v+\eta_s,\eta_a)+\partial_aD_xF(v+\eta_s)+L\eta_{sa}\bigr)=\psi(\partial_aD_xF\,v)\quad\text{at }(0,0).
$$

(4) For small $(s,a)$ both $\eta(-s,a)$ and $-\eta(s,a)$ are small solutions $u$ of $H(-s,a,u)=0$. So they are equal, and $g$ is odd in
$s$. Since $F$ is odd in $x$, we have $D_x^2F(0,0)=0$. So the third derivative of $s\mapsto F(sv+\eta(s,0),0)$ at $0$ is
$D_x^3F(v,v,v)+L\eta_{sss}$, and $\psi$ maps it to $\psi(D_x^3F(v,v,v))$.
:::

So {prf:ref}`thm-fold-bifurcation`, {prf:ref}`thm-transcritical-bifurcation`, and {prf:ref}`thm-pitchfork-bifurcation`, applied to $g$,
describe the zeros of $F$. For example, if $\psi(F_a)\ne0$ and $\psi(D_x^2F(v,v))\ne0$ at $(0,0)$, then two zeros of $F$ meet at $(0,0)$
and vanish. In $\mathbb{R}^n$ the function $g$ also decides the stability.

:::{prf:corollary} Stability after the reduction
:label: cor-stability-after-reduction

Let $X=Y=\mathbb{R}^n$, let $0$ be a simple zero of the characteristic polynomial of $L$, and let all other eigenvalues of $L$ have
negative real parts. Then $\psi(v)\ne0$, and we choose $\psi(v)=1$, $w=v$, and $X_1=\operatorname{ran}L$. If a zero $(s,a)$ of $g$ is
sufficiently near to $(0,0)$, then the equilibrium $sv+\eta(s,a)$ of $x'=F(x,a)$ is asymptotically stable if $g_s(s,a)<0$, and unstable if
$g_s(s,a)>0$.
:::

:::{prf:proof}
Let $R=\operatorname{ran}L$. If $v=Lu$, then $L^2u=0$ and $Lu\ne0$, and $0$ would not be a simple zero. So $v\notin R=\ker\psi$, and
$\mathbb{R}^n=\mathbb{R}v\oplus R$. The eigenvalues of $L|_R$ are the eigenvalues of $L$ other than $0$.

Let $A=D_xF(sv+\eta(s,a),a)$. With respect to $\mathbb{R}v\oplus R$ it is a block matrix with the entries $\alpha\in\mathbb{R}$,
$\beta\colon R\to\mathbb{R}$, $\gamma\in R$, and $D\colon R\to R$. The derivatives of $g$ and of $QF(sv+\eta,a)=0$ with respect to $s$ give

$$
g_s=\alpha+\beta\eta_s,\qquad0=\gamma+D\eta_s .
$$

For small $(s,a)$ the matrix $D$ is near $L|_R$. So it is invertible, and $g_s=\alpha-\beta D^{-1}\gamma$. Hence

$$
\det A=\det D\cdot g_s(s,a) .
$$ (eq-determinant-after-reduction)

Let $c>0$ be such that the eigenvalues of $L$ other than $0$ have real parts less than $-c$. We claim that for $A$ near $L$ exactly one
eigenvalue $\mu$ of $A$, counted with multiplicity, has a real part $\ge-c$. Otherwise there are matrices $A_k\to L$ that have none or at
least two. If they have none, then $|\det A_k|\ge c^n$, in contradiction to $\det L=0$. If they have two, then these tend to $0$, because
their limit points are eigenvalues of $L$ with real parts $\ge-c$. So the characteristic polynomials of $A_k$ are products of two linear
factors that tend to $\lambda$ and of monic polynomials with bounded coefficients. In the limit $\lambda^2$ divides the characteristic
polynomial of $L$, a contradiction.

The eigenvalue $\mu$ is real, because $\bar\mu$ is also an eigenvalue. The product of the other eigenvalues of $A$ has the sign
$(-1)^{n-1}$, because those that are not real occur in conjugate pairs. The same holds for $\det D$. So
{eq}`eq-determinant-after-reduction` shows that $\mu$ has the sign of $g_s(s,a)$, and the claim follows from
{prf:ref}`thm-stability-by-linearisation`.
:::

:::{prf:theorem} Bifurcation from a simple eigenvalue
:label: thm-bifurcation-from-a-simple-eigenvalue

Let $k\ge2$, let $F(0,a)=0$ for all $a$ near $0$, and let $M=\partial_aD_xF(0,0)$. Suppose that {eq}`eq-simple-kernel` holds and that
$Mv\notin\operatorname{ran}L$. Then there are $\varepsilon>0$, a neighbourhood $N$ of $(0,0)$, and functions
$\varphi\colon(-\varepsilon,\varepsilon)\to\mathbb{R}$ and $\tau\colon(-\varepsilon,\varepsilon)\to X_1$ of class $C^{k-1}$ with
$\varphi(0)=0$ and $\tau(0)=0$ such that the zeros of $F$ in $N$ are the points $(0,a)\in N$ and the points

$$
\bigl(s(v+\tau(s)),\varphi(s)\bigr)\qquad(|s|<\varepsilon).
$$

Moreover

$$
\varphi'(0)=-\frac{\psi(D_x^2F(0,0)(v,v))}{2\psi(Mv)} .
$$

If $k\ge3$ and $F$ is odd in $x$, then

$$
\varphi'(0)=0,\qquad\varphi''(0)=-\frac{\psi(D_x^3F(0,0)(v,v,v))}{3\psi(Mv)} .
$$
:::

:::{prf:proof}
Let $\eta$ and $g$ be as in {prf:ref}`thm-lyapunov-schmidt-reduction`. Since $g(0,a)=0$ and $\eta(0,a)=0$, we have $g(s,a)=s\,h(s,a)$ and
$\eta(s,a)=s\,\zeta(s,a)$ with

$$
h(s,a)=\int_0^1g_s(\sigma s,a)\,d\sigma,\qquad\zeta(s,a)=\int_0^1\eta_s(\sigma s,a)\,d\sigma ,
$$

and the functions $h$ and $\zeta$ are of class $C^{k-1}$. At $(0,0)$ we have $h=g_s=0$, $\zeta=\eta_s=0$, and $h_a=g_{sa}=\psi(Mv)\ne0$. By
the implicit function theorem the zeros of $h$ near $(0,0)$ are the points $(s,\varphi(s))$ of a graph, where $\varphi$ is of class
$C^{k-1}$ and $\varphi(0)=0$. The zeros of $g$ near $(0,0)$ are the points $(0,a)$ and $(s,\varphi(s))$. So the claim on the zeros of $F$
holds with $\tau(s)=\zeta(s,\varphi(s))$.

We have $h_s=\frac12g_{ss}$ at $(0,0)$, and hence $\varphi'(0)=-h_s/h_a=-g_{ss}/(2g_{sa})$. If $F$ is odd in $x$, then $g_{ss}=0$ and
$h_{ss}=\frac13g_{sss}$, and $\varphi''(0)=-h_{ss}/h_a=-g_{sss}/(3g_{sa})$. {prf:ref}`thm-lyapunov-schmidt-reduction` gives the values of
these derivatives.
:::

:::{prf:example} Buckling of a rod
:label: ex-buckling-of-a-rod

Consider the boundary value problem

$$
u''+\lambda\sin u=0,\qquad u(0)=u(\pi)=0
$$

with the parameter $\lambda>0$. It describes the angle $u$ between a thin elastic rod and the direction of a load that is proportional to
$\lambda$, if the rod keeps this direction at both ends and one end can move freely. The solution $u=0$ is the straight rod. Let $k\ge1$ be
an integer. Near $u=0$, $\lambda=k^2$ the solutions other than $0$ form a curve

$$
u=s\,(\sin kx+\tau(s)),\qquad\lambda=k^2+\frac{k^2}8s^2+o(s^2)\qquad(s\to0) .
$$

In particular the rod can buckle when $\lambda$ becomes greater than $1$. If $\lambda>0$ is not the square of an integer, then $0$ is the
only solution near $0$.
:::

:::{prf:proof}
Let $X$ be the space of all $u\in C^2[0,\pi]$ with $u(0)=u(\pi)=0$, let $Y=C[0,\pi]$, and let $F(u,a)=u''+(\lambda_0+a)\sin u$. The series
of the sine converges in the Banach algebra $C[0,\pi]$. So $F$ is of class $C^\infty$, and it is odd in $u$. We have $Lv=v''+\lambda_0v$
and $Mv=v$.

Let $\lambda_0=\nu^2$ with $\nu>0$. For $w\in Y$ the solutions of $v''+\nu^2v=w$ with $v(0)=0$ are

$$
v(x)=c\sin\nu x+\frac1\nu\int_0^x\sin\nu(x-t)\,w(t)\,dt\qquad(c\in\mathbb{R}).
$$

If $\nu$ is not an integer, then there is exactly one $c$ with $v(\pi)=0$. So $L$ is bijective, and by the implicit function theorem $0$ is
the only zero near $0$. Let $\nu=k$. Then $v(\pi)=0$ if and only if $\int_0^\pi\sin(kt)\,w(t)\,dt=0$. So {eq}`eq-simple-kernel` holds with
$v=\sin kx$ and $\psi(w)=\frac2\pi\int_0^\pi\sin(kt)\,w(t)\,dt$. Since $\psi(Mv)=1$, {prf:ref}`thm-bifurcation-from-a-simple-eigenvalue`
applies. The third derivative of $F$ at $0$ maps $(v,v,v)$ to $-k^2v^3$, and $\int_0^\pi\sin^4kt\,dt=\frac{3\pi}8$. So
$\varphi''(0)=\frac{k^2}3\cdot\frac2\pi\cdot\frac{3\pi}8=\frac{k^2}4$.
:::

(sec-hopf-bifurcation)=
## The Hopf bifurcation

In this subsection $n=2$. We identify $\mathbb{R}^2$ with $\mathbb{C}$ by $z=x+iy$. Consider first one equation with an equilibrium at $0$
whose linear part is a centre. Its eigenvalues are $\pm i\omega$ with $\omega>0$. After a linear change of the coordinates the linear part
is the rotation $z\mapsto i\omega z$, and the equation is

$$
x'=-\omega y+p(x,y),\qquad y'=\omega x+q(x,y),
$$ (eq-weak-focus)

where $p$ and $q$ are $0$ at $(0,0)$ together with their first derivatives. We suppose that $p$ and $q$ are of class $C^3$ near $(0,0)$.

:::{prf:definition} First Lyapunov coefficient
:label: def-first-lyapunov-coefficient

Taylor's formula for the equation {eq}`eq-weak-focus` is

$$
z'=i\omega z+Az^2+Bz\bar z+C\bar z^2+Ez^3+Mz^2\bar z+\cdots+o(|z|^3)
$$

with complex numbers $A$, $B$, $C$, $E$, $M$, where the dots are terms with $z\bar z^2$ and $\bar z^3$. The number

$$
\ell=\operatorname{Re}M-\frac1\omega\operatorname{Im}(AB)
$$

is the *first Lyapunov coefficient* of the equilibrium $0$ in these coordinates.
:::

The linear maps that commute with the rotation are the maps $z\mapsto cz$ with $c\in\mathbb{C}$. If $z=c\zeta$, then in the equation for
$\zeta$ the numbers $A$, $B$, and $M$ are replaced by $cA$, $\bar cB$, and $|c|^2M$. So $\ell$ is replaced by $|c|^2\ell$, and the sign of
$\ell$ does not depend on the choice of the coordinates. If $\ell\ne0$, then the orbits near $0$ are spirals, as at a focus, and the
equilibrium is called a *weak focus*.

:::{prf:lemma} Formula for the coefficient
:label: lem-formula-for-the-first-lyapunov-coefficient

With the derivatives of $p$ and $q$ at $(0,0)$ we have

$$
\begin{aligned}
16\,\ell={}&p_{xxx}+p_{xyy}+q_{xxy}+q_{yyy}\\
&+\frac1\omega\bigl(p_{xy}(p_{xx}+p_{yy})-q_{xy}(q_{xx}+q_{yy})-p_{xx}q_{xx}+p_{yy}q_{yy}\bigr).
\end{aligned}
$$
:::

:::{prf:proof}
Let $N=p+iq$. With $\partial_z=\frac12(\partial_x-i\partial_y)$ and $\partial_{\bar z}=\frac12(\partial_x+i\partial_y)$ we have

$$
A=\tfrac12\partial_z^2N=\tfrac18(N_{xx}-N_{yy}-2iN_{xy}),\qquad B=\partial_z\partial_{\bar z}N=\tfrac14(N_{xx}+N_{yy}),
$$

and $M=\frac12\partial_z^2\partial_{\bar z}N=\frac1{16}(\partial_x-i\partial_y)(N_{xx}+N_{yy})$. So
$16\operatorname{Re}M=p_{xxx}+p_{xyy}+q_{xxy}+q_{yyy}$. Further

$$
32AB=\bigl((p_{xx}-p_{yy}+2q_{xy})+i(q_{xx}-q_{yy}-2p_{xy})\bigr)\bigl((p_{xx}+p_{yy})+i(q_{xx}+q_{yy})\bigr),
$$

and the imaginary part of the right-hand side is

$$
2p_{xx}q_{xx}-2p_{yy}q_{yy}+2q_{xy}(q_{xx}+q_{yy})-2p_{xy}(p_{xx}+p_{yy}) .
$$

This gives the formula.
:::

:::{prf:theorem} Stability of a weak focus
:label: thm-stability-of-a-weak-focus

Let $\ell$ be the first Lyapunov coefficient of the equilibrium $0$ of {eq}`eq-weak-focus`.

1. There is a real polynomial $W$ in $x$ and $y$ of degree at most $4$ with $W=x^2+y^2+\text{(terms of degree $3$ and $4$)}$ whose
   derivative along the solutions is

   $$
   \dot W=2\ell(x^2+y^2)^2+o\bigl((x^2+y^2)^2\bigr)\qquad\text{as }(x,y)\to(0,0).
   $$

1. If $\ell<0$, then $0$ is asymptotically stable. If $\ell>0$, then $0$ is unstable, and it is asymptotically stable for the system with
   reversed time.
:::

:::{prf:proof}
(1) Write $z'=i\omega z+N_2+N_3+o(|z|^3)$ with the terms $N_2$ and $N_3$ of degree $2$ and $3$. For a polynomial $P$ in $z$ and $\bar z$
let $\Lambda P=i\omega(zP_z-\bar zP_{\bar z})$. This is its derivative along the solutions of $z'=i\omega z$, and

$$
\Lambda(z^j\bar z^k)=i\omega(j-k)z^j\bar z^k .
$$

So $\Lambda$ is invertible on the forms of degree $3$, and on the forms of degree $4$ its range is the span of the monomials other than
$z^2\bar z^2$. If $P$ is real, that is, $\bar P=P$, then so is $\Lambda P$.

We seek $W=z\bar z+W_3+W_4$ with real forms $W_3$ and $W_4$ of degree $3$ and $4$. The terms of degree $3$ in $\dot W$ are
$2\operatorname{Re}(\bar zN_2)+\Lambda W_3$. Here

$$
2\operatorname{Re}(\bar zN_2)=2\operatorname{Re}\bigl((A+\bar B)z^2\bar z+\bar Cz^3\bigr).
$$

So the sum is $0$ for

$$
W_3=2\operatorname{Re}\Bigl(\frac{i(A+\bar B)}\omega z^2\bar z+\frac{i\bar C}{3\omega}z^3\Bigr).
$$

The terms of degree $4$ in $\dot W$ are $2\operatorname{Re}(\bar zN_3)+2\operatorname{Re}(\partial_zW_3\cdot N_2)+\Lambda W_4$. We choose
$W_4$ such that all monomials other than $z^2\bar z^2$ cancel. It is real, because $\Lambda$ maps real forms to real forms. The coefficient
of $z^2\bar z^2$ in $2\operatorname{Re}(\bar zN_3)$ is $2\operatorname{Re}M$. Since

$$
\partial_zW_3=\frac{2i(A+\bar B)}\omega z\bar z-\frac{i(\bar A+B)}\omega\bar z^2+\frac{i\bar C}\omega z^2,
$$

the coefficient of $z^2\bar z^2$ in $\partial_zW_3\cdot N_2$ is

$$
\frac i\omega\bigl(2(A+\bar B)B-(\bar A+B)A+\bar CC\bigr)=\frac i\omega\bigl(AB+2|B|^2-|A|^2+|C|^2\bigr).
$$

Twice its real part is $-\frac2\omega\operatorname{Im}(AB)$. So the coefficient of $z^2\bar z^2$ in $\dot W$ is $2\ell$. All other terms of
$\dot W$ are $o(|z|^4)$.

(2) We have $W>0$ near $0$ outside of $0$. If $\ell<0$, then $\dot W<0$ there, and $W$ is a strict Lyapunov function. So $0$ is
asymptotically stable by {prf:ref}`thm-lyapunov-stability-theorem`(2). If $\ell>0$, this holds for the system with reversed time. So there
is a point $z_1\ne0$ whose solution tends to $0$ as $t\to-\infty$. Solutions that start arbitrarily near to $0$ reach $z_1$, and $0$ is
unstable.
:::

Now let the equation depend on a parameter, and let a pair of eigenvalues cross the imaginary axis.

:::{prf:theorem} Hopf bifurcation in the plane
:label: thm-hopf-bifurcation

Let $n=2$, let $f$ be of class $C^4$, let $f(x_0,a_0)=0$, and let $D_xf(x_0,a_0)$ have the eigenvalues $\pm i\omega$ with $\omega>0$. Let
$\xi(a)$ be the equilibrium near $x_0$ for $a$ near $a_0$, let $\alpha(a)\pm i\beta(a)$ be the eigenvalues of $D_xf(\xi(a),a)$ with
$\beta(a_0)=\omega$, and suppose that

$$
\alpha'(a_0)\ne0 .
$$

Let $e\in\mathbb{R}^2$ with $|e|=1$, and let $\ell$ be the first Lyapunov coefficient of $x_0$ for $a=a_0$ in the coordinates with the
basis $e$, $\omega^{-1}D_xf(x_0,a_0)e$.

1. There are $\varepsilon>0$ and a function $a_*\colon[0,\varepsilon)\to I$ of class $C^2$ with

   $$
   a_*(r)=a_0-\frac\ell{\alpha'(a_0)}\,r^2+o(r^2)\qquad(r\to0)
   $$

   such that for $0<r<\varepsilon$ the point $\xi(a_*(r))+re$ belongs to a closed orbit $\Gamma_r$ of $x'=f(x,a_*(r))$. As $r\to0$, the
   orbits $\Gamma_r$ shrink to $x_0$, and their periods tend to $2\pi/\omega$.
1. There are neighbourhoods $U$ of $x_0$ and $J$ of $a_0$ such that for $a\in J$ every closed orbit of $x'=f(x,a)$ in $U$ is $\Gamma_r$ for
   exactly one $r\in(0,\varepsilon)$, and $a_*(r)=a$.
1. Let $\ell\ne0$. Then $U$ and $J$ can be chosen such that for $a\in J$ there is a closed orbit in $U$ if and only if
   $\ell\,\alpha'(a_0)(a-a_0)<0$, and then there is only one. If $\ell<0$, it exists for the parameters $a$ for which $\xi(a)$ is unstable,
   and it is stable, as in {prf:ref}`thm-stability-of-planar-closed-orbits`(2). If $\ell>0$, it exists for the parameters $a$ for which
   $\xi(a)$ is asymptotically stable, and it is unstable, as in {prf:ref}`thm-stability-of-planar-closed-orbits`(3).
:::

:::{prf:proof}
*Step 1: coordinates.* By {prf:ref}`prop-persistence-of-equilibria` the function $\xi$ is of class $C^4$. So the matrix
$A(a)=D_xf(\xi(a),a)$ and the numbers $\alpha=\frac12\operatorname{tr}A$ and $\beta=(\det A-\alpha^2)^{1/2}$ are functions of class $C^3$
of $a$. Let $e'=\beta^{-1}(A-\alpha)e$. By the Cayley–Hamilton theorem $(A-\alpha)^2=-\beta^2$. So

$$
Ae=\alpha e+\beta e',\qquad Ae'=\alpha e'-\beta e .
$$

The vectors $e$ and $e'$ are linearly independent, because $A$ has no real eigenvalues. Let $P(a)$ be the matrix with the columns $e$ and
$e'$, and put $x=\xi(a)+P(a)u$. The equation for $u$ is $u'=g(u,a)=P(a)^{-1}f(\xi(a)+P(a)u,a)$. We have $g(0,a)=0$, and the map $D_ug$ is
of class $C^3$ near $(0,a_0)$. The matrix $D_ug(0,a)$ is $\alpha$ times the identity plus $\beta$ times the rotation $\rho$ by the angle
$\frac\pi2$.

Let $e_\theta=(\cos\theta,\sin\theta)$. For $u=re_\theta$ with $r\in\mathbb{R}$ we have

$$
g(re_\theta,a)=r\,h(r,\theta,a),\qquad h(r,\theta,a)=\int_0^1D_ug(\sigma re_\theta,a)e_\theta\,d\sigma ,
$$

and $h$ is of class $C^3$. So for $r\ne0$ the equation for $u$ is

$$
r'=r\langle h,e_\theta\rangle,\qquad\theta'=\langle h,\rho e_\theta\rangle .
$$

At $r=0$ we have $\langle h,e_\theta\rangle=\alpha(a)$ and $\langle h,\rho e_\theta\rangle=\beta(a)$. So there are $r_0,\eta>0$ such that
$\theta'\ge\frac\omega2$ for $|r|<r_0$ and $|a-a_0|<\eta$. There the orbits are the solutions of

$$
\frac{dr}{d\theta}=r\,S(r,\theta,a),\qquad S=\frac{\langle h,e_\theta\rangle}{\langle h,\rho e_\theta\rangle},
$$ (eq-hopf-polar)

where $S$ is of class $C^3$ and has the period $2\pi$ in $\theta$, and $S(0,\theta,a)=\alpha(a)/\beta(a)$.

*Step 2: the displacement.* Let $\theta\mapsto R(\theta;r,a)$ be the solution of {eq}`eq-hopf-polar` with the value $r$ at $\theta=0$.
Since $R(\theta;0,a)=0$, it is defined on $[0,2\pi]$ for small $|r|$ and $|a-a_0|$, and it is a function of class $C^3$ of $(\theta,r,a)$
({prf:ref}`thm-higher-derivatives-of-the-general-solution`). Let

$$
D(r,a)=R(2\pi;r,a)-r=r\,G(r,a),\qquad G(r,a)=\int_0^1D_r(\sigma r,a)\,d\sigma .
$$

The function $G$ is of class $C^2$. The derivative $y=\partial_rR(\theta;0,a)$ satisfies $y'=\frac{\alpha(a)}{\beta(a)}y$ and $y(0)=1$. So

$$
G(0,a)=D_r(0,a)=e^{2\pi\alpha(a)/\beta(a)}-1 .
$$

Hence $G(0,a_0)=0$ and $G_a(0,a_0)=2\pi\alpha'(a_0)/\omega\ne0$. By the implicit function theorem there are $\varepsilon\in(0,r_0)$,
$\eta'\in(0,\eta)$, and a function $a_*$ of class $C^2$ on $(-\varepsilon,\varepsilon)$ with $a_*(0)=a_0$ such that for $|r|<\varepsilon$
and $|a-a_0|<\eta'$ we have $G(r,a)=0$ if and only if $a=a_*(r)$.

*Step 3: closed orbits.* Let $0<r<\varepsilon$ and $a=a_*(r)$. Then $R(2\pi;r,a)=r$, and the orbit of the point $u=(r,0)$ is closed. This
is $\Gamma_r$. It shrinks to $x_0$ as $r\to0$, because $R(\theta;r,a_*(r))\to0$ uniformly in $\theta\in[0,2\pi]$. Its period is the
integral of $1/\theta'$ over $[0,2\pi]$, and it tends to $2\pi/\omega$.

Let $U$ and $J$ be so small that $|u|<\varepsilon$ for all $x\in U$ and $a\in J$, and $|a-a_0|<\eta'$ for $a\in J$. Consider a closed orbit
in $U$ for a parameter $a\in J$. It does not contain $\xi(a)$. Since $\theta'\ge\frac\omega2$ on it, it contains a point $u=(r,0)$ with
$0<r<\varepsilon$. The next points of the orbit on this half-line are given by the iterates of the map $s\mapsto s+D(s,a)$, which is
strictly increasing by the uniqueness of the solutions. If $D(r,a)>0$, then the iterates of $r$ increase strictly, and if $D(r,a)<0$, they
decrease strictly. Both are impossible on a closed orbit. So $D(r,a)=0$, hence $a=a_*(r)$, and the orbit is $\Gamma_r$. It meets the
half-line only in the point $(r,0)$, so that $r$ is unique. This proves (2).

*Step 4: the third derivative.* Let $a=a_0$, and let $W$ be the function in {prf:ref}`thm-stability-of-a-weak-focus`(1) for the equation
$u'=g(u,a_0)$. Since $S(0,\theta,a_0)=0$, equation {eq}`eq-hopf-polar` gives $R(\theta;r,a_0)=r+O(r^2)$. So on the piece of the orbit from
$(r,0)$ to $(r+D,0)$ with $D=D(r,a_0)$ we have $|u|=r+O(r^2)$, and the time that it takes is $\frac{2\pi}\omega+O(r)$. We integrate
$\dot W$ and obtain

$$
W(r+D,0)-W(r,0)=\frac{4\pi\ell}\omega\,r^4+o(r^4)\qquad(r\to0,\ r>0).
$$

Since $W(s,0)=s^2+O(s^3)$ is a polynomial in $s$ and $D=O(r^2)$, the left-hand side is $(2r+O(r^2))D$ by the mean value theorem. Hence

$$
D(r,a_0)=\frac{2\pi\ell}\omega\,r^3+o(r^3),\qquad G(r,a_0)=\frac{2\pi\ell}\omega\,r^2+o(r^2).
$$

So $G_r(0,a_0)=0$ and $G_{rr}(0,a_0)=4\pi\ell/\omega$. We differentiate $G(r,a_*(r))=0$ twice at $0$ and obtain

$$
a_*'(0)=-\frac{G_r}{G_a}=0,\qquad a_*''(0)=-\frac{G_{rr}}{G_a}=-\frac{2\ell}{\alpha'(a_0)} .
$$

This proves (1).

*Step 5: the case $\ell\ne0$.* Since $a_*'(0)=0$ and $a_*''(0)\ne0$, we can make $\varepsilon$ so small that $a_*$ is strictly monotone on
$[0,\varepsilon)$, and $a_*(r)-a_0$ has the sign of $-\ell\alpha'(a_0)$ for $r>0$. So for every $a$ near $a_0$ with
$\ell\alpha'(a_0)(a-a_0)<0$ there is exactly one $r\in(0,\varepsilon)$ with $a_*(r)=a$, and $r\to0$ as $a\to a_0$. By (1) the orbit
$\Gamma_r$ is contained in $U$ if $a$ is near $a_0$. Together with (2) this proves the claim on the number of the closed orbits. The
condition on $a$ says that $\alpha(a)$ has the sign of $-\ell$, and {prf:ref}`thm-stability-by-linearisation` gives the stability of
$\xi(a)$.

Let $a=a_*(r)$ with $r>0$. The derivative of the return map $s\mapsto s+D(s,a)$ at $s=r$ is

$$
1+D_r(r,a)=1+r\,G_r(r,a_*(r))=1+\frac{4\pi\ell}\omega\,r^2+o(r^2),
$$

since $G_r$ is of class $C^1$, $G_r(0,a_0)=0$, and $a_*(r)-a_0=o(r)$. This number is the $\mu$ of
{prf:ref}`thm-stability-of-planar-closed-orbits`(1) for $\Gamma_r$. So for small $r$ we have $\mu<1$ if $\ell<0$, and $\mu>1$ if $\ell>0$.
:::

The bifurcation is called *supercritical* if $\ell<0$, and *subcritical* if $\ell>0$. In the first case the system starts to oscillate with
a small amplitude when the equilibrium becomes unstable. The amplitude grows like the square root of the distance $|a-a_0|$, as at a
pitchfork.

:::{prf:example} Hopf bifurcations
:label: ex-hopf-bifurcation

1. Let $z'=(a+i)z+\ell|z|^2z$ in $\mathbb{C}$ with $\ell\in\mathbb{R}$, $\ell\ne0$. In polar coordinates this is $r'=ar+\ell r^3$,
   $\theta'=1$. If $a\ell<0$, then the circle with the radius $\sqrt{-a/\ell}$ about $0$ is the only closed orbit. If $a\ell\ge0$, then
   there is none.
1. The van der Pol equation $x''+(x^2-a)x'+x=0$ has a supercritical Hopf bifurcation at $a=0$. For small $a>0$ it has a stable closed orbit
   near $0$, and on it the largest value of $x$ is $2\sqrt a\,(1+o(1))$.
1. The equations

   $$
   x'=1-(b+1)x+x^2y,\qquad y'=bx-x^2y
   $$

   with $b>0$ describe a chemical reaction. The point $(1,b)$ is the only equilibrium. It is asymptotically stable for $b<2$ and unstable
   for $b>2$, and at $b=2$ there is a supercritical Hopf bifurcation. So for $b>2$ near $2$ the concentrations $x$ and $y$ oscillate.
:::

:::{prf:proof}
(1) Since $\theta'=1$, the closed orbits are the circles whose radius $r>0$ satisfies $ar+\ell r^3=0$.

(2) With $y=-x'$ the equation is $x'=-y$, $y'=x+ay-x^2y$. The linear part at $0$ has the trace $a$ and the determinant $1$. So
$\alpha(a)=\frac a2$ and $\omega=1$. For $a=0$ the system has the form {eq}`eq-weak-focus` with $p=0$ and $q=-x^2y$. So $16\ell=q_{xxy}=-2$
and $\ell=-\frac18$. By {prf:ref}`thm-hopf-bifurcation` with $e=(1,0)$ we have $a_*(r)=\frac14r^2+o(r^2)$. The point $(r,0)$ of the orbit
has $x'=0$, and the orbit meets the line $y=0$ only there and in one point with $x<0$, because $\theta$ is monotone. So $r$ is the largest
value of $x$.

(3) At an equilibrium the sum of the equations gives $x=1$, and then $y=b$. The linear part at $(1,b)$ is the matrix

$$
\begin{pmatrix}b-1&1\\-b&-1\end{pmatrix}
$$

with the trace $b-2$ and the determinant $1$. So $\alpha(b)=\frac{b-2}2$ and $\omega=1$. This gives the stability of the equilibrium. Let
$b=2$, $x=1+u_1+u_2$, and $y=2-2u_2$. These are the coordinates with $e=(1,0)$ and $e'=(1,-2)$. A computation gives

$$
u_1'=-u_2+p,\qquad u_2'=u_1+p,\qquad p=u_1^2-u_2^2-u_2(u_1+u_2)^2 .
$$

In the formula of {prf:ref}`lem-formula-for-the-first-lyapunov-coefficient` we have $q=p$, the second derivatives $p_{xx}=2$, $p_{yy}=-2$,
$p_{xy}=0$, and the third derivatives $p_{xxx}=0$, $p_{xyy}=-4$, $p_{xxy}=-2$, $p_{yyy}=-6$. So $16\ell=-12+(-4+4)=-12$, and
$\ell=-\frac34<0$.
:::

In (3) the theorem gives $b=2+\frac32r^2+o(r^2)$. The orbit is approximately the circle with the radius $r$ in the coordinates $u_1$,
$u_2$, and $x-1=u_1+u_2$. For $b=2.02$ we have $r\approx0.115$ and $\sqrt2\,r\approx0.16$. So in this first approximation $x$ oscillates
between $0.84$ and $1.16$.

% history

In his memoir of 1892, cited here in the French translation, Lyapunov treats an equilibrium at which two eigenvalues are purely imaginary
and all others have negative real parts. He reduces the question of stability to the sign of a constant, and he computes it with a
polynomial like $W$ in {prf:ref}`thm-stability-of-a-weak-focus` (Sections 37 and 40 of {cite}`Liapounoff1907`). If there is no such
constant, then the analytic system has a family of periodic solutions near the equilibrium.

Hopf considered in 1942 analytic systems of $n$ equations with a pair of eigenvalues that crosses the imaginary axis. He proved that there
is a family of small periodic solutions. If the equilibrium is stable before the crossing, then they are in general stable if they exist
after it, and unstable if they exist before it (Sections 1 and 5 of {cite}`Hopf1942`). He writes that he has not met the problem with this
hypothesis in the literature, but that the methods had been developed by Poincaré. The paper is cited here in the translation by Howard and
Kopell, which is Section 5 of the book of Marsden and McCracken. In his introduction Hopf also describes, without proof, the case in which
one real eigenvalue passes through $0$ with a nonzero speed. Then other equilibria branch off. In general they exist on both sides of the
critical value of the parameter and exchange their stability with the given equilibrium, as in {prf:ref}`thm-transcritical-bifurcation`. If
a certain coefficient is $0$ and the next one is not, they exist on one side only, two for every parameter, and both are stable or both are
unstable, as in {prf:ref}`thm-pitchfork-bifurcation` (pp. 168–169 of the translation of {cite}`Hopf1942`).

Marsden and McCracken call the theorem in the plane essentially due to Andronov (1930) and Hopf, and say that it was suggested in the work
of Poincaré (p. 65 of {cite}`MarsdenMcCracken1976`). Their proof, which follows Ruelle and Takens, applies the implicit function theorem to
the displacement along a half-line, as the proof above does. They reduce the case of $n$ equations to the plane by means of a centre
manifold, which is an invariant surface (Theorem 3.15, pp. 81–82 of {cite}`MarsdenMcCracken1976`). They compute the third derivative of the
displacement with integrals, and obtain the formula in {prf:ref}`lem-formula-for-the-first-lyapunov-coefficient` (Section 4 of
{cite}`MarsdenMcCracken1976`). The proof above takes it from the polynomial $W$.

Ambrosetti and Arcoya write that the method of {prf:ref}`thm-lyapunov-schmidt-reduction` goes back to Lyapunov and Schmidt. They explain it
for the equation $Lu+H(u)=\lambda u$ in a Hilbert space (Section 3.3 of {cite}`AmbrosettiArcoya2011`), and they prove with it that a simple
eigenvalue of a compact operator $L$ gives a bifurcation (Theorem 6.1.2 of {cite}`AmbrosettiArcoya2011`). The proofs above are theirs, with
changes for a more general equation.

For equations in one variable, Hirsch, Smale, and Devaney prove that the number of the equilibria changes from two to zero at a fold, and
they treat the pitchfork and the Hopf bifurcation in examples (Section 8.5 of {cite}`HirschSmaleDevaney2004`). Khalil describes the same
bifurcations by their normal forms and explains which of them are dangerous in applications (Section 2.7 of {cite}`Khalil2002`). The
lecture notes of Berglund contain the stability of the two equilibria at a fold, the general conditions for the transcritical and the
pitchfork bifurcation, and a proof of the Hopf bifurcation in the plane by means of a normal form (Sections 3.2.1 and 3.2.2 of
{cite}`Berglund2001`).

% formalisation-note

The implicit function theorem is in Mathlib, in the file `Analysis/Calculus/ImplicitContDiff.lean`. The other linked results are formalised
in Tau Ceti by the Tau Ceti contributors. The fold and the pitchfork of a function of two real variables are in the file
`Analysis/Calculus/Bifurcation.lean`, and the corresponding results for maps between vector spaces are in the files `Fold.lean` and
`Pitchfork.lean` of the folder `Analysis/Calculus/Bifurcation`. The reduction to a smaller equation is also in
`Analysis/Calculus/LyapunovSchmidt.lean`. They describe zeros of maps, and not solutions of differential equations. Formal versions of the
transcritical bifurcation, of the theorem on simple eigenvalues without symmetry, of the first Lyapunov coefficient, and of the Hopf
bifurcation were not found.
