(sec-schauder-estimates)=
# Schauder estimates

Let $L$ be an elliptic operator of second order whose coefficients are Hölder continuous with an exponent $\alpha\in(0,1)$. The Schauder estimates bound the second derivatives of a solution of $Lu=f$ and their Hölder seminorms by the supremum of $|u|$ and the norm of $f$ in $C^{0,\alpha}$. In the simplest case they say that
$$
[D^2u]_{\alpha;\mathbb{R}^n}\le C\,[\Delta u]_{\alpha;\mathbb{R}^n}
$$
for every function $u\in C^2(\mathbb{R}^n)$ with bounded second derivatives. So the single combination $\Delta u$ of the second derivatives controls all of them. For example, the function $|x|^{2+\alpha}$ has the Laplacian $(2+\alpha)(n+\alpha)|x|^\alpha$. The corresponding statement for continuous functions is false: there are functions whose Laplacian is continuous and whose second derivatives are not bounded.

The derivatives $\partial_ku$ solve equations in divergence form with constant coefficients and a small right-hand side on small balls. So the method of [](#sec-holder-continuity-gradient) applies to them.

This page contains:

* an estimate for the seminorm of the second derivatives by their supremum on balls and half-balls ({prf:ref}`prop-second-derivative-holder`), which also shows that the second derivatives are Hölder continuous, and the estimate on $\mathbb{R}^n$ ({prf:ref}`cor-laplacian-hessian-holder`);
* the Schauder estimates in the interior ({prf:ref}`thm-interior-schauder`), at a flat boundary ({prf:ref}`thm-flat-boundary-schauder`), and on bounded sets with a boundary of class $C^{2,\alpha}$ ({prf:ref}`thm-global-schauder`);
* the convergence of sequences of solutions ({prf:ref}`cor-compactness-solutions`) and the regularity of higher order ({prf:ref}`thm-schauder-higher-regularity`);
* examples on the exponents $0<\alpha<1$, $0$, and $1$ ({prf:ref}`ex-schauder-exponents`).

**Conventions.** In this page $\Omega\subseteq\mathbb{R}^n$ is open and not empty, $0<\alpha<1$, and
$$
Lu=-\sum_{i,j=1}^na_{ij}\,\partial_{ij}u+b\cdot\nabla u+cu
$$
is an operator in non-divergence form ({prf:ref}`def-elliptic-nondivergence`) on $\Omega$ with $A(x)\xi\cdot\xi\ge\lambda|\xi|^2$ for all $x\in\Omega$ and $\xi\in\mathbb{R}^n$, where $\lambda>0$ is a constant. The Hölder spaces and seminorms are those of [](#sec-holder-spaces). We say that the coefficients are *bounded by $K$ in* $C^{0,\alpha}(\overline\Omega)$ if the norms of all functions $a_{ij}$, $b_i$, and $c$ in this space are at most $K$. The matrix of the second derivatives of $u$ is $D^2u$, its norm $|D^2u|$ is the
operator norm, and
$$
\|u\|_{2;E}=\sup_E|u|+\sup_E|\nabla u|+\sup_E|D^2u|.
$$
The notation for balls and half-balls is that of [](#sec-holder-continuity-gradient). In proofs $C$ denotes a constant that depends only on the quantities named in the statement, and that may change from one inequality to the next.

## Estimates by the supremum of the second derivatives

As in [](#sec-holder-continuity-gradient) we treat two cases at the same time. In the *interior case* let $D=B_R(z)$ and $D'=B_{R/2}(z)$ for a point $z\in\mathbb{R}^n$. In the *boundary case* let $z_n=0$, $D=B_R^+(z)$, and $D'=B_{R/2}^+(z)$, and let $F$ be the set of the points $x\in B_R(z)$ with $x_n=0$.

:::{prf:proposition} Hölder continuity of the second derivatives
:label: prop-second-derivative-holder

Let $|A(x)\xi|\le\Lambda|\xi|$ for all $x\in D$ and $\xi\in\mathbb{R}^n$, and let $A$ be $\alpha$-Hölder on $D$. Let $u\in C^2(D)$ have bounded derivatives of orders at most $2$. In the boundary case suppose moreover that $u(x)\to0$ if $x$ tends to a point of $F$. Let $g=-\sum_{i,j}a_{ij}\partial_{ij}u$ be $\alpha$-Hölder on $D$. Then $D^2u$ is $\alpha$-Hölder on $D'$, and
$$
[D^2u]_{\alpha;D'}\le C\,\Bigl(R^{-\alpha}\,\sup_D|D^2u|+[A]_{\alpha;D}\,\sup_D|D^2u|+[g]_{\alpha;D}\Bigr)
$$
with a constant $C$ that depends only on $n$, $\alpha$, $\lambda$, and $\Lambda$.
:::

:::{prf:proof}
Let $S=\sup_D|D^2u|$, $H=[A]_{\alpha;D}S+[g]_{\alpha;D}$, and $Q=R^{-\alpha}S+H$.

*Decay at one centre.* Let $z_0\in D$ and $D_r=B_r(z_0)\subseteq D$, or let $z_0\in F$ in the boundary case and $D_r=B_r^+(z_0)\subseteq D$. Let $1\le k\le n$ in the first case and $1\le k\le n-1$ in the second case. In the first case let $V=\mathbb{R}^n$, and in the second case let $V=\mathbb{R}e_n$. We claim that $w=\partial_ku$ satisfies for $0<\varrho\le r$

$$
\min_{\xi\in V}\int_{D_\varrho}|\nabla w-\xi|^2\,dx\le C\,\Bigl(\Bigl(\frac\varrho r\Bigr)^{n+2\alpha}\min_{\xi\in V}\int_{D_r}|\nabla w-\xi|^2\,dx+H^2\varrho^{n+2\alpha}\Bigr).
$$ (eq-second-derivative-decay-centre)

Let $A_0$ and $g_0$ be the values of $A$ and $g$ at $z_0$, or of their continuous extensions. On $D_r$ we have
$$
-\operatorname{div}(A_0\nabla u)=h\qquad\text{with }h=g+\sum_{i,j}\bigl(a_{ij}-a_{ij}(z_0)\bigr)\,\partial_{ij}u,
$$
and $|h-g_0|\le CH\,r^\alpha$. The function $w$ belongs to $H^1(D_r)$. For a test function $\varphi$ on $D_r$ two integrations by parts give
$$
\int_{D_r}A_0\nabla w\cdot\nabla\varphi\,dx=-\int_{D_r}A_0\nabla u\cdot\nabla\partial_k\varphi\,dx=-\int_{D_r}h\,\partial_k\varphi\,dx=-\int_{D_r}(h-g_0)\,\partial_k\varphi\,dx.
$$
By approximation this holds for all $\varphi\in H^1_0(D_r)$. In the second case $w$ vanishes on the flat boundary of $D_r$. For $\nabla u$ is Lipschitz, so it has a continuous extension to $F$, where $u=0$ and hence $\partial_ku=0$, and we can use {prf:ref}`lem-flat-boundary-zero`(2). Let $0<t\le r$, and let $v\in w+H^1_0(D_t)$ be the weak solution of $-\operatorname{div}(A_0\nabla v)=0$ in $D_t$ ({prf:ref}`thm-dirichlet-problem-nonnegative`). With $\varphi=w-v$ we get
$$
\lambda\int_{D_t}|\nabla(w-v)|^2\,dx\le\int_{D_t}|h-g_0|\,|\partial_k(w-v)|\,dx,
$$
so $\int_{D_t}|\nabla(w-v)|^2\,dx\le C\,H^2\,t^{n+2\alpha}$.
Let $\psi(t)$ be the minimum in {eq}`eq-second-derivative-decay-centre` for the radius $t$. By {prf:ref}`lem-constant-coefficient-decay` for $v$, as in the proof of {prf:ref}`lem-frozen-coefficients`, we get
$$
\psi(\varrho)\le C\,\Bigl(\frac\varrho t\Bigr)^{n+2}\psi(t)+C\,H^2\,t^{n+2\alpha}\qquad\text{for }0<\varrho\le t\le r.
$$
As $2\alpha<2$, {prf:ref}`lem-decay-iteration` with $a=n+2$ and $b=n+2\alpha$ gives {eq}`eq-second-derivative-decay-centre`.

*All centres.* For $x\in D'$ and $0<\varrho\le\frac R4$ let $E_\varrho=D\cap B_\varrho(x)$. We claim that

$$
\min_{\xi\in\mathbb{R}^n}\int_{E_\varrho}|\nabla\partial_ku-\xi|^2\,dy\le C\,Q^2\,\varrho^{n+2\alpha},
$$ (eq-second-derivative-decay-all)

for all $k$ in the interior case, and for $k\le n-1$ in the boundary case. If $B_{R/4}(x)\subseteq D$, this is {eq}`eq-second-derivative-decay-centre` for the ball $B_{R/4}(x)$, because the minimum on the right-hand side is at most $CS^2R^n$. Otherwise we are in the boundary case, and $d=x_n<\frac R4$. The point $z_0=(x',0)$ lies in $B_{R/2}(z)$. So {eq}`eq-second-derivative-decay-centre` for the half-ball $B_{R/2}^+(z_0)\subseteq D$ gives
$$
\min_{\xi\in V}\int_{B_\varrho^+(z_0)}|\nabla\partial_ku-\xi|^2\,dy\le C\,Q^2\,\varrho^{n+2\alpha}\qquad\text{for }0<\varrho\le\tfrac R2.
$$
For $d\le\varrho\le\frac R4$ we have $E_\varrho\subseteq B_{2\varrho}^+(z_0)$, and {eq}`eq-second-derivative-decay-all` follows. For $\varrho<d$ we use {eq}`eq-second-derivative-decay-centre` for the ball $B_d(x)\subseteq D$ and {eq}`eq-second-derivative-decay-all` for the radius $d$.

*Conclusion.* We have $|E_\varrho|\ge\frac12\omega_n\varrho^n$ or $E_\varrho=B_\varrho(x)$, as in the proof of {prf:ref}`thm-flat-boundary-gradient-holder`. By {eq}`eq-second-derivative-decay-all`, the Cauchy–Schwarz inequality, and {prf:ref}`lem-campanato-means`(2) the continuous function $\nabla\partial_ku$ satisfies $|\nabla\partial_ku(x)-\nabla\partial_ku(y)|\le CQ|x-y|^\alpha$ for $x,y\in D'$ with $|x-y|\le\frac R8$. Since $D'$ is convex, we get the same inequality for all $x,y\in D'$, if we divide the segment from $x$ to $y$ into $8$ equal parts. In the interior
case this is the claim. In the boundary case it remains to consider $\partial_{nn}u$. As $a_{nn}\ge\lambda$ and
$$
a_{nn}\,\partial_{nn}u=-g-\sum_{(i,j)\ne(n,n)}a_{ij}\,\partial_{ij}u,
$$
the estimate for $\partial_{nn}u$ follows from those for the other derivatives and {prf:ref}`prop-holder-space-basic`(3).
:::

:::{prf:corollary} The Laplace operator on $\mathbb{R}^n$
:label: cor-laplacian-hessian-holder

There is a constant $C$ that depends only on $n$ and $\alpha$ such that $[D^2u]_{\alpha;\mathbb{R}^n}\le C\,[\Delta u]_{\alpha;\mathbb{R}^n}$ for every function $u\in C^2(\mathbb{R}^n)$ with bounded second derivatives.
:::

:::{prf:proof}
We may assume that $\Delta u$ is $\alpha$-Hölder. On a ball $B_R$ the function $u$ has bounded derivatives of orders at most $2$. {prf:ref}`prop-second-derivative-holder` for the unit matrix $A$ and $g=-\Delta u$ gives
$$
[D^2u]_{\alpha;B_{R/2}}\le C\,\bigl(R^{-\alpha}\sup_{\mathbb{R}^n}|D^2u|+[\Delta u]_{\alpha;\mathbb{R}^n}\bigr),
$$
and we let $R\to\infty$.
:::

The second derivatives must be bounded here. The harmonic polynomial $x_1^3-3x_1x_2^2$ has the Laplacian $0$, and its second derivatives are not $\alpha$-Hölder on $\mathbb{R}^n$.

## Schauder estimates

To remove the supremum of $|D^2u|$ from the right-hand side we use the interpolation inequality and the following lemma.

:::{prf:lemma} Absorption
:label: lem-absorption

Let $0\le\theta<1$ and $m>0$. There is a constant $C$ that depends only on $\theta$ and $m$ such that the following holds. Let $r<R$, let $Z\colon[r,R]\to[0,\infty)$ be a bounded function, and let $M,N\ge0$ be numbers with
$$
Z(s)\le\theta\,Z(t)+M\,(t-s)^{-m}+N\qquad\text{for }r\le s<t\le R.
$$
Then $Z(r)\le C\,\bigl(M\,(R-r)^{-m}+N\bigr)$.
:::

:::{prf:proof}
We choose $\tau\in(0,1)$ with $\theta\tau^{-m}<1$. Let $t_0=r$ and $t_{i+1}=t_i+(1-\tau)\tau^i(R-r)$ for $i\ge0$. Then $t_i<R$ for all $i$. By induction
$$
Z(r)\le\theta^i\,Z(t_i)+\sum_{l=0}^{i-1}\theta^l\bigl(M\,(1-\tau)^{-m}\tau^{-lm}(R-r)^{-m}+N\bigr).
$$
For $i\to\infty$ the first term tends to $0$, since $Z$ is bounded, and the sums converge by the choice of $\tau$.
:::

:::{prf:theorem} Interior Schauder estimate
:label: thm-interior-schauder

Let the coefficients of $L$ be bounded by $K$ in $C^{0,\alpha}(\overline\Omega)$, let $f\in C^{0,\alpha}(\overline\Omega)$, and let $u\in C^2(\Omega)$ be a bounded function with $Lu=f$ in $\Omega$. Then $u\in C^{2,\alpha}(\Omega)$. Let $0<\delta\le1$, and let $\omega\subseteq\Omega$ be a non-empty open set whose distance from $\mathbb{R}^n\setminus\Omega$ is at least $\delta$. Then
$$
\|u\|_{C^{2,\alpha}(\overline\omega)}\le C\,\bigl(\sup_\Omega|u|+\|f\|_{C^{0,\alpha}(\overline\Omega)}\bigr)
$$
with a constant $C$ that depends only on $n$, $\alpha$, $\lambda$, $K$, and $\delta$.
:::

:::{prf:proof}
Let $U=\sup_\Omega|u|$ and $N=\|f\|_{C^{0,\alpha}(\overline\Omega)}$.

*Balls.* Let $B_R(y)$ be a ball with $R\le1$ whose closure is contained in $\Omega$. On this ball $u$ and its derivatives of orders at most $2$ are bounded. So $u$ and $\nabla u$ are Lipschitz, and $g=f-b\cdot\nabla u-cu$ is $\alpha$-Hölder with $[g]_{\alpha;B_R(y)}\le N+C\,\|u\|_{2;B_R(y)}$ ({prf:ref}`prop-holder-space-basic`(3)). By {prf:ref}`prop-second-derivative-holder` $D^2u$ is $\alpha$-Hölder on $B_{R/2}(y)$, and

$$
[D^2u]_{\alpha;B_{R/2}(y)}\le C\,\bigl(R^{-\alpha}\,\|u\|_{2;B_R(y)}+N\bigr).
$$ (eq-schauder-ball)

As every point of $\Omega$ is the centre of such a ball, $u\in C^{2,\alpha}(\Omega)$. Now let $\varepsilon\in(0,1]$. We apply {prf:ref}`cor-holder-interpolation` with $j=k=2$ and $\alpha'=\frac\alpha2$ to the function $x\mapsto u(y+Rx)$ on the unit ball. Since $R\le1$, this gives

$$
\|u\|_{2;B_R(y)}\le\varepsilon\,R^\alpha\,[D^2u]_{\alpha;B_R(y)}+C_\varepsilon\,R^{-2}\,U.
$$ (eq-schauder-interpolation-ball)

*Absorption.* Let $x\in\omega$, and for $0<s<\delta$ let $Z(s)=[D^2u]_{\alpha;B_s(x)}$. Let $\frac\delta4\le s<t\le\frac\delta2$ and $R=\frac12(t-s)$. For $y\in B_s(x)$ the closure of $B_R(y)$ is contained in $B_t(x)$. For $y,y'\in B_s(x)$ with $|y-y'|<\frac R2$ the number $|D^2u(y)-D^2u(y')|$ is bounded by {eq}`eq-schauder-ball` and {eq}`eq-schauder-interpolation-ball`, and for $|y-y'|\ge\frac R2$ it is at most $2\sup_{B_s(x)}|D^2u|\le2\,(2/R)^\alpha|y-y'|^\alpha\sup_{B_s(x)}|D^2u|$, which is bounded by {eq}`eq-schauder-interpolation-ball`. We get
$$
Z(s)\le C_1\,\varepsilon\,Z(t)+C_\varepsilon\,(t-s)^{-2-\alpha}\,U+C\,N,
$$
where $C_1$ does not depend on $\varepsilon$. We choose $\varepsilon$ with $C_1\varepsilon\le\frac12$. The function $Z$ is bounded on $[\frac\delta4,\frac\delta2]$, because the closure of $B_{\delta/2}(x)$ is a compact subset of $\Omega$. So {prf:ref}`lem-absorption` gives $Z(\frac\delta4)\le C(U+N)$, and with {eq}`eq-schauder-interpolation-ball` for the ball $B_{\delta/8}(x)$ we get $|\partial^\beta u(x)|\le C(U+N)$ for $|\beta|\le2$. For $x,y\in\omega$ with $|x-y|\ge\frac\delta4$ the Hölder inequality for $D^2u$ follows from the bound for $|D^2u|$.
:::

:::{prf:theorem} Schauder estimate at a flat boundary
:label: thm-flat-boundary-schauder

Let $0<r<R\le1$, let the coefficients of $L$ on $B_R^+$ be bounded by $K$ in $C^{0,\alpha}(\overline{B_R^+})$, and let $f\in C^{0,\alpha}(\overline{B_R^+})$. Let $u\in C^2(B_R^+)$ have bounded derivatives of orders at most $2$, let $Lu=f$ in $B_R^+$, and let $u(x)\to0$ if $x$ tends to a point of $B_R$ with $x_n=0$. Then $u\in C^{2,\alpha}(\overline{B_r^+})$, and
$$
\|u\|_{C^{2,\alpha}(\overline{B_r^+})}\le C\,\bigl(\sup_{B_R^+}|u|+\|f\|_{C^{0,\alpha}(\overline{B_R^+})}\bigr)
$$
with a constant $C$ that depends only on $n$, $\alpha$, $\lambda$, $K$, $r$, and $R$.
:::

:::{prf:proof}
The inequalities {eq}`eq-schauder-ball` and {eq}`eq-schauder-interpolation-ball` in the proof of {prf:ref}`thm-interior-schauder` hold in the same form for half-balls $B_\varrho^+(z)\subseteq B_R^+$ with $z_n=0$ in place of balls, with $B_{\varrho/2}^+(z)$ on the left-hand side of {eq}`eq-schauder-ball`. For we can use the boundary case of {prf:ref}`prop-second-derivative-holder`, and {prf:ref}`cor-holder-interpolation` for the convex set $B_1^+$. It follows that $[D^2u]_{\alpha;B_s^+}$ is finite for $s<R$: a finite number of the sets $B_{\varrho/2}^+(z)$ and of balls on which {eq}`eq-schauder-ball` holds
covers $B_s^+$, and there is $\delta>0$ such that any two points of $B_s^+$ with a distance less than $\delta$ lie in one of these sets.

Let $r\le s<t<R$ and $\varrho=\frac18(t-s)$. For $y\in B_s^+$ with $y_n>\varrho$ we use {eq}`eq-schauder-ball` and {eq}`eq-schauder-interpolation-ball` for the ball $B_\varrho(y)$, whose closure is contained in $B_t^+$. If $y_n\le\varrho$, then all points of $B_s^+$ whose distance from $y$ is less than $\varrho$ belong to $B_{2\varrho}^+(z)$ for $z=(y',0)$, and we use the inequalities for the half-ball $B_{4\varrho}^+(z)\subseteq B_t^+$. The rest of the proof is that of {prf:ref}`thm-interior-schauder`, with {prf:ref}`lem-absorption` for $Z(s)=[D^2u]_{\alpha;B_s^+}$ on the interval from $r$ to
$\frac12(r+R)$. This bounds $[D^2u]_{\alpha;B_r^+}$, and {eq}`eq-schauder-interpolation-ball` for the half-ball $B_r^+$ then bounds $\|u\|_{2;B_r^+}$.
:::

:::{prf:theorem} Global Schauder estimate
:label: thm-global-schauder

Let $\Omega$ be bounded with a boundary of class $C^{2,\alpha}$, let the coefficients of $L$ be bounded by $K$ in $C^{0,\alpha}(\overline\Omega)$, and let $f\in C^{0,\alpha}(\overline\Omega)$ and $g\in C^{2,\alpha}(\overline\Omega)$. Let $u\in C^2(\Omega)$ have bounded derivatives of orders at most $2$, and suppose that $Lu=f$ in $\Omega$ and that $u=g$ on $\partial\Omega$ for the continuous extensions. Then $u\in C^{2,\alpha}(\overline\Omega)$, and
$$
\|u\|_{C^{2,\alpha}(\overline\Omega)}\le C\,\bigl(\sup_\Omega|u|+\|f\|_{C^{0,\alpha}(\overline\Omega)}+\|g\|_{C^{2,\alpha}(\overline\Omega)}\bigr)
$$
with a constant $C$ that depends only on $\Omega$, $\alpha$, $\lambda$, and $K$. If $c\ge0$, this holds without the term $\sup_\Omega|u|$.
:::

:::{prf:proof}
As $\Omega$ is a bounded Lipschitz domain, $u$ and $\nabla u$ are Lipschitz ({prf:ref}`prop-holder-space-lipschitz`(1)). By {prf:ref}`prop-holder-space-basic`(3) the norm of $Lg$ in $C^{0,\alpha}(\overline\Omega)$ is at most $C\|g\|_{C^{2,\alpha}(\overline\Omega)}$. We replace $u$ by $u-g$ and $f$ by $f-Lg$, and we assume that $g=0$. Let $M=\sup_\Omega|u|+\|f\|_{C^{0,\alpha}(\overline\Omega)}$.

Let $a\in\partial\Omega$, let $\Phi\colon B_R\to N$ be the map of {prf:ref}`lem-holder-boundary-flattening` for $k=2$, where we may take $R\le1$, and let $\Psi=\Phi^{-1}$ and $\tilde u=u\circ\Phi$ on $B_R^+$. From $u=\tilde u\circ\Psi$ and the chain rule

$$
\partial_iu=\sum_k(\partial_k\tilde u\circ\Psi)\,\partial_i\Psi_k,\qquad\partial_{ij}u=\sum_{k,l}(\partial_{kl}\tilde u\circ\Psi)\,\partial_i\Psi_k\,\partial_j\Psi_l+\sum_k(\partial_k\tilde u\circ\Psi)\,\partial_{ij}\Psi_k
$$ (eq-flattening-second-derivatives)

we see that $\tilde L\tilde u=f\circ\Phi$ in $B_R^+$, where $\tilde L$ is the operator with the coefficients
$$
\tilde A=\bigl(D\Psi\,A\,(D\Psi)^{\mathsf T}\bigr)\circ\Phi,\qquad\tilde b_k=\Bigl(b\cdot\nabla\Psi_k-\sum_{i,j}a_{ij}\,\partial_{ij}\Psi_k\Bigr)\circ\Phi,\qquad\tilde c=c\circ\Phi.
$$
By {prf:ref}`lem-holder-boundary-flattening` $\Phi$ is Lipschitz, and the derivatives of $\Psi$ of the orders $1$ and $2$ are bounded and $\alpha$-Hölder. So these coefficients are bounded in $C^{0,\alpha}(\overline{B_R^+})$ by a constant, and $\tilde A\xi\cdot\xi\ge\lambda|(D\Psi)^{\mathsf T}\xi|^2\ge\tilde\lambda|\xi|^2$ with a constant $\tilde\lambda>0$. The function $\tilde u$ has bounded derivatives of orders at most $2$, and it tends to $0$ at the flat boundary. By {prf:ref}`thm-flat-boundary-schauder` the norm of $\tilde u$ in $C^{2,\alpha}(\overline{B_{R/2}^+})$ is at most $CM$. By {eq}`eq-flattening-second-derivatives` the derivatives of $u$ of orders
at most $2$ are bounded by $CM$ on $\Omega\cap\Phi(B_{R/2})$, and $D^2u$ is $\alpha$-Hölder there with a constant $CM$. As in the proof of {prf:ref}`thm-global-gradient-holder` we cover $\overline\Omega$ by $\Omega$ and finitely many of the sets $\Phi(B_{R/2})$, use {prf:ref}`thm-interior-schauder` away from the boundary, and get the estimate.

If $c\ge0$, then $\sup_\Omega|u|\le\sup_\Omega|g|+C\sup_\Omega|f|$ by {prf:ref}`thm-classical-supremum-bound`(2).
:::

## Consequences

:::{prf:corollary} Sequences of solutions
:label: cor-compactness-solutions

For $i\ge1$ let $L_i$ be an operator as in the conventions with the same $\lambda$ whose coefficients are bounded by $K$ in $C^{0,\alpha}(\overline\Omega)$. Let $(u_i)$ be a sequence in $C^2(\Omega)$ with $|u_i|\le M$, and let the norms of the functions $f_i=L_iu_i$ in $C^{0,\alpha}(\overline\Omega)$ be at most $M$. Then a subsequence of $(u_i)$ converges to a function $u\in C^{2,\alpha}(\Omega)$ such that the derivatives of orders at most $2$ converge uniformly on every compact subset of $\Omega$. If the coefficients of
$L_i$ converge pointwise to those of $L$ and $f_i\to f$ pointwise, then $Lu=f$ in $\Omega$.
:::

:::{prf:proof}
Let $B$ be a ball whose closure is contained in $\Omega$. By {prf:ref}`thm-interior-schauder` the sequence $(u_i)$ is bounded in $C^{2,\alpha}(\overline B)$. By {prf:ref}`thm-holder-compact-inclusion` a subsequence converges in $C^{2,\alpha/2}(\overline B)$ to an element of $C^{2,\alpha}(\overline B)$. We cover $\Omega$ by countably many such balls and choose a diagonal sequence. The last claim is clear.
:::

:::{prf:theorem} Regularity of higher order
:label: thm-schauder-higher-regularity

Let $k\ge0$, let the functions $a_{ij}$, $b_i$, $c$, and $f$ belong to $C^{k,\alpha}(\Omega)$, and let $u\in C^2(\Omega)$ satisfy $Lu=f$ in $\Omega$. Then $u\in C^{k+2,\alpha}(\Omega)$. In particular $u$ is infinitely differentiable if the coefficients and $f$ are.
:::

:::{prf:proof}
For $k=0$ this is {prf:ref}`thm-interior-schauder` on balls.

*The case $k=1$.* Let $B$ be a ball whose closure is contained in $\Omega$, and let $B'$ be a larger concentric ball with the same property. Let $1\le l\le n$, let $h\ne0$ be a number whose modulus is less than the difference of the radii, and let $D_l^hv(x)=\frac1h\bigl(v(x+he_l)-v(x)\bigr)$. The difference of the equations at $x+he_l$ and at $x\in B$ is
$$
L(D_l^hu)=D_l^hf+\sum_{i,j}(D_l^ha_{ij})\,\partial_{ij}u(\cdot+he_l)-(D_l^hb)\cdot\nabla u(\cdot+he_l)-(D_l^hc)\,u(\cdot+he_l).
$$
A function $v\in C^{1,\alpha}(\overline{B'})$ satisfies $D_l^hv(x)=\int_0^1\partial_lv(x+the_l)\,dt$ on $B$. So the functions $D_l^hv$ are bounded in $C^{0,\alpha}(\overline B)$ by a constant that does not depend on $h$. By the case $k=0$ we have $u\in C^{2,\alpha}(\overline{B'})$. So the right-hand side of the equation is bounded in $C^{0,\alpha}(\overline B)$ by a constant that does not depend on $h$, and so are the functions $D_l^hu$. Let $B''$ be a smaller concentric ball. By {prf:ref}`thm-interior-schauder` the functions $D_l^hu$ are
bounded in $C^{2,\alpha}(\overline{B''})$, and by {prf:ref}`thm-holder-compact-inclusion` a sequence of them with $h\to0$ converges in $C^2$ to an element of $C^{2,\alpha}(\overline{B''})$. The limit is $\partial_lu$. So $u\in C^{3,\alpha}(\Omega)$.

*The case $k\ge2$.* Suppose that the theorem holds for $k-1$. Then $u\in C^{k+1,\alpha}(\Omega)$. We differentiate the equation and get
$$
L(\partial_lu)=\partial_lf+\sum_{i,j}(\partial_la_{ij})\,\partial_{ij}u-(\partial_lb)\cdot\nabla u-(\partial_lc)\,u.
$$
The right-hand side belongs to $C^{k-1,\alpha}(\Omega)$. By the theorem for $k-1$ we have $\partial_lu\in C^{k+1,\alpha}(\Omega)$ for all $l$, so $u\in C^{k+2,\alpha}(\Omega)$.
:::

:::{prf:example} The exponents
:label: ex-schauder-exponents

1. Let $0<\alpha<1$ and $u(x)=|x|^{2+\alpha}$. Then $\Delta u=(2+\alpha)(n+\alpha)|x|^\alpha$ is $\alpha$-Hölder on $\mathbb{R}^n$, and $\partial_{11}u(te_1)=(2+\alpha)(1+\alpha)|t|^\alpha$. So $D^2u$ is not Hölder with a larger exponent near $0$.
1. (The exponent $0$.) Let $n\ge2$, and for $0<|x|<\frac12$ let $\ell(x)=\sqrt{-\log|x|}$. For a function $h$ of $|x|$ let $\dot h=|x|\,h'(|x|)$. If $P$ is a harmonic polynomial that is homogeneous of degree $m$, then $x\cdot\nabla P=mP$, and for $x\ne0$
   $$
   \Delta(Ph)=\frac P{|x|^2}\,\bigl(\ddot h+(n+2m-2)\,\dot h\bigr).
   $$
   Let $u=(x_1^2-x_2^2)\,\ell$ with $u(0)=0$. As $\dot\ell=-\frac1{2\ell}$ and $\ddot\ell=-\frac1{4\ell^3}$, we get
   $$
   \Delta u=-\frac{x_1^2-x_2^2}{|x|^2}\,\Bigl(\frac{n+2}{2\ell}+\frac1{4\ell^3}\Bigr)=:f\qquad\text{for }x\ne0.
   $$
   With $f(0)=0$ the function $f$ is continuous on $B_{1/2}$. But $\partial_{11}u(te_2)=2\ell(te_2)+\frac1{2\ell(te_2)}$ is not bounded for $t\to0$. Moreover, no function $v\in C^2(B_\varrho)$ with $0<\varrho\le\frac12$ satisfies $\Delta v=f$. For $u$ is continuously differentiable with $|\nabla u(x)|\le C|x|\,\ell(x)$, and integration by parts outside small balls about $0$ shows that $\Delta u=f$ weakly in $B_{1/2}$. So $v-u$ would be weakly harmonic, hence equal to a harmonic function ({prf:ref}`thm-weyl-lemma`), and $u$ would belong to $C^2(B_\varrho)$.
1. (The exponent $1$.) Let $n\ge2$ and $u=(x_1^3-3x_1x_2^2)\log|x|$ with $u(0)=0$. By the formula in (2) with $m=3$ we have $\Delta u=(n+4)\,\frac{x_1^3-3x_1x_2^2}{|x|^2}$ for $x\ne0$. This function is homogeneous of degree $1$ and continuously differentiable for $x\ne0$, so it is Lipschitz on $\mathbb{R}^n$. The function $u$ belongs to $C^2(\mathbb{R}^n)$. But $\partial_{11}u(te_1)=6t\log t+5t$ for $t>0$, so $D^2u$ is not Lipschitz near $0$.

:::

% history

Hölder's condition appeared in 1882 in the study of the potential of a volume, where it ensures
that the second derivatives exist {cite:p}`Hoelder1882`. In 1932 Hopf showed that every solution
with continuous second derivatives of an equation with Hölder continuous coefficients has Hölder
continuous second derivatives, with the same exponent, and he obtained the regularity of higher
order {cite:p}`Hopf1932Character`. He passes from constant to variable coefficients by a
decomposition that Korn had used for another purpose.

Schauder published the estimates that bear his name in 1934, in the interior and up to the
boundary, together with their application to the Dirichlet problem {cite:p}`Schauder1934`. In the
interior estimate he supposes that the coefficients are Hölder with a somewhat larger exponent
than the second derivatives. According to the notes in the book of Gilbarg and Trudinger,
Caccioppoli had stated similar results at about the same time without giving the details.

These proofs rest on potential theory. In 1963 Campanato characterised Hölder functions by their
mean oscillation {cite:p}`Campanato1963`. In the book of Gilbarg and Trudinger, whose statements
this page follows, it is noted that his approach gives the estimates without potentials
{cite:p}`GilbargTrudinger2001`. The proofs on this page follow this approach.

% formalisation-note

The results are formalised in Tau Ceti (by the Tau Ceti contributors), in the folder `TauCeti/Analysis/PDE/Regularity/Hessian/Schauder`. The estimate for the Laplace operator on $\mathbb{R}^n$ is in `Laplacian.lean`, the interior estimate in `Scaled.lean`, the regularity of solutions in `Regularity.lean`, the estimates at a flat boundary in the folder `FlatBoundary`, and the global estimate in `BoundaryValues.lean`. The examples are in `Sharpness.lean` and `ContinuousData.lean`. In Tau Ceti the operator is written with the opposite sign of the terms of second order.
