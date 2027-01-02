(sec-flows-of-vector-fields)=
# Flows of vector fields

The flow of a vector field on a smooth manifold moves every point for a time $t$ along its integral curve. Where it is defined, it
depends smoothly on the time and on the point, and moving for the time $s$ and then for the time $t$ is the same as moving for the time
$s+t$. For example, the vector field with the value $x^2$ at $x$ on the line has the flow $\theta_t(x)=\frac x{1-tx}$. A point $x>0$ moves to the right and
leaves the line at the time $\frac1x$, so $\theta_t$ is defined only at the points with $tx<1$. This page proves that flows are
smooth, describes the Lie bracket as a derivative along a flow, and shows that commuting vector fields that are linearly independent at a
point are the coordinate vector fields of a chart. It also treats vector fields that depend on time.

This page contains the following statements.

* {prf:ref}`def-flow-of-a-vector-field`: the flow of a vector field and its domain.
* {prf:ref}`thm-flow-of-a-vector-field`: the domain is open, and the flow is smooth.
* {prf:ref}`prop-local-flows-and-generators`: every local flow comes from a vector field.
* {prf:ref}`prop-flows-of-related-fields`: flows of related vector fields.
* {prf:ref}`def-lie-derivative-of-a-vector-field`: pullback along a flow and the Lie derivative of a vector field.
* {prf:ref}`thm-lie-derivative-is-the-bracket`: the Lie derivative is the Lie bracket.
* {prf:ref}`thm-commuting-vector-fields-and-flows`: vector fields with bracket zero and commuting flows, without completeness.
* {prf:ref}`thm-commuting-fields-are-coordinate-fields`: commuting, linearly independent vector fields are coordinate vector fields.
* {prf:ref}`cor-straightening-on-manifolds`: straightening of one vector field near a point where it is not zero.
* {prf:ref}`def-time-dependent-vector-field`: vector fields that depend on time.
* {prf:ref}`thm-flow-of-a-time-dependent-field`: their solutions, and the smooth families of diffeomorphisms.
* {prf:ref}`thm-diffeomorphisms-move-points`: on a connected manifold diffeomorphisms take any point to any other.
* {prf:ref}`ex-flows-and-straightening`: flows and straightening coordinates in dimensions one and two.
* {prf:ref}`ex-commuting-fields-with-incomplete-flows`: two vector fields with bracket zero whose flows do not commute for all times.

Smooth manifolds are those of {prf:ref}`def-smooth-manifold`. For a vector field $X$ on a smooth manifold $M$ and $p\in M$ let
$c_p\colon J_p\to M$ be the maximal integral curve of $X$ that starts at $p$ ({prf:ref}`thm-maximal-integral-curves`). Complete vector
fields and their flows are treated on [](#sec-variational-equation) and [](#sec-lie-brackets-and-commuting-flows), and equations on open
subsets of Banach spaces on [](#sec-dependence-on-initial-values).

(sec-flow-of-a-vector-field)=
## The flow of a vector field

:::{prf:definition} Flow of a vector field
:label: def-flow-of-a-vector-field

Let $X$ be a vector field on a smooth manifold $M$. The *flow* of $X$ is the map

$$
\theta\colon D\to M,\qquad\theta(t,p)=\theta_t(p)=c_p(t),
$$

on the set $D=\{(t,p)\in\mathbb{R}\times M:t\in J_p\}$, which is the *domain* of the flow. For $t\in\mathbb{R}$ let $M_t=\{p\in M:t\in J_p\}$. This is the domain of the map $\theta_t$.
:::

:::{prf:theorem} The flow is smooth
:label: thm-flow-of-a-vector-field

Let $X$ be a vector field on a smooth manifold $M$ with the flow $\theta\colon D\to M$.

1. The set $D$ is open in $\mathbb{R}\times M$ and contains $\{0\}\times M$, and the map $\theta$ is smooth.
1. We have $\theta_0(p)=p$ for all $p\in M$. If $p\in M_s$ and $q=\theta_s(p)$, then $q\in M_t$ if and only if $p\in M_{s+t}$, and in this case $\theta_t(\theta_s(p))=\theta_{s+t}(p)$.
1. For every $t\in\mathbb{R}$ the set $M_t$ is open in $M$, and $\theta_t$ is a diffeomorphism of $M_t$ onto $M_{-t}$ with the inverse $\theta_{-t}$.
1. We have $d(\theta_t)_p(X_p)=X_{\theta_t(p)}$ for all $(t,p)\in D$.
1. The vector field $X$ is complete if and only if $D=\mathbb{R}\times M$.
:::

:::{prf:proof}
(2) and (5). Clearly $\theta_0(p)=c_p(0)=p$. {prf:ref}`thm-maximal-integral-curves`(3) says that $J_q=\{t:s+t\in J_p\}$ and $c_q(t)=c_p(s+t)$ for $t\in J_q$, and this is the rest of (2). Statement (5) is the definition of a complete vector field.

(1) We have $0\in J_p$ for all $p$. First we show that every $p\in M$ has an open neighbourhood $U$ and a number $\varepsilon>0$ such that $(-\varepsilon,\varepsilon)\times U\subseteq D$ and $\theta$ is smooth on this set. If $\dim M=0$, then $X=0$ and all integral curves are constant, so $D=\mathbb{R}\times M$ and $\theta(t,p)=p$. Let $n=\dim M\ge1$, let
$\varphi\colon V\to\varphi(V)\subseteq\mathbb{R}^n$ be a chart at $p$, and let $f=X_\varphi\circ\varphi^{-1}\colon\varphi(V)\to\mathbb{R}^n$, a smooth map. For $x\in\varphi(V)$ let $t\mapsto u(t,x)$ be the maximal solution of $u'=f(u)$ with $u(0,x)=x$. By {prf:ref}`cor-flow-of-an-autonomous-equation` and {prf:ref}`thm-higher-derivatives-of-the-general-solution` the map $u$
is defined and smooth on an open subset of $\mathbb{R}\times\varphi(V)$ that contains $\{0\}\times\varphi(V)$. So there are $\varepsilon>0$ and an open neighbourhood $U\subseteq V$ of $p$ such that $u(t,\varphi(q))$ is defined for $|t|<\varepsilon$ and $q\in U$. By {prf:ref}`prop-velocity-curves`(1) the curve $t\mapsto\varphi^{-1}(u(t,\varphi(q)))$ on
$(-\varepsilon,\varepsilon)$ is an integral curve of $X$ that starts at $q$. By {prf:ref}`thm-maximal-integral-curves`(2) it is a restriction of $c_q$. So $(-\varepsilon,\varepsilon)\times U\subseteq D$, and $\theta(t,q)=\varphi^{-1}(u(t,\varphi(q)))$ is smooth on this set.

Now let $(t_0,p_0)\in D$. The set $C$ of the points $\theta_t(p_0)$ with $t$ between $0$ and $t_0$ is compact. It is covered by finitely many of the open sets $U$ that we have found. So there are an open set $V$ with $C\subseteq V$ and a number $\varepsilon>0$ such that $(-\varepsilon,\varepsilon)\times V\subseteq D$ and $\theta$ is smooth on this set. Let $m\ge1$ be an integer such that
$h=\frac{t_0}m$ satisfies $|h|<\varepsilon$, and let $g\colon V\to M$ be the smooth map $\theta_h|_V$. Let $W$ be the set of all $q\in V$ for which the points $g(q),g(g(q)),\dots,g^{m-1}(q)$ are defined and belong to $V$. It is open, because $g$ is continuous, and $g^{m-1}$ is smooth on $W$. By (2) and induction on $j$ we have $jh\in J_q$ and $\theta_{jh}(q)=g^j(q)$ for $q\in W$ and $0\le j\le m-1$.
In the same way $g^j(p_0)=\theta_{jh}(p_0)\in C$ for these $j$, so $p_0\in W$. If $q\in W$ and $|t-(m-1)h|<\varepsilon$, then $(t-(m-1)h,g^{m-1}(q))\in D$, and by (2)

$$
(t,q)\in D\qquad\text{and}\qquad\theta(t,q)=\theta\bigl(t-(m-1)h,\,g^{m-1}(q)\bigr).
$$

The pairs $(t,q)$ with these properties form an open neighbourhood of $(t_0,p_0)$, because $t_0-(m-1)h=h$. The right-hand side is smooth on it.

(3) By (1) the set $M_t$ is open and $\theta_t$ is smooth. Let $p\in M_t$ and $q=\theta_t(p)$. By (2), applied to the times $t$ and $-t$, we have $q\in M_{-t}$ and $\theta_{-t}(q)=\theta_0(p)=p$. So $\theta_t$ maps $M_t$ to $M_{-t}$, and $\theta_{-t}\circ\theta_t$ is the identity of $M_t$. The same holds for $-t$ in the place of $t$.

(4) For small $|s|$ we have $\theta_t(\theta_s(p))=\theta_{t+s}(p)=\theta_s(\theta_t(p))$ by (2), since $M_t$ is an open set that contains $p$. The derivative with respect to $s$ at $s=0$ is $d(\theta_t)_p(X_p)$ on the left and $X_{\theta_t(p)}$ on the right.
:::

A map that satisfies the rule in (2) on an open set comes from a vector field, and it is a part of the flow of this field.

:::{prf:proposition} Local flows and their generators
:label: prop-local-flows-and-generators

Let $M$ be a smooth manifold, and let $D'\subseteq\mathbb{R}\times M$ be an open set such that $J'_p=\{t\in\mathbb{R}:(t,p)\in D'\}$ is an open interval that contains $0$ for every $p\in M$. Let $\eta\colon D'\to M$ be a smooth map with $\eta(0,p)=p$ for all $p\in M$ and

$$
\eta(s,\eta(t,p))=\eta(s+t,p)\qquad\text{whenever }t\in J'_p,\ s\in J'_{\eta(t,p)},\text{ and }s+t\in J'_p.
$$

Let $X_p\in T_pM$ be the velocity of the curve $t\mapsto\eta(t,p)$ at $t=0$. Then $X$ is a vector field on $M$, the set $D'$ is contained in the domain of the flow of $X$, and $\eta$ is the restriction of this flow to $D'$.
:::

:::{prf:proof}
Let $W\subseteq M$ be open and $f\in C^\infty(W)$. The function $(t,q)\mapsto f(\eta(t,q))$ is smooth on the open set $\eta^{-1}(W)$, which contains $\{0\}\times W$. So its partial derivative with respect to $t$ is smooth, as one sees in charts of $M$. At the points $(0,q)$ this derivative is $df_q(X_q)$ by {prf:ref}`prop-velocity-curves`(1). So $Xf$ is smooth on $W$, and $X$ is a vector field by
{prf:ref}`prop-vector-field-components`(2).

Let $p\in M$, $c(t)=\eta(t,p)$ for $t\in J'_p$, and fix $t\in J'_p$. For all $s$ with sufficiently small $|s|$ we have $s\in J'_{c(t)}$ and $s+t\in J'_p$, so $c(t+s)=\eta(s,c(t))$. The derivative with respect to $s$ at $0$ gives $c'(t)=X_{c(t)}$. So $c$ is an integral curve of $X$ that starts at $p$, and it is a restriction of the maximal one ({prf:ref}`thm-maximal-integral-curves`(2)).
:::

:::{prf:proposition} Flows of related vector fields
:label: prop-flows-of-related-fields

Let $f\colon M\to N$ be a smooth map between smooth manifolds. Let $X\in\mathfrak{X}(M)$ and $Y\in\mathfrak{X}(N)$ be vector fields with the flows $\theta\colon D_X\to M$ and $\eta\colon D_Y\to N$.

1. The vector fields $X$ and $Y$ are $f$-related if and only if for every $(t,p)\in D_X$ we have $(t,f(p))\in D_Y$ and $f(\theta_t(p))=\eta_t(f(p))$.
1. If $f$ is a diffeomorphism, then the flow of $f_*X$ has the domain $\{(t,f(p)):(t,p)\in D_X\}$, and it takes $(t,q)$ to $f(\theta_t(f^{-1}(q)))$.
1. If $X$ and $Y$ are $f$-related, $f$ is surjective, and $X$ is complete, then $Y$ is complete.
:::

:::{prf:proof}
(1) Let $X$ and $Y$ be $f$-related and $p\in M$. By {prf:ref}`prop-integral-curves-related`(1) the curve $t\mapsto f(\theta_t(p))$ on $J_p$ is an integral curve of $Y$. It starts at $f(p)$, so it is a restriction of $t\mapsto\eta_t(f(p))$. Conversely, the derivative of the equation $f(\theta_t(p))=\eta_t(f(p))$ at $t=0$ is $df_p(X_p)=Y_{f(p)}$.

(2) This is {prf:ref}`prop-integral-curves-related`(2).

(3) If $q=f(p)$, then $\mathbb{R}\times\{p\}\subseteq D_X$, and so $\mathbb{R}\times\{q\}\subseteq D_Y$ by (1).
:::

(sec-lie-derivative-and-commuting-fields)=
## The Lie derivative and commuting vector fields

Let $X$ be a vector field on a smooth manifold $M$ with the flow $\theta\colon D\to M$, and let $(t,p)\in D$. The derivative of the diffeomorphism $\theta_{-t}\colon M_{-t}\to M_t$ at the point $\theta_t(p)$ is a linear bijection $T_{\theta_t(p)}M\to T_pM$, and it is the inverse of $d(\theta_t)_p$.

:::{prf:definition} Pullback along a flow, Lie derivative of a vector field
:label: def-lie-derivative-of-a-vector-field

Let $X$ and $Y$ be vector fields on a smooth manifold $M$, and let $\theta\colon D\to M$ be the flow of $X$. The *pullback* of $Y$ along $\theta$ is

$$
(\theta_t^*Y)_p=d(\theta_{-t})_{\theta_t(p)}\bigl(Y_{\theta_t(p)}\bigr)\in T_pM\qquad\text{for }(t,p)\in D.
$$

The *Lie derivative* of $Y$ with respect to $X$ is the family $\mathcal{L}_XY$ of the tangent vectors

$$
(\mathcal{L}_XY)_p=\frac d{dt}\Big|_{t=0}(\theta_t^*Y)_p\in T_pM\qquad(p\in M),
$$

the derivatives of the curves $t\mapsto(\theta_t^*Y)_p$ in the finite-dimensional vector spaces $T_pM$. They exist by {prf:ref}`thm-lie-derivative-is-the-bracket`.
:::

:::{prf:theorem} The Lie derivative is the Lie bracket
:label: thm-lie-derivative-is-the-bracket

Let $X$ and $Y$ be vector fields on a smooth manifold $M$, and let $\theta\colon D\to M$ be the flow of $X$.

1. The map $D\to TM$, $(t,p)\mapsto(p,(\theta_t^*Y)_p)$, is smooth.
1. For all $(t,p)\in D$

   $$
   \frac d{dt}(\theta_t^*Y)_p=(\theta_t^*[X,Y])_p.
   $$

   In particular $\mathcal{L}_XY=[X,Y]$.
:::

:::{prf:proof}
If $\dim M=0$, all tangent vectors are $0$. Let $\dim M=n\ge1$.

(1) Let $(t_0,p_0)\in D$, let $\varphi$ be a chart of $M$ at $p_0$, and let $\psi$ be a chart at $\theta_{t_0}(p_0)$. The map $f(t,x)=\psi(\theta_t(\varphi^{-1}(x)))$ is defined and smooth near $(t_0,\varphi(p_0))$. With $x=\varphi(p)$, the coordinate vector of $(\theta_t^*Y)_p$ in $\varphi$ is

$$
D_xf(t,x)^{-1}\,Y_\psi(\theta_t(p)),
$$

since $(\theta_t^*Y)_p=(d(\theta_t)_p)^{-1}(Y_{\theta_t(p)})$. It is a smooth function of $(t,p)$, because the inversion of matrices is smooth ({prf:ref}`prop-inversion-differentiable`).

(2) First let $t=0$. Let $\varphi$ be a chart at $p$, and let $\xi=X_\varphi\circ\varphi^{-1}$ and $\zeta=Y_\varphi\circ\varphi^{-1}$. The map $f(t,x)=\varphi(\theta_t(\varphi^{-1}(x)))$ is smooth near $(0,\varphi(p))$, with $f(0,x)=x$ and $\partial_tf(0,x)=\xi(x)$. So $D_xf(0,x)=1$, and the symmetry of the second derivative gives $\partial_tD_xf(0,x)=D\xi(x)$. By the formula in the proof
of (1), with $\psi=\varphi$ and $x=\varphi(p)$, the coordinate vector of $(\theta_t^*Y)_p$ in $\varphi$ is $D_xf(t,x)^{-1}\zeta(f(t,x))$. Its derivative with respect to $t$ at $0$ is

$$
-D\xi(x)\,\zeta(x)+D\zeta(x)\,\xi(x),
$$

because the derivative of $t\mapsto A(t)^{-1}$ is $-A(t)^{-1}A'(t)A(t)^{-1}$. By {prf:ref}`prop-lie-bracket-vector-fields`(2) this is the coordinate vector of $[X,Y]_p$.

Now let $(t,p)\in D$ be arbitrary, and let $q=\theta_t(p)$. For small $|s|$ we have $\theta_{t+s}=\theta_s\circ\theta_t$ near $p$. Hence $(d(\theta_{t+s})_p)^{-1}=(d(\theta_t)_p)^{-1}\circ(d(\theta_s)_q)^{-1}$, and

$$
(\theta_{t+s}^*Y)_p=(d(\theta_t)_p)^{-1}\bigl((\theta_s^*Y)_q\bigr).
$$

The linear map $(d(\theta_t)_p)^{-1}$ does not depend on $s$. So by the first case the derivative of the right-hand side at $s=0$ is $(d(\theta_t)_p)^{-1}([X,Y]_q)=(\theta_t^*[X,Y])_p$.
:::

For two vector fields $X$ and $Y$ with the flows $\theta$ and $\eta$ we say that $\theta_s(\eta_t(p))$ *is defined* if $p$ is in the domain of $\eta_t$ and $\eta_t(p)$ is in the domain of $\theta_s$.

:::{prf:theorem} Commuting vector fields and their flows
:label: thm-commuting-vector-fields-and-flows

Let $X$ and $Y$ be vector fields on a smooth manifold $M$ with the flows $\theta$ and $\eta$. The following are equivalent.

1. [(a)] $[X,Y]=0$.
1. [(b)] The flow of $X$ preserves $Y$: if $\theta_s(p)$ is defined, then $d(\theta_s)_p(Y_p)=Y_{\theta_s(p)}$.
1. [(c)] Let $p\in M$ and $s\in\mathbb{R}$, and let $J$ be an open interval that contains $0$. If $\theta_s(\eta_t(p))$ is defined for all $t\in J$, then $\eta_t(\theta_s(p))$ is defined for all $t\in J$, and $\theta_s(\eta_t(p))=\eta_t(\theta_s(p))$.
1. [(d)] For every $p\in M$ there is $\varepsilon>0$ such that $\theta_s(\eta_t(p))$ and $\eta_t(\theta_s(p))$ are defined and equal for all $s,t\in(-\varepsilon,\varepsilon)$.
:::

:::{prf:proof}
Assume (a), and let $p\in M$. By {prf:ref}`thm-lie-derivative-is-the-bracket` the curve $s\mapsto(\theta_s^*Y)_p$ in $T_pM$ has the derivative $0$ on the interval of all $s$ for which $\theta_s(p)$ is defined. So it is constant with the value $(\theta_0^*Y)_p=Y_p$. This means that $Y_{\theta_s(p)}=d(\theta_s)_p(Y_p)$, and this is (b).

Assume (b), and let $p$, $s$, and $J$ be as in (c). For $t\in J$ let $b(t)=\theta_s(\eta_t(p))$. By the chain rule and (b)

$$
b'(t)=d(\theta_s)_{\eta_t(p)}\bigl(Y_{\eta_t(p)}\bigr)=Y_{b(t)}.
$$

So $b$ is an integral curve of $Y$ on $J$ that starts at $\theta_s(p)$. By {prf:ref}`thm-maximal-integral-curves`(2) it is a restriction of $t\mapsto\eta_t(\theta_s(p))$, and this is (c).

Assume (c), and let $p\in M$. The set of all $(s,t)\in\mathbb{R}^2$ for which $\theta_s(\eta_t(p))$ is defined contains $(0,0)$, and it is open by {prf:ref}`thm-flow-of-a-vector-field`(1). So it contains $(-\varepsilon,\varepsilon)^2$ for a number $\varepsilon>0$, and (d) follows from (c) with $J=(-\varepsilon,\varepsilon)$.

Assume (d), and let $p\in M$. For $|s|<\varepsilon$ the derivative of $\theta_s(\eta_t(p))=\eta_t(\theta_s(p))$ with respect to $t$ at $0$ is $d(\theta_s)_p(Y_p)=Y_{\theta_s(p)}$. So $(\theta_s^*Y)_p=Y_p$ for $|s|<\varepsilon$, and $[X,Y]_p=0$ by {prf:ref}`thm-lie-derivative-is-the-bracket`.
:::

For complete vector fields (c) says that $\theta_s\circ\eta_t=\eta_t\circ\theta_s$ for all $s$ and $t$ ({prf:ref}`thm-commuting-flows-on-manifolds`). In general it is not enough for this equation that both sides are defined at a point for two given times $s$ and $t$. {prf:ref}`ex-commuting-fields-with-incomplete-flows` shows this.

:::{prf:theorem} Commuting vector fields are coordinate vector fields
:label: thm-commuting-fields-are-coordinate-fields

Let $X_1,\dots,X_k$ be vector fields on a smooth manifold $M$ of dimension $n$ with $[X_i,X_j]=0$ for all $i$ and $j$. Let $p\in M$ be a point at which the vectors $(X_1)_p,\dots,(X_k)_p$ are linearly independent.

1. There is a chart $\varphi=(x_1,\dots,x_n)\colon U\to\varphi(U)$ of $M$ with $p\in U$, $\varphi(p)=0$, and

   $$
   X_i|_U=\frac\partial{\partial x_i}\qquad\text{for }i=1,\dots,k.
   $$
1. Let $S$ be an embedded submanifold of $M$ of dimension $n-k$ such that $p\in S$ and the span of $(X_1)_p,\dots,(X_k)_p$ is a complement of $T_pS$ in $T_pM$. Then the chart in (1) can be chosen such that moreover $S\cap U=\{q\in U:x_1(q)=\dots=x_k(q)=0\}$.
:::

:::{prf:proof}
Let $V$ be the span of $(X_1)_p,\dots,(X_k)_p$. We choose an open neighbourhood $G$ of $0$ in $\mathbb{R}^{n-k}$ and a smooth map $g\colon G\to M$ with $g(0)=p$ such that $dg_0$ is injective and $T_pM$ is the direct sum of $V$ and the image of $dg_0$. In (2) let $g$ be the inverse of a chart of $S$ at $p$, composed with the inclusion $S\to M$. In (1) let $\psi$ be a chart of $M$ at $p$ with
$\psi(p)=0$, let $A\colon\mathbb{R}^{n-k}\to\mathbb{R}^n$ be an injective linear map whose image is a complement of $d\psi_p(V)$, and let $g(y)=\psi^{-1}(Ay)$ for $y$ near $0$.

Let $\theta^i$ be the flow of $X_i$. By {prf:ref}`thm-flow-of-a-vector-field`(1) the map

$$
F(t,y)=\theta^1_{t_1}\bigl(\theta^2_{t_2}(\cdots\theta^k_{t_k}(g(y))\cdots)\bigr)
$$

is defined and smooth on an open set $O\subseteq\mathbb{R}^k\times\mathbb{R}^{n-k}$ that contains $\{0\}\times G$, and $F(0,y)=g(y)$. Let $(t,y)\in O$ and $q=\theta^{i+1}_{t_{i+1}}(\cdots\theta^k_{t_k}(g(y))\cdots)$. The derivative of $t_i\mapsto\theta^i_{t_i}(q)$ is the value of $X_i$ at $\theta^i_{t_i}(q)$. By {prf:ref}`thm-commuting-vector-fields-and-flows` the derivatives of the maps
$\theta^{i-1}_{t_{i-1}},\dots,\theta^1_{t_1}$ take values of $X_i$ to values of $X_i$. So the chain rule gives

$$
\frac{\partial F}{\partial t_i}(t,y)=(X_i)_{F(t,y)}\qquad\text{for }i=1,\dots,k\text{ and }(t,y)\in O.
$$

Hence $dF_{(0,0)}(a,w)=\sum_ia_i(X_i)_p+dg_0(w)$, and this map is bijective. By {prf:ref}`thm-inverse-function-manifolds` there are open neighbourhoods $B\subseteq\mathbb{R}^k$ and $G_0\subseteq G$ of $0$ such that $B\times G_0\subseteq O$ and $F$ is a diffeomorphism of $B\times G_0$ onto an open set $U_0\subseteq M$.

In (1) let $U=U_0$. In (2) the set $g(G_0)$ is open in $S$, and $S$ has the subspace topology. So there is an open set $W\subseteq M$ with $S\cap W=g(G_0)$, and we let $U=U_0\cap W$. In both cases $U$ is an open neighbourhood of $p$. Let $\varphi\colon U\to\mathbb{R}^n$ be the restriction of the inverse of $F|_{B\times G_0}$. It is a chart of $M$ with $\varphi(p)=0$, and the formula for $\partial F/\partial t_i$
says that $X_i=\partial/\partial x_i$ on $U$.

In (2) let $q=F(t,y)\in U$ with $(t,y)\in B\times G_0$. If $t=0$, then $q=g(y)\in S$. If $q\in S$, then $q\in S\cap W=g(G_0)$, so $q=g(y')=F(0,y')$ with $y'\in G_0$, and $t=0$ because $F$ is injective on $B\times G_0$.
:::

Conversely, coordinate vector fields commute, by {prf:ref}`prop-lie-bracket-vector-fields`(2). For vector fields that do not commute, but whose brackets are linear combinations of them, see [](#sec-frobenius-theorem).

:::{prf:corollary} Straightening of a vector field
:label: cor-straightening-on-manifolds

Let $X$ be a vector field on a smooth manifold $M$, and let $p\in M$ with $X_p\ne0$.

1. There is a chart $\varphi=(x_1,\dots,x_n)$ of $M$ at $p$ with $\varphi(p)=0$ and $X=\partial/\partial x_1$ on its domain $U$. So a smooth curve $c\colon J\to U$ is an integral curve of $X$ if and only if $t\mapsto x_1(c(t))-t$ and $t\mapsto x_i(c(t))$ for $i\ge2$ are constant.
1. If $S$ is an embedded hypersurface of $M$ with $p\in S$ and $X_p\notin T_pS$, then the chart can be chosen such that moreover $S\cap U=\{q\in U:x_1(q)=0\}$.
:::

:::{prf:proof}
This is {prf:ref}`thm-commuting-fields-are-coordinate-fields` for $k=1$, since $[X,X]=0$. The last statement in (1) says that the coordinate vector of $c'(t)$ is $(1,0,\dots,0)$.
:::

(sec-time-dependent-vector-fields-on-manifolds)=
## Time-dependent vector fields

:::{prf:definition} Time-dependent vector field
:label: def-time-dependent-vector-field

Let $M$ be a smooth manifold and $I\subseteq\mathbb{R}$ an open interval. A *time-dependent vector field* on $M$ is a smooth map $X\colon I\times M\to TM$ with $X(t,p)\in T_pM$ for all $t\in I$ and $p\in M$. An *integral curve* of $X$ is a smooth map $c\colon J\to M$ on an open interval $J\subseteq I$ with $c'(t)=X(t,c(t))$ for all $t\in J$.
:::

So $X_t=X(t,\cdot)$ is a vector field on $M$ for every $t\in I$. If it does not depend on $t$ and $I=\mathbb{R}$, we have the integral curves of {prf:ref}`def-integral-curve-manifold`.

:::{prf:theorem} Flow of a time-dependent vector field
:label: thm-flow-of-a-time-dependent-field

Let $X\colon I\times M\to TM$ be a time-dependent vector field on a smooth manifold $M$.

1. For every $s\in I$ and $p\in M$ there is exactly one integral curve $t\mapsto\theta_{t,s}(p)$ of $X$ on an open interval $J_{s,p}\subseteq I$ with $s\in J_{s,p}$ and $\theta_{s,s}(p)=p$ such that every integral curve of $X$ with the value $p$ at the time $s$ is a restriction of it. The set $D=\{(t,s,p):t\in J_{s,p}\}$ is open in $I\times I\times M$, and the map
   $D\to M$, $(t,s,p)\mapsto\theta_{t,s}(p)$, is smooth.
1. Let $r,s,t\in I$, and suppose that $\theta_{s,r}(p)$ is defined. Then $\theta_{t,s}(\theta_{s,r}(p))$ is defined if and only if $\theta_{t,r}(p)$ is defined, and in this case they are equal. For $s,t\in I$ the domain $M_{t,s}$ of $\theta_{t,s}$ is open in $M$, and $\theta_{t,s}$ is a diffeomorphism of $M_{t,s}$ onto $M_{s,t}$ with the inverse $\theta_{s,t}$.
1. Suppose that there is a compact set $K\subseteq M$ with $X(t,p)=0$ for all $t\in I$ and $p\in M\setminus K$. Then $D=I\times I\times M$. So every $\theta_{t,s}$ is a diffeomorphism of $M$ onto $M$, and $\theta_{t,s}(p)=p$ for $p\in M\setminus K$.
1. Let $f\colon I\times M\to M$ be a smooth map such that $f_t=f(t,\cdot)$ is a diffeomorphism of $M$ for every $t\in I$. There is exactly one time-dependent vector field $X\colon I\times M\to TM$ such that $t\mapsto f_t(p)$ is an integral curve of $X$ for every $p\in M$. For this field $\theta_{t,s}=f_t\circ f_s^{-1}$ for all $s,t\in I$.
:::

:::{prf:proof}
Let $N=I\times M$. With the identification $T_{(t,p)}N=\mathbb{R}\times T_pM$ let $\tilde X$ be the vector field on $N$ with the value $(1,X(t,p))$ at $(t,p)$. A curve $u\mapsto(a(u),b(u))$ in $N$ is an integral curve of $\tilde X$ if and only if $a'(u)=1$ and $b'(u)=X(a(u),b(u))$. So the integral curves of $\tilde X$ that start at $(s,p)$ are the curves $u\mapsto(s+u,c(s+u))$, where $c$ is an integral curve of $X$ with $c(s)=p$.

(1) and (2) Let $\tilde\theta\colon\tilde D\to N$ be the flow of $\tilde X$. {prf:ref}`thm-maximal-integral-curves`(2) gives the integral curve in (1), with

$$
D=\{(t,s,p):(t-s,(s,p))\in\tilde D\},\qquad\tilde\theta_{t-s}(s,p)=(t,\theta_{t,s}(p)).
$$

By {prf:ref}`thm-flow-of-a-vector-field`(1) $D$ is open and $\theta_{t,s}(p)$ depends smoothly on $(t,s,p)$. The first part of (2) is {prf:ref}`thm-flow-of-a-vector-field`(2) for the point $(r,p)$ and the times $s-r$ and $t-s$. The set $M_{t,s}$ is open by (1), and the map $\theta_{t,s}$ is smooth. The first part of (2) with $(s,t,s)$ in the place of $(r,s,t)$ shows
that $\theta_{t,s}$ maps $M_{t,s}$ to $M_{s,t}$ and that $\theta_{s,t}(\theta_{t,s}(p))=p$ for $p\in M_{t,s}$. The same holds with $s$ and $t$ exchanged.

(3) Let $s\in I$ and $p\in M$. If $p\notin K$, the constant curve $I\to M$ with the value $p$ is an integral curve of $X$, so $J_{s,p}=I$ and $\theta_{t,s}(p)=p$ for all $t\in I$. Let $p\in K$. Then $\theta_{t,s}(p)\in K$ for all $t\in J_{s,p}$, because an integral curve that takes a value $q\notin K$ is constant by what we have just seen. Suppose that $b=\sup J_{s,p}<\sup I$. The curve
$u\mapsto\tilde\theta_u(s,p)$ for $0\le u<b-s$ has its values in the compact set $[s,b]\times K\subseteq N$. This contradicts {prf:ref}`thm-maximal-integral-curves`(4), because $b-s$ is the supremum of its interval. In the same way $\inf J_{s,p}=\inf I$. So $J_{s,p}=I$.

(4) The map $F\colon N\to N$, $F(t,p)=(t,f_t(p))$, is smooth and bijective. Its derivative at $(t,p)$ is $(a,v)\mapsto(a,\,a\,\partial_tf(t,p)+d(f_t)_p(v))$, where $\partial_tf(t,p)$ is the velocity of $t\mapsto f_t(p)$. It is bijective, because $d(f_t)_p$ is. By {prf:ref}`thm-inverse-function-manifolds`(2) the map $F$ is a diffeomorphism. So

$$
X(t,q)=\partial_tf\bigl(t,f_t^{-1}(q)\bigr)
$$

is a smooth map $I\times M\to TM$ with $X(t,q)\in T_qM$, and it is the only map for which all curves $t\mapsto f_t(p)$ are integral curves. For $s\in I$ and $q\in M$ the curve $t\mapsto f_t(f_s^{-1}(q))$ is an integral curve on $I$ with the value $q$ at the time $s$, so it is $t\mapsto\theta_{t,s}(q)$.
:::

For compact $M$ the condition in (3) always holds, with $K=M$. So for a fixed $s\in I$ the time-dependent vector fields $X\colon I\times M\to TM$ correspond to the smooth maps $f$ as in (4) for which $f_s$ is the identity. Such maps are smooth isotopies if $I$ contains $[0,1]$ ({prf:ref}`def-isotopy-of-diffeomorphisms`).

(sec-moving-points-by-flows)=
## Moving points by flows

:::{prf:theorem} Diffeomorphisms move points
:label: thm-diffeomorphisms-move-points

Let $M$ be a connected smooth manifold, and let $G(M)$ be the set of all compositions of finitely many maps $\theta_1\colon M\to M$, where $\theta$ is the flow of a vector field on $M$ with compact support.

1. The set $G(M)$ is a group of diffeomorphisms of $M$, and every element of it is the identity outside a compact subset of $M$.
1. For all $p,q\in M$ there is a vector field on $M$ with compact support whose flow $\theta$ satisfies $\theta_1(p)=q$.
1. If $\dim M\ge2$, and if $p_1,\dots,p_k$ are $k$ different points and $q_1,\dots,q_k$ are $k$ different points of $M$, there is $f\in G(M)$ with $f(p_i)=q_i$ for $i=1,\dots,k$.
:::

:::{prf:proof}
(1) Vector fields with compact support are complete ({prf:ref}`cor-complete-vector-fields`(2)). So $\theta_1$ is a diffeomorphism of $M$ with the inverse $\theta_{-1}$, and $\theta_{-1}$ is the map for the time $1$ of the flow of $-X$, by {prf:ref}`prop-integral-curves-related`(3). The identity belongs to the vector field $0$. If $p$ is not in the support of $X$, then $X_p=0$ and $\theta_1(p)=p$.
So a composition of such maps is the identity outside a finite union of compact sets.

(2) First we show that every neighbourhood $V$ of a point $b\in M$ contains a neighbourhood $V'$ of $b$ with the following property. For every $c\in V'$ there is a vector field on $M$ with compact support contained in $V$ whose flow takes $b$ to $c$ in the time $1$. If $\dim M=0$, let $V'=\{b\}$. Let $n=\dim M\ge1$, let $\varphi\colon U\to\varphi(U)$ be a chart at $b$ with $\varphi(b)=0$, and let $\rho$ be a smooth function on $M$ with
compact support in $U\cap V$ that is $1$ on a neighbourhood of $b$. Let $r>0$ be such that the open ball $B$ with the radius $r$ and the centre $0$ in $\mathbb{R}^n$ is contained in $\varphi(U)$ and $\rho=1$ on $V'=\varphi^{-1}(B)$. For $v\in B$ let $X$ be the vector field on $M$ that is $0$ outside $U$ and has the coordinate vector $\rho(q)v$ in $\varphi$ at $q\in U$. The set of all
$t\in\mathbb{R}$ with $tv\in B$ is an open interval that contains $[0,1]$, and on it $t\mapsto\varphi^{-1}(tv)$ is an integral curve of $X$. So the flow of $X$ takes $b$ to $\varphi^{-1}(v)$ in the time $1$.

Now let $p\in M$, and let $R$ be the set of all points $\theta_1(p)$, where $\theta$ is the flow of a vector field with compact support. Then $p\in R$, and $R$ is a neighbourhood of $p$ by the first step. Let $b\in M$ with $b\ne p$. Let $V$ be a neighbourhood of $b$ with $p\notin V$, let $V'$ be as in the first step, and let $c\in V'$. There is $e\in G(M)$ with $e(b)=c$ and $e(p)=p$, since the first step
gives a vector field that is $0$ at $p$. Let $X$ be a vector field with compact support whose flow takes $p$ to $b$ in the time $1$. The support of $e_*X$ is the image of the support of $X$ under $e$, so it is compact, and by {prf:ref}`prop-flows-of-related-fields`(2) the flow of $e_*X$ takes $p=e(p)$ to $e(b)=c$ in the time $1$. So $b\in R$ implies $c\in R$. With $e^{-1}$ in the place of $e$
we see that $c\in R$ implies $b\in R$. Hence $V'$ is contained in $R$ or disjoint from $R$. So $R$ is open and closed in $M$, and it is not empty. Since $M$ is connected, $R=M$.

(3) First we note that $M\setminus\{q\}$ is connected for $q\in M$. Suppose that it is the union of two disjoint nonempty open sets $A$ and $A'$. Let $n=\dim M$, and let $B\subseteq M$ be an open neighbourhood of $q$ that is mapped by a chart onto a ball in $\mathbb{R}^n$ and $q$ to its centre. Since $n\ge2$, any two points of $B\setminus\{q\}$ are joined by a path in this set, so it is connected. So it is contained in one of the two sets, say in $A$. Then $A\cup\{q\}=A\cup B$ and $A'$
are disjoint nonempty open sets whose union is $M$, and this is a contradiction. By induction the complement of every finite subset of $M$ is connected, since $M\setminus\{q\}$ is a smooth manifold of the same dimension.

We use induction on $k$. For $k=0$ there is nothing to prove. Let $k\ge1$, and let $g\in G(M)$ with $g(p_i)=q_i$ for $i<k$. The open submanifold $M'=M\setminus\{q_1,\dots,q_{k-1}\}$ is connected, and it contains $q_k$ and $g(p_k)$. By (2) there is a vector field on $M'$ with compact support whose flow takes $g(p_k)$ to $q_k$ in the time $1$. It becomes a vector field on $M$ with compact support if it is extended by $0$, and the
flow of the extension is the flow on $M'$ together with the constant curves at $q_1,\dots,q_{k-1}$. So there is $h\in G(M)$ with $h(g(p_k))=q_k$ and $h(q_i)=q_i$ for $i<k$, and $f=h\circ g$ has the required property.
:::

In dimension one (3) does not hold: a diffeomorphism of $\mathbb{R}$ is a monotone function, so it cannot take the points $0,1,2$ to $0,2,1$.

(sec-flows-of-vector-fields-examples)=
## Examples

:::{prf:example} Flows and straightening
:label: ex-flows-and-straightening

1. Let $X_x=x^2$ on $\mathbb{R}$. The function $t\mapsto\frac x{1-tx}$ is an integral curve that starts at $x$, and for $x\ne0$ it is unbounded near $t=\frac1x$. So the maximal integral curve that starts at $x$ has the domain $\{t:tx<1\}$, and

   $$
   D=\{(t,x)\in\mathbb{R}^2:tx<1\},\qquad\theta_t(x)=\frac x{1-tx}.
   $$

   For $t>0$ the map $\theta_t$ is a diffeomorphism of $(-\infty,\frac1t)$ onto $(-\frac1t,\infty)$. On $\mathbb{R}\setminus\{0\}$ the function $u=-\frac1x$ satisfies $Xu=x^2\cdot\frac1{x^2}=1$. So near every $x_0\ne0$ the chart $u-u(x_0)$ straightens $X$, and in this coordinate $\theta_t$ is $u\mapsto u+t$.
1. On $M=\mathbb{R}^2\setminus\{(0,0)\}$ let $X=-y\frac\partial{\partial x}+x\frac\partial{\partial y}$ and $Y=x\frac\partial{\partial x}+y\frac\partial{\partial y}$. The flow of $X$ consists of the rotations by the angle $t$, and the flow of $Y$ of the dilations by the factor $e^t$. They commute, so $[X,Y]=0$, and $X$ and $Y$ are linearly independent at every point, because the determinant of
   $(-y,x)$ and $(x,y)$ is $-(x^2+y^2)$. The map $F(\alpha,u)=(e^u\cos\alpha,e^u\sin\alpha)$ satisfies $\partial F/\partial\alpha=X\circ F$ and $\partial F/\partial u=Y\circ F$. So its local inverses, the angle and the logarithm of the distance from the origin, are coordinates with $X=\partial/\partial\alpha$ and $Y=\partial/\partial u$.
1. On $\mathbb{R}^2$ let $X=y\frac\partial{\partial x}$ and $Y=\frac{x^2}2\frac\partial{\partial y}$. Both are complete, with the flows $(x,y)\mapsto(x+ty,y)$ and $(x,y)\mapsto(x,y+\frac{tx^2}2)$. The integral curves of $X+Y$ are the solutions of $x'=y$, $y'=\frac{x^2}2$. One of them is $x(t)=12(1-t)^{-2}$, $y(t)=24(1-t)^{-3}$ for $t<1$, which is unbounded near $t=1$. So the sum of two
   complete vector fields need not be complete. By {prf:ref}`prop-lie-bracket-vector-fields`(2) $[X,Y]=-\frac{x^2}2\frac\partial{\partial x}+xy\frac\partial{\partial y}$, and this is not zero, in accordance with {prf:ref}`thm-commuting-flows-on-manifolds`(2).
:::

:::{prf:example} Bracket zero and flows that do not commute
:label: ex-commuting-fields-with-incomplete-flows

Let $M=\mathbb{C}\setminus\{0\}$, and let $X$ and $Y$ be the vector fields on $M$ with the values $\frac1{2z}$ and $\frac i{2z}$ at $z$. The derivative of the map $f\colon M\to M$, $f(z)=z^2$, at $z$ is the multiplication by $2z$. So $X$ and $Y$ are $f$-related to the vector fields with the constant values $1$ and $i$. The bracket of these is $0$, and $df_z$ is injective, so $[X,Y]=0$.

Let $\theta$ and $\eta$ be the flows of $X$ and $Y$. By {prf:ref}`prop-flows-of-related-fields`(1) $\theta_t(z)^2=z^2+t$ and $\eta_t(z)^2=z^2+it$. So $t\mapsto\theta_t(z)$ is the continuous choice of a square root of $z^2+t$ with the value $z$ at $t=0$, as long as $z^2+t$ has not reached $0$, and the same holds for $\eta$ and $z^2+it$.

Let $p=2^{1/4}e^{-3\pi i/8}$, so that $p^2=-1-i$. Along $\theta_t(p)$ for $0\le t\le2$ the square moves on a segment from $-1-i$ to $1-i$, and its argument grows from $-\frac{3\pi}4$ to $-\frac\pi4$. Along $\eta_t(\theta_2(p))$ for $0\le t\le2$ the square moves from $1-i$ to $1+i$, and its argument grows to $\frac\pi4$. So the argument of the root grows by $\frac\pi2$ altogether, and

$$
\eta_2(\theta_2(p))=2^{1/4}e^{\pi i/8}.
$$

In the other order the square moves from $-1-i$ to $-1+i$ and then to $1+i$. Its argument decreases from $-\frac{3\pi}4$ to $-\frac{5\pi}4$ and then to $-\frac{7\pi}4$. So the argument of the root decreases by $\frac\pi2$, and

$$
\theta_2(\eta_2(p))=2^{1/4}e^{-7\pi i/8}=-\eta_2(\theta_2(p)).
$$

Both sides are defined, but they are different. This does not contradict {prf:ref}`thm-commuting-vector-fields-and-flows`(c): the square of $\eta_1(p)$ is $-1$, and $\theta_2$ is not defined at this point.
:::

% history

Lie and Engel study families of analytic transformations $x'=f(x,t)$ with one parameter that
satisfy a rule of composition, which they call one-term groups. They assign an infinitesimal
transformation to such a group, and they prove that every one-term group that contains the
identity becomes a group of translations $y_n'=y_n+t$ if suitable new variables are introduced
(§11, Theorem 6, p. 49 of {cite}`LieEngel1888`). This is the straightening of a vector field near
a point where it is not zero. Before them Jacobi had treated systems of vector fields whose
brackets are zero. Samelson describes his method: one takes a small surface that is transversal to
the vectors at a point and lets the flows of the fields act on it (p. 525 of
{cite}`Samelson2001`). The proof of {prf:ref}`thm-commuting-fields-are-coordinate-fields` uses
this idea, in the form in which Spivak (Chapter 5, Theorem 14 of {cite}`Spivak1999`) and Lee
(Theorem 9.46 of {cite}`Lee2013`) present it. Lie and Engel also show that two one-term groups
commute if and only if the bracket of their infinitesimal transformations is zero (§73, Satz 4, p.
259 of {cite}`LieEngel1888`).

The smoothness of the flow on its whole domain is proved by Lang for manifolds modelled on Banach
spaces (Chapter IV, Theorem 2.6 of {cite}`Lang1999`) and by Lee (Theorem 9.12 of {cite}`Lee2013`).
Both first treat small times with the theorem on the dependence of solutions on the initial value
and then pass to all times with the group law, as on this page. The Lie derivative along a flow
was introduced for all kinds of tensor fields at once. Its history is told on
[](#sec-tensor-fields).

Lang states that the flows $\alpha$ and $\beta$ of two vector fields with bracket zero satisfy
$\alpha_t\circ\beta_s=\beta_s\circ\alpha_t$ in the sense that the two sides have the same domain
(Chapter V, Theorem 1.5, p. 120 of {cite}`Lang1999`), and Kriegl and Michor state the equation
wherever both sides are defined (32.17 of {cite}`KrieglMichor1997`). Lee remarks that both sides
can be defined and different (p. 232 of {cite}`Lee2013`), and he gives an example on
$\mathbb{R}^3$ without the third coordinate axis as an exercise (Problem 9-19 of {cite}`Lee2013`).
In his theorem he requires that one of the two sides is defined for all pairs of times in a
product of two intervals that contain $0$ (Theorem 9.44 of {cite}`Lee2013`).
{prf:ref}`ex-commuting-fields-with-incomplete-flows`, which was computed for this page, shows that
for vector fields that are not complete a condition of this kind is needed.

Prasolov proves that on a connected manifold every point is taken to every other by a
diffeomorphism that is isotopic to the identity (pp. 223–224 of {cite}`Prasolov2006`). Kriegl and
Michor prove the theorem for finitely many points and for several groups of diffeomorphisms, among
them those that preserve a volume or a symplectic form, and they refer to a book of Milnor of 1965
for the group of all diffeomorphisms with compact support (43.20, pp. 472–473 of
{cite}`KrieglMichor1997`). That book was not available for this page. The observation that the
flow of one vector field suffices for two points was found in the formal proof that is named
below.

% formalisation-note

Mathlib has integral curves but no flow of a vector field on a manifold at this commit. The theory of this page is formalised in Tau Ceti by the Tau Ceti contributors, in the folder `TauCeti/Geometry/Manifold/Flow`: the domain, the smoothness, and the group law of the flow in `Basic.lean`, related vector fields in `Related.lean` and `Diffeomorph.lean`, the charts for commuting vector fields in `Straightening.lean`, and
time-dependent vector fields in `TimeDependent.lean` and `Eulerian.lean`. The theorem on moving points is in `TauCeti/Geometry/Diffeomorphism/Diffeotopy/Homogeneity.lean` and `Configuration.lean`. The Lie derivative of a vector field along a flow was found there only for globally Lipschitz vector fields on a Banach space, in `TauCeti/Dynamics/Flow/LieBracket.lean`. The commutation of flows is proved there for the same fields. On manifolds it is proved for Hamiltonian vector fields, in the file `CommutingFlow.lean` of the folder `TauCeti/Geometry/Symplectic/Hamiltonian`.
