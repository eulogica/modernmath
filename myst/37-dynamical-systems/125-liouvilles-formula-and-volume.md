(sec-liouvilles-formula-and-volume)=
# Liouville's formula and the transport of volume

The flow of a continuously differentiable Lipschitz vector field on a finite-dimensional space changes volumes at a rate that is given by
the divergence of the field, and it preserves the volume of every Borel set if and only if the divergence is zero. For example, the
equations $x'=y$, $y'=-\sin x-cy$ of a pendulum with the friction $c\geq0$ belong to a field with the divergence $-c$. So in the time $t$
the area of a Borel set in the plane of the pairs $(x,y)$ is multiplied by $e^{-ct}$, and it is preserved if $c=0$.

This page contains the divergence ({prf:ref}`def-divergence-of-a-vector-field`), a formula for the derivative of a determinant
({prf:ref}`lem-derivative-of-the-determinant`), and Liouville's formula for the determinant of the derivative of the evolution family of a
time-dependent field ({prf:ref}`thm-liouville-formula`). It gives the volume of the image of a Borel set and the characterisation of the
continuously differentiable Lipschitz fields that preserve the volume ({prf:ref}`thm-volume-under-evolution-maps`), the transport of
measures with a density ({prf:ref}`thm-transport-of-densities`), and the weak form of the transport equation, which needs no derivative of
the field ({prf:ref}`thm-weak-transport-equation`). {prf:ref}`ex-volume-of-flows` contains linear fields, Hamiltonian fields, and the
pendulum with friction.

**Conventions.** Throughout, $E$ is a real normed space of finite dimension $n\geq0$, with a Haar measure $\mu$
({prf:ref}`def-haar-measure`). If $n=0$, then $E$ has one point, whose measure is positive and finite, and the determinant of the only
endomorphism is $1$ and its trace is $0$. The set $J\subseteq\mathbb{R}$ is an interval with more than one point, a field over $J$ is a
time-dependent Lipschitz vector field $v\colon J\times E\to E$ as in {prf:ref}`def-time-dependent-lipschitz-field`, and $X(t,s)$ is its
evolution family. We write $v_t(x)=v(t,x)$. The class $C^{0,1}$ is that of {prf:ref}`def-class-c0k`. So a field of this class is continuous,
and it has a derivative $D_xv$ in the space variable that is continuous on $J\times E$. The determinant and the trace of an endomorphism of
$E$ are those of its matrix in any basis ({prf:ref}`def-determinant-endomorphism` and {prf:ref}`def-matrix-trace`).

(sec-lv-determinant)=
## The determinant of the derivative

:::{prf:definition} Divergence
:label: def-divergence-of-a-vector-field

Let $W\subseteq E$ be an open set, and let $w\colon W\to E$ be differentiable at $x\in W$. The *divergence* of $w$ at $x$ is the trace

$$
\operatorname{div}w(x)=\operatorname{tr}Dw(x) .
$$
:::

If $w_1,\dots,w_n$ are the components of $w$ in a basis of $E$ and $x_1,\dots,x_n$ are the coordinates, then
$\operatorname{div}w=\sum_{i=1}^n\frac{\partial w_i}{\partial x_i}$. The sum does not depend on the basis, because the trace does not
({prf:ref}`prop-trace-of-a-product`).

The divergence enters through the derivative of the determinant along a solution of a linear equation.

:::{prf:lemma} Derivative of the determinant
:label: lem-derivative-of-the-determinant

Let $I\subseteq\mathbb{R}$ be an interval with more than one point, let $t\in I$, and let $U$ be a map from $I$ to the space of the
endomorphisms of $E$ that is differentiable at $t$ with $U'(t)=AU(t)$ for an endomorphism $A$. Then $\det U$ is differentiable at $t$, and

$$
(\det U)'(t)=\operatorname{tr}(A)\,\det U(t) .
$$
:::

:::{prf:proof}
For $n=0$ both sides are $0$. Let $n\geq1$, let $e_1,\dots,e_n$ be a basis of $E$, and let $\omega$ be the alternating form in $n$ variables
with $\omega(e_1,\dots,e_n)=1$ ({prf:ref}`thm-determinant-alternating-form`(3)). It is bounded, because $E$ has finite dimension
({prf:ref}`prop-multilinear-examples`(4)). For $x_1,\dots,x_n\in E$ let

$$
\eta(x_1,\dots,x_n)=\sum_{i=1}^n\omega(x_1,\dots,x_{i-1},Ax_i,x_{i+1},\dots,x_n) .
$$

This form is multilinear. It is alternating. For if $x_j=x_k$ with $j<k$, then the terms with $i\neq j,k$ vanish, and the terms with $i=j$
and $i=k$ differ by the exchange of two arguments of $\omega$, so that their sum is $0$. By {prf:ref}`thm-determinant-alternating-form`(3)
we have $\eta=\eta(e_1,\dots,e_n)\,\omega$. If $(a_{ij})$ is the matrix of $A$, then the $i$th term of $\eta(e_1,\dots,e_n)$ is
$\omega(\dots,\sum_ja_{ji}e_j,\dots)=a_{ii}$. So $\eta=\operatorname{tr}(A)\,\omega$.

By {prf:ref}`prop-determinant-endomorphism`(2) we have $\det U(r)=\omega(U(r)e_1,\dots,U(r)e_n)$ for $r\in I$. By
{prf:ref}`thm-derivative-multilinear-map` and the chain rule for curves the derivative at $t$ is

$$
\sum_{i=1}^n\omega(U(t)e_1,\dots,AU(t)e_i,\dots,U(t)e_n)=\eta(U(t)e_1,\dots,U(t)e_n)=\operatorname{tr}(A)\det U(t) .
$$
:::

For linear equations the next theorem is {prf:ref}`thm-liouville-formula-linear`. For equations on an open subset of
$\mathbb{R}\times\mathbb{R}^n$, whose solutions need not exist for all times, the two theorems of this page are in
{prf:ref}`thm-liouville-formula-flow`.

:::{prf:theorem} Liouville's formula
:label: thm-liouville-formula

Let $v$ be a field over $J$ of class $C^{0,1}$ with the evolution family $X$. For all $s,t\in J$ and $x\in E$ we have

$$
\det D(X(t,s))(x)=\exp\int_s^t\operatorname{div}v_\tau(X(\tau,s)x)\,d\tau .
$$
:::

:::{prf:proof}
By {prf:ref}`thm-variational-equation`(2) the curve $U(t)=D(X(t,s))(x)$ satisfies $U'(t)=D_xv(t,X(t,s)x)U(t)$ and $U(s)=\mathrm{id}_E$. Let
$a(t)=\operatorname{div}v_t(X(t,s)x)$, which is a continuous function. By {prf:ref}`lem-derivative-of-the-determinant`,
$(\det U)'(t)=a(t)\det U(t)$. So the function $t\mapsto\det U(t)\,\exp\bigl(-\int_s^ta(\tau)\,d\tau\bigr)$ has the derivative $0$ on $J$. It
has the value $1$ at $s$, so it is equal to $1$.
:::

In particular the determinant is positive, so the maps $X(t,s)$ preserve the orientation. For the linear field $v(t,x)=A(t)x$ with
continuous $A$ and the propagator $U$ the formula is $\det U(t,s)=\exp\int_s^t\operatorname{tr}A(\tau)\,d\tau$.

(sec-lv-volume)=
## Volumes and densities

:::{prf:theorem} Volume under the evolution family
:label: thm-volume-under-evolution-maps

Let $v$ be a field over $J$ of class $C^{0,1}$ with the evolution family $X$.

1. For all $s,t\in J$ and every Borel set $B\subseteq E$ we have

   $$
   \mu(X(t,s)(B))=\int_B\exp\Bigl(\int_s^t\operatorname{div}v_\tau(X(\tau,s)x)\,d\tau\Bigr)\,d\mu(x) .
   $$

1. All maps $X(t,s)$ with $s,t\in J$ preserve the measure $\mu$ if and only if $\operatorname{div}v_t(x)=0$ for all $t\in J$ and $x\in E$.
:::

:::{prf:proof}
For $n=0$ all $X(t,s)$ are the identity and all divergences are $0$. Let $n\geq1$.

(1) The map $X(t,s)$ is bijective and of class $C^1$ ({prf:ref}`thm-variational-equation`(1)), and the determinant of its derivative is
positive and given by {prf:ref}`thm-liouville-formula`. So (1) is {prf:ref}`cor-change-of-variables-for-diffeomorphisms`.

(2) If the divergences are $0$, then $\mu(X(t,s)(B))=\mu(B)$ for all Borel sets $B$ by (1). The inverse of $X(t,s)$ is $X(s,t)$, so
$\mu(X(t,s)^{-1}(B))=\mu(B)$. Conversely, let all $X(t,s)$ preserve $\mu$. Let $s,t\in J$, and let $g(x)>0$ be the integrand in (1), a
continuous function of $x$. Then $\int_Bg\,d\mu=\mu(B)$ for every ball $B$. If $g(x)\neq1$ for some $x$, there are a number $c$ and a ball
$B$ with the centre $x$ such that $g\geq c>1$ on $B$ or $g\leq c<1$ on $B$. Since $\mu(B)$ is positive and finite, this contradicts
$\int_Bg\,d\mu=\mu(B)$. So $g=1$, that is, $\int_s^t\operatorname{div}v_\tau(X(\tau,s)x)\,d\tau=0$ for all $s,t\in J$ and $x\in E$. The
derivative with respect to $t$ at $t=s$ is $\operatorname{div}v_s(x)=0$.
:::

A mass that is distributed with a density is carried along by the maps $X(t,s)$. Its density changes in the inverse ratio to the volume.

:::{prf:theorem} Transport of densities
:label: thm-transport-of-densities

Let $v$ be a field over $J$ of class $C^{0,1}$ with the evolution family $X$. Let $s\in J$, let $\rho_s\colon E\to[0,\infty]$ be measurable,
and for $t\in J$ and $y\in E$ let

$$
\rho_t(y)=\rho_s(X(s,t)y)\,\exp\Bigl(-\int_s^t\operatorname{div}v_\tau(X(\tau,t)y)\,d\tau\Bigr) .
$$

Then the image of the measure $\rho_s\mu$ under $X(t,s)$ is the measure $\rho_t\mu$, for every $t\in J$. If $x\in E$ and
$0<\rho_s(x)<\infty$, then

$$
\frac{d}{dt}\log\rho_t(X(t,s)x)=-\operatorname{div}v_t(X(t,s)x)\qquad\text{for all }t\in J .
$$
:::

:::{prf:proof}
Let $C\subseteq E$ be a Borel set. The inverse image of $C$ under $X(t,s)$ is $X(s,t)(C)$. If $n\geq1$, the change of variables with the map
$X(s,t)$ ({prf:ref}`cor-change-of-variables-for-diffeomorphisms`) gives

$$
\int_{X(s,t)(C)}\rho_s\,d\mu=\int_C\det D(X(s,t))(y)\,\rho_s(X(s,t)y)\,d\mu(y)=\int_C\rho_t\,d\mu,
$$

because $\det D(X(s,t))(y)=\exp\int_t^s\operatorname{div}v_\tau(X(\tau,t)y)\,d\tau$ by {prf:ref}`thm-liouville-formula`. For $n=0$ we have
$\rho_t=\rho_s$, and the assertion is clear. For $y=X(t,s)x$ we have $X(s,t)y=x$ and $X(\tau,t)y=X(\tau,s)x$, so

$$
\log\rho_t(X(t,s)x)=\log\rho_s(x)-\int_s^t\operatorname{div}v_\tau(X(\tau,s)x)\,d\tau .
$$

The derivative follows from {prf:ref}`thm-first-fundamental-theorem-of-calculus`(2).
:::

If the divergence is $0$, then $\rho_t=\rho_s\circ X(s,t)$. If $\rho_t(y)$ is a positive function that is continuously differentiable in $t$
and $y$, the last equation of the theorem says that $\partial_t\rho_t+\operatorname{div}(\rho_tv_t)=0$. This is the *continuity equation*.
If it is multiplied by a function $\psi$ with compact support and integrated by parts, an equation results in which neither the field nor
the density is differentiated. The next theorem says that this equation holds for every Lipschitz field, for measures without a density, and
for functions that are carried along with them.

:::{prf:theorem} Weak transport equation
:label: thm-weak-transport-equation

Let $v$ be a time-dependent Lipschitz vector field on $E$ over $[a,b]$, where $a<b$, with the evolution family $X$. Let $\nu_a$ be a locally
finite measure on the Borel sets of $E$, and let $\nu_t$ be its image under $X(t,a)$. Let $F$ be a real Banach space, let
$\omega_a\colon E\to F$ be Bochner integrable for $\nu_a$ on every compact set, and let $\omega_t=\omega_a\circ X(a,t)$. Let
$\psi\colon[a,b]\times E\to\mathbb{R}$ be a continuous function with compact support and with $\psi(b,x)=0$ for all $x\in E$, whose partial
derivatives $\partial_t\psi$ and $D_x\psi$ exist and are continuous on $[a,b]\times E$. Then

$$
\int_a^b\int_E\bigl(\partial_t\psi(t,x)+D_x\psi(t,x)\,v(t,x)\bigr)\,\omega_t(x)\,d\nu_t(x)\,dt=-\int_E\psi(a,x)\,\omega_a(x)\,d\nu_a(x) .
$$
:::

:::{prf:proof}
Let $g(t,x)=\partial_t\psi(t,x)+D_x\psi(t,x)v(t,x)$, a continuous function whose support is contained in the support $S$ of $\psi$. Since
$S$ is compact, $g$ is bounded. For $x\in E$ let $c(t)=\psi(t,X(t,a)x)$. We show that $c'(t)=g(t,X(t,a)x)$. Let $z(t)=X(t,a)x$. For
$t,t+h\in[a,b]$ with $h\neq0$ we have

$$
c(t+h)-c(t)=\bigl(\psi(t+h,z(t+h))-\psi(t+h,z(t))\bigr)+\bigl(\psi(t+h,z(t))-\psi(t,z(t))\bigr) .
$$

The second difference divided by $h$ tends to $\partial_t\psi(t,z(t))$. By {prf:ref}`thm-mean-value-inequality-normed`(3) the first
difference differs from $D_x\psi(t,z(t))(z(t+h)-z(t))$ by at most $\|z(t+h)-z(t)\|$ times the maximum of
$\|D_x\psi(t+h,y)-D_x\psi(t,z(t))\|$ over the points $y$ of the segment from $z(t)$ to $z(t+h)$. This maximum tends to $0$ as $h\to0$, and
$\frac1h(z(t+h)-z(t))\to v(t,z(t))$. So the formula for $c'$ holds. Since $c(b)=0$, {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1)
gives

$$
\int_a^bg(t,X(t,a)x)\,dt=-\psi(a,x)\qquad\text{for all }x\in E .
$$ (eq-transport-along-curves)

The set $C$ of the points $X(a,t)y$ with $(t,y)\in S$ is compact, because $(t,y)\mapsto X(a,t)y$ is continuous
({prf:ref}`thm-evolution-maps-bi-lipschitz`(2)). If $x\notin C$, then $g(t,X(t,a)x)=0$ for all $t\in[a,b]$, and $\psi(a,x)=0$. So the
function $(t,x)\mapsto g(t,X(t,a)x)\,\omega_a(x)$ on $[a,b]\times E$ vanishes for $x\notin C$, its norm is at most
$\max|g|\cdot\|\omega_a(x)\|$, and it is strongly measurable. Since $\omega_a$ is integrable on $C$, the function is Bochner integrable for
the product of the Lebesgue measure on $[a,b]$ and the restriction of $\nu_a$ to $C$, which is finite. We have
$\omega_t(X(t,a)x)=\omega_a(x)$, and $\nu_t$ is an image measure. So {prf:ref}`prop-integrable-for-derived-measures`(1), applied to the norm
of the integrand and to its composites with the continuous linear functionals on $F$, gives

$$
\int_Eg(t,y)\,\omega_t(y)\,d\nu_t(y)=\int_Eg(t,X(t,a)x)\,\omega_a(x)\,d\nu_a(x)\qquad\text{for }t\in[a,b] .
$$

We integrate over $t$, exchange the integrals by {prf:ref}`thm-bochner-fubini`, and insert {eq}`eq-transport-along-curves`.
:::

For $F=\mathbb{R}$ and $\omega_a=1$ this is an equation for the measures $\nu_t$ alone. If the field is of class $C^{0,1}$ with divergence
$0$, then one may take $\nu_a=\mu$. Then $\nu_t=\mu$ for all $t$ by {prf:ref}`thm-volume-under-evolution-maps`(2), and the theorem is an
equation for the functions $\omega_t$, which are the initial function $\omega_a$ carried along by the field.

:::{prf:example} Linear fields, Hamiltonian fields, and friction
:label: ex-volume-of-flows

1. Let $A$ be an endomorphism of $E$. The flow of $v(x)=Ax$ is $\varphi_t(x)=\exp(tA)x$ ({prf:ref}`ex-flows-of-lipschitz-fields`(1)), and
   the divergence is $\operatorname{tr}A$. So $\det\exp(tA)=e^{t\operatorname{tr}A}$ by {prf:ref}`thm-liouville-formula`, and
   $\mu(\exp(tA)(B))=e^{t\operatorname{tr}A}\mu(B)$ for every Borel set $B$.
1. Let $H\colon\mathbb{R}^m\times\mathbb{R}^m\to\mathbb{R}$ be a function of the variables $(q,p)$ of class $C^2$ with bounded second
   derivatives. The *Hamiltonian field* of $H$ is $v=(\frac{\partial H}{\partial p},-\frac{\partial H}{\partial q})$. It is of class $C^1$
   and Lipschitz, because its derivative is bounded, and by the symmetry of the second derivatives
   ({prf:ref}`thm-symmetric-second-derivative`(2))

   $$
   \operatorname{div}v=\sum_{i=1}^m\Bigl(\frac{\partial^2H}{\partial q_i\,\partial p_i}-\frac{\partial^2H}{\partial p_i\,\partial q_i}\Bigr)=0 .
   $$

   So its flow preserves the Lebesgue measure. The function $H$ is constant on the orbits by {prf:ref}`prop-derivative-along-orbits`,
   because $DH(x)v(x)=0$.
1. Let $c\geq0$, and let $v(x,y)=(y,-\sin x-cy)$ on $\mathbb{R}^2$. This field is of class $C^\infty$ and Lipschitz, and
   $\operatorname{div}v=-c$. So its flow multiplies the area of every Borel set by $e^{-ct}$. For $c=0$ it is the Hamiltonian field of
   $H(x,y)=\frac12y^2-\cos x$.
:::

% history

Liouville considered in 1838 a system of $n$ differential equations $\frac{dx_i}{dt}=P_i(t,x_1,\dots,x_n)$ and the determinant $u$ of the
derivatives of the solutions with respect to $n$ arbitrary constants. The note proves that $\frac{du}{dt}=u\sum_i\frac{dP_i}{dx_i}$, so that
$u$ is the exponential of the integral of the sum from $0$ to $t$ if the constants are the values of the solutions for $t=0$, and $u=1$ if
moreover the sum is $0$ (pp. 347–349 of {cite}`Liouville1838`). This is the formula of {prf:ref}`thm-liouville-formula` for $s=0$. The
conditions on the functions $P_i$ are not stated. In 1899 Poincaré used the derivative of the same determinant for a field $X$ in $n$
variables that does not depend on the time. If a function $M$ satisfies $\sum_i\frac{d(MX_i)}{dx_i}=0$, then the integral of $M$ over a
region does not change when the region moves with the field (no. 254, pp. 41–42 of {cite}`Poincare1899`). For a positive function $M$ this
is the case of {prf:ref}`thm-transport-of-densities` in which the density does not depend on the time.

Arnold and Avez show that the flow of a smooth Hamiltonian field on $\mathbb{R}^{2n}$ preserves the volume, because the divergence of the
field is zero, and call this statement Liouville's theorem (1.8 to 1.10, pp. 3–4 of {cite}`ArnoldAvez1968`). Lee proves for an oriented
Riemannian manifold that the flow of a smooth vector field preserves the volume of every compact regular domain on which it is defined if
and only if the divergence of the field is zero (Proposition 16.33, pp. 424–425 of {cite}`Lee2013`).

For fields that are not Lipschitz, transport equations are used to define a flow. The report of a talk of February 1989 on joint work of
DiPerna and Lions states such a result for a bounded regular domain and a field that is tangent to the boundary, has integrable first weak
derivatives, and has a bounded divergence. There is exactly one flow, defined for almost every starting point, for which the image of the
volume under every time map is at most a multiple of the volume. The proofs rest on the study of the transport equations (pp. XIV-1 and
XIV-2, Théorème 1 of {cite}`DiPernaLions1989Seminar`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors) and to Mathlib. The derivative of the determinant
along a curve of matrices is in `TauCeti/Analysis/Calculus/Deriv/Matrix.lean`, and the formula for the determinant of a propagator is in
`TauCeti/Analysis/ODE/Propagator/Liouville.lean`. For the evolution family, volumes, and densities it is in
`TauCeti/Dynamics/Flow/Volume.lean`, where the measures are Haar measures on finite-dimensional spaces. The weak transport equation is in
`Transport.lean` in the same directory, for an integrable function $\omega_a$: first before the change of variables, and then for maps that
preserve the measure. The formula for the volume of the image of a set under an injective differentiable map is in
`Mathlib/MeasureTheory/Function/Jacobian.lean` (by Sébastien Gouëzel). {prf:ref}`thm-volume-under-evolution-maps`(1), which follows from it
and from Liouville's formula, and the theorem that only fields with the divergence zero preserve the volume, are not stated in these files.
