(sec-lie-brackets-and-commuting-flows)=
# Lie brackets and commuting flows

The flows of two vector fields commute if and only if the Lie bracket of the fields is zero, for Lipschitz fields on a Banach space, one of
them continuously differentiable and the other differentiable, and for complete smooth fields on a manifold. For example, the rotations of
the plane about the origin and the dilations $x\mapsto e^tx$ commute, and the bracket of their generators $(-y,x)$ and $(x,y)$ is zero. A
translation by a vector other than $0$ does not commute with a rotation by an angle that is not a multiple of $2\pi$, and the bracket of the
generators $(-y,x)$ and $(1,0)$ is the constant field $(0,-1)$.

This page contains the Lie bracket of differentiable fields on a Banach space ({prf:ref}`def-lie-bracket-of-differentiable-fields`); the
pullback of a field along a flow, whose derivative is the pullback of the bracket ({prf:ref}`prop-pullback-along-a-flow`); the fields that
are preserved by the flow of another field ({prf:ref}`prop-fields-preserved-by-a-flow`); the commutation of two flows for given times and a
given starting point ({prf:ref}`thm-local-commutation-of-flows`), near a point ({prf:ref}`cor-commutation-near-a-point`), and everywhere
({prf:ref}`thm-commuting-flows`); and the flow of the sum of two fields whose flows commute ({prf:ref}`cor-sum-of-commuting-fields`).
{prf:ref}`thm-commuting-flows-on-manifolds` is the corresponding theorem for complete vector fields on manifolds.
{prf:ref}`ex-commuting-flows` contains linear fields, rotations, and translations.

**Conventions.** Throughout, $E$ is a real Banach space. A vector field on $E$ is a map $E\to E$, and the flow of a Lipschitz field is that
of {prf:ref}`thm-flow-of-a-lipschitz-field`. Derivatives and the class $C^1$ are those of {prf:ref}`def-differentiability-normed-spaces`. If
$v$ is a Lipschitz field of class $C^1$ with the flow $\varphi$, then the maps $\varphi_t$ are of class $C^1$, and $D\varphi_t(x)$ is
invertible for all $t\in\mathbb{R}$ and $x\in E$ ({prf:ref}`thm-derivative-of-a-flow`). That $\sigma$ lies between two real numbers includes
the two numbers.

(sec-lb-pullback)=
## The bracket and the pullback along a flow

:::{prf:definition} Lie bracket of differentiable fields
:label: def-lie-bracket-of-differentiable-fields

Let $W\subseteq E$ be open, and let $v,w\colon W\to E$ be differentiable at $x\in W$. The *Lie bracket* of $v$ and $w$ at $x$ is

$$
[v,w](x)=Dw(x)\,v(x)-Dv(x)\,w(x) .
$$
:::

The bracket is bilinear in $v$ and $w$ over $\mathbb{R}$, and $[w,v](x)=-[v,w](x)$. For smooth fields on an open subset of a
finite-dimensional space it is the bracket that is defined on [](#sec-vector-fields-integral-curves) by derivations of the smooth functions
({prf:ref}`def-lie-bracket-vector-fields`), by {prf:ref}`prop-lie-bracket-vector-fields`(2). The opposite sign is also in use.

:::{prf:proposition} Pullback along a flow
:label: prop-pullback-along-a-flow

Let $v$ be a Lipschitz vector field of class $C^1$ on $E$ with the flow $\varphi$. For $t\in\mathbb{R}$ and a map $w\colon E\to E$ let
$\varphi_t^*w$ be the vector field

$$
(\varphi_t^*w)(x)=D\varphi_t(x)^{-1}\,w(\varphi_t(x)) ,
$$

the *pullback* of $w$ along $\varphi_t$. Let $x\in E$ and $t\in\mathbb{R}$, and let $w$ be differentiable at $\varphi_t(x)$. Then
$s\mapsto(\varphi_s^*w)(x)$ is differentiable at $t$, and

$$
\frac{d}{ds}\Big|_{s=t}(\varphi_s^*w)(x)=(\varphi_t^*[v,w])(x)=D\varphi_t(x)^{-1}\,[v,w](\varphi_t(x)) .
$$
:::

:::{prf:proof}
Let $U(s)=D\varphi_s(x)$ and $z(s)=\varphi_s(x)$. By {prf:ref}`thm-derivative-of-a-flow`(2), $U'(s)=Dv(z(s))U(s)$. By
{prf:ref}`prop-inversion-differentiable` and the chain rule, $s\mapsto U(s)^{-1}$ has the derivative
$-U(s)^{-1}U'(s)U(s)^{-1}=-U(s)^{-1}Dv(z(s))$. The curve $w\circ z$ has at $t$ the derivative $Dw(z(t))v(z(t))$. By the product rule
({prf:ref}`cor-product-rule`) the derivative of $s\mapsto U(s)^{-1}w(z(s))$ at $t$ is

$$
U(t)^{-1}\bigl(Dw(z(t))\,v(z(t))-Dv(z(t))\,w(z(t))\bigr)=U(t)^{-1}\,[v,w](z(t)) .
$$
:::

For $t=0$ the derivative is $[v,w](x)$. So the bracket is the velocity with which $w$ changes, if it is carried back along the flow of $v$.
It is also called the Lie derivative of $w$ along $v$. If it is zero, then $w$ does not change.

:::{prf:proposition} Fields preserved by a flow
:label: prop-fields-preserved-by-a-flow

Let $v$ be a Lipschitz vector field of class $C^1$ on $E$ with the flow $\varphi$, and let $w\colon E\to E$ be a map.

1. Let $x\in E$ and $t\in\mathbb{R}$. Suppose that for every $\sigma$ between $0$ and $t$ the field $w$ is differentiable at
   $\varphi_\sigma(x)$ and $[v,w](\varphi_\sigma(x))=0$. Then $D\varphi_t(x)w(x)=w(\varphi_t(x))$.
1. Let $w$ be differentiable on $E$. Then $[v,w]=0$ on $E$ if and only if $\varphi_t^*w=w$ for all $t\in\mathbb{R}$, that is,
   $D\varphi_t(x)w(x)=w(\varphi_t(x))$ for all $t\in\mathbb{R}$ and $x\in E$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-pullback-along-a-flow` the curve $\sigma\mapsto(\varphi_\sigma^*w)(x)$ has the derivative $0$ at all points between
$0$ and $t$. So it is constant there, by the mean value inequality ({prf:ref}`thm-mean-value-inequality`), and
$D\varphi_t(x)^{-1}w(\varphi_t(x))=w(x)$.

(2) If $[v,w]=0$, then (1) applies to all $x$ and $t$. Conversely, if $\varphi_t^*w=w$ for all $t$, then the derivative in
{prf:ref}`prop-pullback-along-a-flow` is $0$ for $t=0$, and it is $[v,w](x)$.
:::

(sec-lb-commuting-flows)=
## Commuting flows on Banach spaces

If the flow of $v$ preserves the field $w$, it takes integral curves of $w$ to integral curves of $w$, and so it commutes with the flow of
$w$. For given times and a given starting point the bracket has to be zero only on the set of the points through which one passes.

:::{prf:theorem} Commutation for given times
:label: thm-local-commutation-of-flows

Let $v$ and $w$ be Lipschitz vector fields on $E$ with the flows $\varphi$ and $\psi$, let $v$ be of class $C^1$, and let $s,t\in\mathbb{R}$
and $x\in E$. Suppose that at every point $\varphi_\sigma(\psi_\tau(x))$ with $\sigma$ between $0$ and $s$ and $\tau$ between $0$ and $t$
the field $w$ is differentiable and $[v,w]$ is zero. Then

$$
\varphi_s(\psi_t(x))=\psi_t(\varphi_s(x)) .
$$
:::

:::{prf:proof}
Let $\beta(\tau)=\varphi_s(\psi_\tau(x))$ for $\tau$ between $0$ and $t$. By the chain rule and
{prf:ref}`prop-fields-preserved-by-a-flow`(1) for the point $\psi_\tau(x)$,

$$
\beta'(\tau)=D\varphi_s(\psi_\tau(x))\,w(\psi_\tau(x))=w(\varphi_s(\psi_\tau(x)))=w(\beta(\tau)) .
$$

So $\beta$ is an integral curve of $w$ with the value $\varphi_s(x)$ at $0$. By {prf:ref}`thm-integral-curves-of-time-dependent-fields` we
have $\beta(\tau)=\psi_\tau(\varphi_s(x))$, and $\tau=t$ gives the assertion.
:::

:::{prf:corollary} Commutation near a point
:label: cor-commutation-near-a-point

Let $v$ and $w$ be Lipschitz vector fields on $E$ with the flows $\varphi$ and $\psi$, let $v$ be of class $C^1$, and let $a\in E$. Suppose
that $w$ is differentiable on a neighbourhood of $a$, and that $[v,w]$ is zero on this neighbourhood. Then there is $\delta>0$ such that
$\varphi_s(\psi_t(x))=\psi_t(\varphi_s(x))$ for all $s,t\in(-\delta,\delta)$ and all $x\in E$ with $\|x-a\|<\delta$.
:::

:::{prf:proof}
The map $(\sigma,\tau,x)\mapsto\varphi_\sigma(\psi_\tau(x))$ is continuous and has the value $a$ at $(0,0,a)$. So there is $\delta>0$ such
that $\varphi_\sigma(\psi_\tau(x))$ belongs to the given neighbourhood if $|\sigma|,|\tau|<\delta$ and $\|x-a\|<\delta$. We apply
{prf:ref}`thm-local-commutation-of-flows`.
:::

:::{prf:theorem} Commuting flows of Lipschitz fields
:label: thm-commuting-flows

Let $v$ and $w$ be Lipschitz vector fields on $E$ with the flows $\varphi$ and $\psi$, let $v$ be of class $C^1$, and let $w$ be
differentiable. Then $[v,w]=0$ on $E$ if and only if $\varphi_s\circ\psi_t=\psi_t\circ\varphi_s$ for all $s,t\in\mathbb{R}$.
:::

:::{prf:proof}
If $[v,w]=0$, the flows commute by {prf:ref}`thm-local-commutation-of-flows`. Conversely, let the flows commute, and let $s\in\mathbb{R}$.
The map $\varphi_s$ is differentiable and satisfies $\varphi_s\circ\psi_t=\psi_t\circ\varphi_s$ for all $t$. So
$D\varphi_s(x)w(x)=w(\varphi_s(x))$ for all $x\in E$ by {prf:ref}`prop-semiconjugacy-of-lipschitz-flows`(1), and $[v,w]=0$ by
{prf:ref}`prop-fields-preserved-by-a-flow`(2).
:::

:::{prf:corollary} Sums of commuting fields
:label: cor-sum-of-commuting-fields

Let $v$ and $w$ be as in {prf:ref}`thm-commuting-flows` with $[v,w]=0$. Then $(s,t)\mapsto\varphi_s\circ\psi_t$ is a flow of the group
$\mathbb{R}^2$ on $E$, and for all $a,b\in\mathbb{R}$ the flow of the Lipschitz field $av+bw$ is $t\mapsto\varphi_{at}\circ\psi_{bt}$.
:::

:::{prf:proof}
Since the flows commute, $\varphi_{s+s'}\psi_{t+t'}=\varphi_s\psi_t\varphi_{s'}\psi_{t'}$ for all real $s,s',t,t'$, and the map
$(s,t,x)\mapsto\varphi_s(\psi_t(x))$ is continuous. Let $x\in E$ and $g(s,t)=\varphi_s(\psi_t(x))$. The partial derivatives of $g$ are

$$
\partial_sg(s,t)=v(g(s,t))\qquad\text{and}\qquad\partial_tg(s,t)=D\varphi_s(\psi_t(x))\,w(\psi_t(x))=w(g(s,t)) ,
$$

the second by {prf:ref}`prop-fields-preserved-by-a-flow`(2). They are continuous, so $g$ is of class $C^1$
({prf:ref}`thm-partial-derivatives`(3)), and the curve $t\mapsto g(at,bt)$ has the derivative $a\,v(g(at,bt))+b\,w(g(at,bt))$. It has the
value $x$ at $0$, so it is the trajectory of $x$ under the flow of $av+bw$ by {prf:ref}`thm-flow-of-a-lipschitz-field`.
:::

(sec-lb-manifolds)=
## Complete fields on manifolds

For the flow of a complete vector field on a smooth manifold see {prf:ref}`thm-complete-fields-and-smooth-flows`. Such a field has a flow
without a Lipschitz condition. The proof is the same as on a Banach space, after the derivative of the pullback has been computed in a
chart.

:::{prf:theorem} Commuting flows on manifolds
:label: thm-commuting-flows-on-manifolds

Let $X$ and $Y$ be complete vector fields on a smooth manifold $M$ with the flows $\theta$ and $\eta$.

1. We have $[X,Y]=0$ if and only if $\theta_s\circ\eta_t=\eta_t\circ\theta_s$ for all $s,t\in\mathbb{R}$.
1. If $[X,Y]=0$, then the vector field $X+Y$ is complete, and its flow is $t\mapsto\theta_t\circ\eta_t$.
:::

:::{prf:proof}
For a vector field $Z$ on $M$, $t\in\mathbb{R}$, and $p\in M$ let $(\theta_t^*Z)_p=d(\theta_{-t})_{\theta_t(p)}Z_{\theta_t(p)}\in T_pM$. We
claim that

$$
\frac{d}{dt}(\theta_t^*Y)_p=(\theta_t^*[X,Y])_p\qquad\text{for all }t\in\mathbb{R}\text{ and }p\in M .
$$ (eq-pullback-on-manifold)

Let first $t=0$. In a chart at $p$ let $f(t,x)$ be the expression of $\theta$, which is defined and smooth for $(t,x)$ near $(0,x_0)$, where
$x_0$ belongs to $p$. Let $\xi$ and $\zeta$ be the components of $X$ and $Y$ in the chart. The linear map $d(\theta_{-t})_{\theta_t(p)}$ is
the inverse of $d(\theta_t)_p$, so the component of $(\theta_t^*Y)_p$ is $D_xf(t,x_0)^{-1}\zeta(f(t,x_0))$. We have $f(0,x)=x$ and
$\partial_tf(0,x)=\xi(x)$, and $\partial_tD_xf(0,x_0)=D_x\partial_tf(0,x_0)=D\xi(x_0)$, because $\partial_tf$ is smooth
({prf:ref}`lem-rules-for-class-c0k`(4), applied to the integral of $\partial_tf$). With {prf:ref}`prop-inversion-differentiable` the
derivative at $t=0$ is $D\zeta(x_0)\xi(x_0)-D\xi(x_0)\zeta(x_0)$. This is the component of $[X,Y]_p$ by
{prf:ref}`prop-lie-bracket-vector-fields`(2). For arbitrary $t$ we have
$(\theta_{t+h}^*Y)_p=d(\theta_{-t})_{\theta_t(p)}(\theta_h^*Y)_{\theta_t(p)}$, because $\theta_{-t-h}=\theta_{-t}\circ\theta_{-h}$. The
linear map $d(\theta_{-t})_{\theta_t(p)}$ does not depend on $h$, so the derivative at $h=0$ is
$d(\theta_{-t})_{\theta_t(p)}[X,Y]_{\theta_t(p)}=(\theta_t^*[X,Y])_p$.

(1) Let $[X,Y]=0$. By {eq}`eq-pullback-on-manifold` the curve $t\mapsto(\theta_t^*Y)_p$ in $T_pM$ is constant with the value $Y_p$. So
$d(\theta_t)_pY_p=Y_{\theta_t(p)}$ for all $p$ and $t$, that is, $Y$ is $\theta_t$-related to itself. By
{prf:ref}`prop-integral-curves-related`(2) the curve $r\mapsto\theta_t(\eta_r(p))$ is the maximal integral curve of $Y$ that starts at
$\theta_t(p)$, and this is $r\mapsto\eta_r(\theta_t(p))$. Conversely, let the flows commute. Then
$r\mapsto\theta_t(\eta_r(p))=\eta_r(\theta_t(p))$ has at $r=0$ the velocity $d(\theta_t)_pY_p$, and also $Y_{\theta_t(p)}$. So
$(\theta_t^*Y)_p=Y_p$ for all $t$, and {eq}`eq-pullback-on-manifold` for $t=0$ gives $[X,Y]_p=0$.

(2) By (1) the map $(t,p)\mapsto\theta_t(\eta_t(p))$ is a smooth action of $\mathbb{R}$ on $M$. The velocity of
$t\mapsto\theta_t(\eta_t(p))$ at $t=0$ is the sum of the two partial derivatives of $(s,t)\mapsto\theta_s(\eta_t(p))$ at $(0,0)$, which are
$X_p$ and $Y_p$. By {prf:ref}`prop-smooth-global-flows` the field $X+Y$ is complete, and the action is its flow.
:::

:::{prf:example} Linear fields, rotations, and translations
:label: ex-commuting-flows

1. Let $A,B\in B(E)$, and let $v(x)=Ax$ and $w(x)=Bx$. Then $[v,w](x)=(BA-AB)x$, and the time maps of the flows are $\exp(tA)$ and
   $\exp(tB)$ ({prf:ref}`ex-flows-of-lipschitz-fields`(1)). So $\exp(sA)\exp(tB)=\exp(tB)\exp(sA)$ for all $s,t\in\mathbb{R}$ if and only if
   $AB=BA$, and then $\exp(A+B)=\exp(A)\exp(B)$ by {prf:ref}`cor-sum-of-commuting-fields`; compare {prf:ref}`thm-exponential-sum`(1).
1. On $\mathbb{R}^2$ let $v(x,y)=(-y,x)$, with the rotations $\varphi_t$ by the angles $t$, and let $w(x,y)=(x,y)$, with the flow
   $\psi_t(z)=e^tz$. The corresponding matrices commute. The flow of $v+w$ is $t\mapsto e^t\varphi_t$, whose orbits are the origin and
   logarithmic spirals.
1. On $\mathbb{R}^2$ let $v$ be as in (2), and let $w=(1,0)$ with the translations $\psi_t(x,y)=(x+t,y)$. Then
   $[v,w](x,y)=-Dv(x,y)(1,0)=(0,-1)$. The flows do not commute: $\varphi_\pi(\psi_1(0,0))=(-1,0)$ and $\psi_1(\varphi_\pi(0,0))=(1,0)$.
:::

% history

For transformations of $n$ variables that are given by analytic functions, the relation between commuting flows and the bracket is in the
book of Lie and Engel of 1888. The transformations of two groups with one parameter commute in pairs if and only if the bracket of their
infinitesimal transformations vanishes identically, and two infinitesimal transformations with this property are called commuting (§72, Satz
4, p. 259 of {cite}`LieEngel1888`). The origin of the bracket itself is told on [](#sec-vector-fields-integral-curves).

In the book of Lang the bracket of two vector fields on a manifold that is modelled on a Banach space is given by the formula of
{prf:ref}`def-lie-bracket-of-differentiable-fields` in charts (Chapter V, Proposition 1.3, pp. 117–118 of {cite}`Lang1999`). The derivative
at the time $0$ of the pullback of a field along the flow of another field is the bracket (Chapter V, §2, pp. 122–123 of {cite}`Lang1999`),
and if the bracket is zero, then the local flows commute (Chapter V, Theorem 1.5, p. 120 of {cite}`Lang1999`). Lee proves for smooth fields
on a manifold, which need not be complete, that the bracket is zero if and only if each field is invariant under the flow of the other, and
if and only if the flows commute, with a precise description of the domains (Theorems 9.42 and 9.44, pp. 231–233 of {cite}`Lee2013`). For
complete fields this gives {prf:ref}`thm-commuting-flows-on-manifolds`(1).

% formalisation-note

The formalisation links on this page point to Tau Ceti and to Mathlib. The Lie bracket and the pullback of a vector field on a normed space
are those of `Mathlib/Analysis/Calculus/VectorField.lean` (by Sébastien Gouëzel). The statements on flows are in
`TauCeti/Dynamics/Flow/LieBracket.lean` (by the Tau Ceti contributors), for a field that is Lipschitz and of class $C^1$ and a second field
that is differentiable, and for the commutation of the flows also Lipschitz. {prf:ref}`cor-sum-of-commuting-fields` has no link. The link at
{prf:ref}`thm-commuting-flows-on-manifolds` concerns only Hamiltonian vector fields on symplectic manifolds, in
`TauCeti/Geometry/Symplectic/Hamiltonian/CommutingFlow.lean`.
