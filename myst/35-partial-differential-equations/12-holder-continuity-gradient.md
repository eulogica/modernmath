(sec-holder-continuity-gradient)=
# Hölder continuity of the gradient

If the coefficients of an elliptic equation in divergence form are only bounded and measurable, then the weak solutions are Hölder continuous, but in general they are not differentiable. If the leading coefficients are Hölder continuous with an exponent $\alpha$, then the gradient of every weak solution is Hölder continuous with the same exponent. For example, let $a(x)=1+|x|^\alpha$ on $(-1,1)$. The function $u(x)=\int_0^x\frac{dt}{a(t)}$ satisfies $-(au')'=0$, and its derivative $1/a$ is Hölder with exponent $\alpha$ and with
no larger exponent.

The proof compares the solution on small balls with solutions of the equation in which the leading coefficients are replaced by their values at the centre. For constant coefficients the oscillation of the gradient decays faster than required. The difference of the two solutions is small, because the coefficients change little on a small ball. So the mean oscillation of the gradient on a ball of radius $r$ is at most a multiple of $r^\alpha$, and Campanato's theorem applies. The same method works in half-balls and gives the regularity up to the
boundary.

This page contains:

* the decay of the gradient for equations with constant coefficients ({prf:ref}`lem-constant-coefficient-decay`) and for equations with Hölder coefficients ({prf:ref}`lem-frozen-coefficients` and {prf:ref}`prop-gradient-decay`);
* the Hölder continuity of the gradient in the interior ({prf:ref}`thm-interior-gradient-holder`) and at a flat boundary ({prf:ref}`thm-flat-boundary-gradient-holder`);
* open sets with a boundary of class $C^{k,\alpha}$ ({prf:ref}`def-boundary-class-ck-alpha`), the regularity up to such a boundary for $k=1$, and the solution of the Dirichlet problem in $C^{1,\alpha}(\overline\Omega)$ ({prf:ref}`thm-global-gradient-holder`);
* examples on the exponent and on continuous data ({prf:ref}`ex-gradient-exponent` and {prf:ref}`ex-gradient-continuous-data`).

**Conventions.** The conventions of [](#sec-holder-continuity-weak-solutions) and [](#sec-holder-spaces) are in force. So $L$ is a uniformly elliptic operator in divergence form with coefficients $A$, $b$, and $c$ and constants $\lambda$, $\Lambda$, $\beta$, and $\gamma$, and $\Omega\subseteq\mathbb{R}^n$ is open and not empty. The seminorm $[A]_{\alpha;E}$ is taken for the operator norm of matrices. We write $x=(x',x_n)$ with $x'\in\mathbb{R}^{n-1}$, $B_R=B_R(0)$, and $e_n$ for the last vector of the standard basis. For a point $z$ with $z_n=0$ let
$$
B_R^+(z)=\{x\in B_R(z):x_n>0\},\qquad B_R^+=B_R^+(0).
$$
As in [](#sec-boundary-regularity), a function $u\in H^1(B_R^+(z))$ *vanishes on the flat boundary* if $\eta u\in H^1_0(B_R^+(z))$ for all $\eta\in C_c^\infty(B_R(z))$. In this page $0<\alpha<1$, and $q<\infty$ is a number with $q\ge2$ and $q\ge\frac n{1-\alpha}$. On sets of finite measure this includes all bounded functions $f$. In proofs $C$ denotes a constant that depends only on the quantities named in the statement, and that may change from one inequality to the next.

## Constant coefficients

:::{prf:lemma} Functions that vanish on the flat boundary
:label: lem-flat-boundary-zero

Let $u\in H^1(B_R^+)$.

1. If $u$ vanishes on the flat boundary, then its extension $\overline u$ by zero to $B_R$ belongs to $H^1(B_R)$, the gradient of $\overline u$ is the extension of $\nabla u$ by zero, and $\|u\|_{L^2(B_R^+)}\le2^{n+2}R\,\|\nabla u\|_{L^2(B_R^+)}$.
1. Let $u$ be equal almost everywhere to a continuous function $v$ on $B_R^+\cup F$, where $F=\{x\in B_R:x_n=0\}$. Then $u$ vanishes on the flat boundary if and only if $v=0$ on $F$.

:::

:::{prf:proof}
(1) Let $\varphi$ be a test function on $B_R$, and let $\eta\in C_c^\infty(B_R)$ be equal to $1$ on a neighbourhood of the support of $\varphi$. By {prf:ref}`prop-sobolev-zero-boundary`(1) the extension of $\eta u$ by zero is weakly differentiable, and its gradient is the extension of $\nabla(\eta u)$. So
$$
\int_{B_R}\overline u\,\partial_i\varphi\,dx=\int_{B_R^+}\eta u\,\partial_i\varphi\,dx=-\int_{B_R^+}\partial_i(\eta u)\,\varphi\,dx=-\int_{B_R^+}(\partial_iu)\,\varphi\,dx.
$$
The mean of $\overline u$ over the set $S=\{x\in B_R:x_n<0\}$ is $0$, and $|S|=\frac12\omega_nR^n$. So the inequality is {prf:ref}`thm-poincare-wirtinger-inequality` for $\overline u$ and $S$ on $B_R$.

(2) Let $v=0$ on $F$, and let $\eta\in C_c^\infty(B_R)$. The function $\eta v$, with the value $0$ at the points of $\partial B_R$, is continuous on the closure of $B_R^+$ and vanishes on the boundary of $B_R^+$. So $\eta u\in H^1_0(B_R^+)$ by {prf:ref}`prop-continuous-zero-boundary`, whose proof holds for $n=1$ too. Conversely, let $u$ vanish on the flat boundary, and let $\varphi\in C_c^\infty(B_R)$. Let $\theta\colon\mathbb{R}\to[0,1]$ be infinitely differentiable with $\theta(t)=1$ for $t\le0$ and $\theta(t)=0$ for $t\ge1$. For $\varepsilon>0$ we use (1) for the test
function $\varphi(x)\,\theta(x_n/\varepsilon)$:
$$
\int_{B_R^+}v\,\Bigl(\theta\bigl(\tfrac{x_n}\varepsilon\bigr)\,\partial_n\varphi+\tfrac1\varepsilon\,\theta'\bigl(\tfrac{x_n}\varepsilon\bigr)\,\varphi\Bigr)dx=-\int_{B_R^+}(\partial_nu)\,\theta\bigl(\tfrac{x_n}\varepsilon\bigr)\,\varphi\,dx.
$$
For $\varepsilon\to0$ the right-hand side and the first term on the left tend to $0$. As $v\varphi$ is continuous on $B_R^+\cup F$ and vanishes outside a compact subset, and as $\int_0^1\theta'\,dt=-1$, the second term tends to $-\int_{\mathbb{R}^{n-1}}v(x',0)\,\varphi(x',0)\,dx'$. So this integral is $0$ for every $\varphi$, and $v=0$ on $F$.
:::

We treat balls and half-balls at the same time. In the following statements one of two cases holds.
* *Interior case.* We have $D=B_R(z)$ for a point $z\in\mathbb{R}^n$, and $V=\mathbb{R}^n$.
* *Boundary case.* We have $D=B_R^+(z)$ for a point $z$ with $z_n=0$, and $V=\mathbb{R}e_n$. All solutions on $D$ are supposed to vanish on the flat boundary.

In both cases let $D_\varrho=D\cap B_\varrho(z)$ for $0<\varrho\le R$. For a square integrable vector field $G$ on $D_\varrho$ the minimum of $\int_{D_\varrho}|G-\xi|^2\,dx$ over $\xi\in V$ is attained for one vector $\xi$, the orthogonal projection of the mean of $G$ onto $V$.

:::{prf:lemma} Decay for constant coefficients
:label: lem-constant-coefficient-decay

Let $A_0$ be a constant matrix with $A_0\xi\cdot\xi\ge\lambda|\xi|^2$ and $|A_0\xi|\le\Lambda|\xi|$ for all $\xi\in\mathbb{R}^n$, and let $v\in H^1(D)$ be a weak solution of $-\operatorname{div}(A_0\nabla v)=0$ in $D$. Then for $0<\varrho\le R$
$$
\begin{aligned}
\int_{D_\varrho}|\nabla v|^2\,dx&\le C\,\Bigl(\frac\varrho R\Bigr)^n\int_D|\nabla v|^2\,dx,\\
\min_{\xi\in V}\int_{D_\varrho}|\nabla v-\xi|^2\,dx&\le C\,\Bigl(\frac\varrho R\Bigr)^{n+2}\min_{\xi\in V}\int_D|\nabla v-\xi|^2\,dx,
\end{aligned}
$$
with a constant $C$ that depends only on $n$, $\lambda$, and $\Lambda$.
:::

:::{prf:proof}
By a translation and a dilation we may assume that $z=0$ and $R=1$. For $\varrho\ge\frac12$ the inequalities hold with $C=2^{n+2}$, because the left-hand sides are nondecreasing in $\varrho$. Let $\varrho<\frac12$.

Let $\xi\in V$, and let $v_1(x)=v(x)-\xi\cdot x-m$, where $m$ is the mean of $v-\xi\cdot x$ over $D$ in the interior case, and $m=0$ in the boundary case. The function $v_1$ is a weak solution of the same equation, because $A_0$ is constant. In the boundary case $\xi\cdot x$ is a multiple of $x_n$, so $v_1$ vanishes on the flat boundary by {prf:ref}`lem-flat-boundary-zero`(2). By {prf:ref}`thm-interior-higher-regularity` or {prf:ref}`thm-flat-boundary-regularity` the norm of $v_1$ in $H^k(D_{1/2})$ is at most
$C\|v_1\|_{L^2(D)}$ for each fixed $k$. We take $k>\frac n2+3$. By {prf:ref}`thm-sobolev-embeddings-higher-order`(3) $v_1$ is twice continuously differentiable on $D_{1/2}$, its derivatives of orders at most $2$ have continuous extensions to $\overline{D_{1/2}}$, and
$$
\sup_{D_{1/2}}\bigl(|\nabla v_1|+|D^2v_1|\bigr)\le C\,\|v_1\|_{L^2(D)}\le C\,\Bigl(\int_D|\nabla v-\xi|^2\,dx\Bigr)^{1/2}.
$$
The last inequality is {prf:ref}`thm-poincare-wirtinger-inequality` in the interior case and {prf:ref}`lem-flat-boundary-zero`(1) in the boundary case.

For $\xi=0$ the bound for $|\nabla v_1|=|\nabla v|$ gives the first claim, since $|D_\varrho|\le\omega_n\varrho^n$. Now let $\xi$ be the vector for which the minimum over $D$ is attained. We have $D^2v=D^2v_1$. The value $\nabla v(0)$ of the continuous extension belongs to $V$: in the boundary case $v=0$ at the points of $B_{1/2}$ with $x_n=0$ by {prf:ref}`lem-flat-boundary-zero`(2), so the derivatives of $v$ in the directions of $e_1,\dots,e_{n-1}$ vanish there. As $|\nabla v(x)-\nabla v(0)|\le C\varrho\sup_{D_{1/2}}|D^2v_1|$ for $x\in D_\varrho$, the second claim follows.
:::

## Hölder continuous coefficients

:::{prf:lemma} Comparison with constant coefficients
:label: lem-frozen-coefficients

Let $R\le1$, and let the coefficients of $L$ on $D$ satisfy $[A]_{\alpha;D}\le K$, $\beta\le K$, and $\gamma\le K$. Let $f\in L^q(D)$, let $F$ be an $\alpha$-Hölder vector field on $D$, and let $u\in H^1(D)$ be a bounded weak solution of $Lu=f+\operatorname{div}F$ in $D$. Let
$$
\begin{aligned}
N&=\sup_D|u|+\|f\|_{L^q(D)}+[F]_{\alpha;D},\\
\varphi(\varrho)&=\int_{D_\varrho}|\nabla u|^2\,dx,\qquad\psi(\varrho)=\min_{\xi\in V}\int_{D_\varrho}|\nabla u-\xi|^2\,dx.
\end{aligned}
$$
Then for $0<\varrho\le r\le R$
$$
\begin{aligned}
\varphi(\varrho)&\le C\,\Bigl(\Bigl(\Bigl(\frac\varrho r\Bigr)^n+r^{2\alpha}\Bigr)\varphi(r)+N^2\,r^{n+2\alpha}\Bigr),\\
\psi(\varrho)&\le C\,\Bigl(\Bigl(\frac\varrho r\Bigr)^{n+2}\psi(r)+r^{2\alpha}\,\varphi(r)+N^2\,r^{n+2\alpha}\Bigr),
\end{aligned}
$$
with a constant $C$ that depends only on $n$, $\alpha$, $q$, $\lambda$, $\Lambda$, and $K$.
:::

:::{prf:proof}
Let $A_0=A(z)$ and $F_0=F(z)$ be the values of the continuous extensions, and let $v\in u+H^1_0(D_r)$ be the weak solution of $-\operatorname{div}(A_0\nabla v)=0$ in $D_r$ ({prf:ref}`thm-dirichlet-problem-nonnegative`). In the boundary case $u$ vanishes on the flat boundary of $D_r$ by {prf:ref}`lem-tangential-difference-quotients`(1), and so does $v$. Let $w=u-v\in H^1_0(D_r)$ and $g=f-b\cdot\nabla u-cu$. We use the equations for $v$ and $u$ with the function $w$, and $\int_{D_r}F_0\cdot\nabla w\,dx=0$. This gives
$$
\begin{aligned}
\lambda\int_{D_r}|\nabla w|^2\,dx&\le\int_{D_r}A_0\nabla w\cdot\nabla w\,dx=\int_{D_r}A_0\nabla u\cdot\nabla w\,dx\\
&=\int_{D_r}(A_0-A)\nabla u\cdot\nabla w\,dx+\int_{D_r}\bigl(gw-(F-F_0)\cdot\nabla w\bigr)\,dx.
\end{aligned}
$$
On $D_r$ we have $|A-A_0|\le Kr^\alpha$ and $|F-F_0|\le Nr^\alpha$, and $\|w\|_{L^2(D_r)}\le2r\|\nabla w\|_{L^2(D_r)}$ by {prf:ref}`thm-poincare-inequality`. So
$$
\int_{D_r}|\nabla w|^2\,dx\le C\,\Bigl(r^{2\alpha}\,\varphi(r)+N^2\,r^{n+2\alpha}+r^2\int_{D_r}g^2\,dx\Bigr).
$$
By Hölder's inequality $\int_{D_r}f^2\,dx\le CN^2r^{n-2n/q}$, and $2-\frac{2n}q\ge2\alpha$ by the choice of $q$. As $r\le1$, we get $r^2\int_{D_r}g^2\,dx\le C\bigl(N^2r^{n+2\alpha}+r^2\varphi(r)\bigr)$, and hence

$$
\int_{D_r}|\nabla w|^2\,dx\le C\,\bigl(r^{2\alpha}\,\varphi(r)+N^2\,r^{n+2\alpha}\bigr).
$$ (eq-frozen-coefficient-error)

By {prf:ref}`lem-constant-coefficient-decay` for $v$ on $D_r$
$$
\varphi(\varrho)\le2\int_{D_\varrho}|\nabla v|^2\,dx+2\int_{D_r}|\nabla w|^2\,dx\le C\,\Bigl(\frac\varrho r\Bigr)^n\int_{D_r}|\nabla v|^2\,dx+2\int_{D_r}|\nabla w|^2\,dx,
$$
and $\int_{D_r}|\nabla v|^2\,dx\le2\varphi(r)+2\int_{D_r}|\nabla w|^2\,dx$. With {eq}`eq-frozen-coefficient-error` this proves the first inequality. The second one is proved in the same way with the second inequality of {prf:ref}`lem-constant-coefficient-decay`, because for a fixed $\xi\in V$ we have $|\nabla u-\xi|^2\le2|\nabla v-\xi|^2+2|\nabla w|^2$ and $|\nabla v-\xi|^2\le2|\nabla u-\xi|^2+2|\nabla w|^2$.
:::

:::{prf:proposition} Decay for Hölder continuous coefficients
:label: prop-gradient-decay

In the situation of {prf:ref}`lem-frozen-coefficients` let $P\ge N$ be a number with $\varphi(R)\le P^2R^n$ and $\psi(R)\le P^2R^{n+2\alpha}$. Then for $0<\varrho\le R$
$$
\varphi(\varrho)\le C\,P^2\,\varrho^n\qquad\text{and}\qquad\psi(\varrho)\le C\,P^2\,\varrho^{n+2\alpha}
$$
with a constant $C$ that depends only on $n$, $\alpha$, $q$, $\lambda$, $\Lambda$, and $K$, and not on $R\le1$.
:::

:::{prf:proof}
The functions $\varphi$ and $\psi$ are nondecreasing. We use {prf:ref}`lem-decay-iteration` three times.

*Step 1. We have $\varphi(\varrho)\le CP^2\varrho^{n-\alpha}$.* Let $\varepsilon_0$ be the number that belongs to $a=n$, $b=n-\alpha$, and the constant $C$ in the first inequality of {prf:ref}`lem-frozen-coefficients`, and let $\varrho_0\in(0,1]$ satisfy $\varrho_0^{2\alpha}\le\varepsilon_0$. For $r\le R_1=\min(R,\varrho_0)$ the hypothesis of {prf:ref}`lem-decay-iteration` holds with $M=CN^2$, because $r^{n+2\alpha}\le r^{n-\alpha}$. So for $0<\varrho\le R_1$
$$
\varphi(\varrho)\le C\,\Bigl(\Bigl(\frac\varrho{R_1}\Bigr)^{n-\alpha}\varphi(R_1)+N^2\,\varrho^{n-\alpha}\Bigr)\le C\,P^2\,\varrho^{n-\alpha},
$$
since $\varphi(R_1)\le P^2R^n\le CP^2R_1^{n-\alpha}$. If $R_1<\varrho\le R$, then $\varrho>\varrho_0$, and the claim is clear.

*Step 2. We have $\psi(\varrho)\le CP^2\varrho^{n+\alpha}$ and $\varphi(\varrho)\le CP^2\varrho^n$.* By Step 1 and the second inequality of {prf:ref}`lem-frozen-coefficients`
$$
\psi(\varrho)\le C\,\Bigl(\frac\varrho r\Bigr)^{n+2}\psi(r)+C\,P^2\,r^{n+\alpha}\qquad\text{for }0<\varrho\le r\le R,
$$
so the first claim follows from {prf:ref}`lem-decay-iteration` with $a=n+2$ and $b=n+\alpha$, and from the bound for $\psi(R)$. Let $\xi_\varrho\in V$ be the vector for which the minimum $\psi(\varrho)$ is attained. For $\frac r2\le\varrho\le r\le R$ we have
$$
|\xi_\varrho-\xi_r|^2\,|D_\varrho|\le2\psi(\varrho)+2\psi(r)\le C\,P^2\,r^{n+\alpha},\qquad\text{so}\qquad|\xi_\varrho-\xi_r|\le C\,P\,r^{\alpha/2}.
$$
We add these inequalities for the radii $R,\frac R2,\frac R4,\dots$ and use $|\xi_R|^2|D|\le\varphi(R)\le P^2R^n$. This gives $|\xi_\varrho|\le CP$ for all $\varrho\le R$, and $\varphi(\varrho)\le2\psi(\varrho)+2|\xi_\varrho|^2|D_\varrho|\le CP^2\varrho^n$.

*Step 3.* By Step 2 the inequality of Step 2 for $\psi$ holds with $r^{n+2\alpha}$ in place of $r^{n+\alpha}$. As $n+2\alpha<n+2$, {prf:ref}`lem-decay-iteration` with $b=n+2\alpha$ gives the claim for $\psi$.
:::

:::{prf:theorem} Hölder continuity of the gradient in the interior
:label: thm-interior-gradient-holder

Let the coefficients of $L$ on the ball $B_R(z)$ satisfy $[A]_{\alpha;B_R(z)}\le K$, $\beta\le K$, and $\gamma\le K$. Let $f\in L^q(B_R(z))$, let $F$ be an $\alpha$-Hölder vector field on $B_R(z)$, and let $u\in H^1(B_R(z))$ be a weak solution of $Lu=f+\operatorname{div}F$ in $B_R(z)$. Then $u$ is equal almost everywhere to a continuously differentiable function, which we denote by $u$ too, and for $0<r<R$
$$
\sup_{B_r(z)}\bigl(|u|+|\nabla u|\bigr)+[\nabla u]_{\alpha;B_r(z)}\le C\,\bigl(\|u\|_{L^2(B_R(z))}+\|f\|_{L^q(B_R(z))}+[F]_{\alpha;B_R(z)}\bigr)
$$
with a constant $C$ that depends only on $n$, $\alpha$, $q$, $\lambda$, $\Lambda$, $K$, $r$, and $R$.
:::

:::{prf:proof}
Let $z=0$. We may replace $F$ by $F-F(0)$, since $\operatorname{div}F$ does not change. Then $|F|\le R^\alpha[F]_{\alpha;B_R}$. Let $M$ be the sum in brackets on the right-hand side, let $s=\frac12(r+R)$, and let $S=\frac12(s+R)$.

*Bounds for $u$ and the integral of $|\nabla u|^2$.* We cover $B_S$ by finitely many balls $B_{t/2}(x)$ with $x\in B_S$, $t\le R-S$, $Kt\le\lambda$, and $Kt^2\le\lambda$. {prf:ref}`thm-weak-subsolution-local-bound`(2) for the balls $B_t(x)$, with $p=2$ and with $2q>\max(n,2)$ in place of $q$, gives $|u|\le CM$ almost everywhere on $B_S$. Let $\zeta\in C_c^\infty(B_S)$ with $0\le\zeta\le1$ and $\zeta=1$ on $B_s$. Then $\zeta^2u\in H^1_0(B_S)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)), and the equation for $u$ with this function reads
$$
\int A\nabla u\cdot\bigl(\zeta^2\nabla u+2\zeta u\nabla\zeta\bigr)dx=\int\Bigl((f-b\cdot\nabla u-cu)\,\zeta^2u-F\cdot\bigl(\zeta^2\nabla u+2\zeta u\nabla\zeta\bigr)\Bigr)dx.
$$
The left-hand side is at least $\lambda\int\zeta^2|\nabla u|^2\,dx-2\Lambda\int\zeta|\nabla u|\,|u|\,|\nabla\zeta|\,dx$. With $2\sigma\tau\le\varepsilon\sigma^2+\frac1\varepsilon\tau^2$ for suitable $\varepsilon$ we absorb the terms with $\zeta|\nabla u|$ into the left-hand side and get

$$
\int_{B_s}|\nabla u|^2\,dx\le C\int_{B_S}\bigl(u^2+f^2+|F|^2\bigr)dx\le C\,M^2.
$$ (eq-gradient-energy-bound)

*Decay.* Let $R_1=\min(1,s-r)$ and $x\in B_r$. On the ball $D=B_{R_1}(x)\subseteq B_s$ the hypotheses of {prf:ref}`prop-gradient-decay` hold for a number $P=CM$, because $\psi(R_1)\le\varphi(R_1)\le CM^2$, and $C$ may depend on $R_1$. So
$$
\min_{\xi\in\mathbb{R}^n}\int_{B_\varrho(x)}|\nabla u-\xi|^2\,dy\le C\,M^2\,\varrho^{n+2\alpha}\qquad\text{for }0<\varrho\le R_1.
$$
By the Cauchy–Schwarz inequality the integral of $|\nabla u-(\nabla u)_{x,\varrho}|$ over $B_\varrho(x)$ is at most $CM\varrho^{n+\alpha}$.

*Conclusion.* We apply {prf:ref}`lem-campanato-means` to the components of $\nabla u$ on $E=B_s$ and to the points of $B_r$, with $\kappa=\omega_n$. By {prf:ref}`thm-bochner-lebesgue-points` the limits of the means are equal to $\nabla u$ almost everywhere. So $\nabla u$ is equal almost everywhere on $B_r$ to a function $U$ with $|U(x)-U(y)|\le CM|x-y|^\alpha$ if $2|x-y|\le R_1$. By part (1) of the lemma for the radius $R_1$ and by {eq}`eq-gradient-energy-bound` we have $|U|\le CM$, and this gives the Hölder estimate also for $2|x-y|>R_1$. In
particular $\nabla u$ has a continuous representative $U$ on $B_R$. The function $u$ is equal almost everywhere to a continuous function too, by {prf:ref}`thm-holder-right-hand-side`. So $u$ is equal almost everywhere to a continuously differentiable function with the gradient $U$ ({prf:ref}`prop-higher-weak-derivative-properties`(7)).
:::

:::{prf:theorem} Hölder continuity of the gradient at a flat boundary
:label: thm-flat-boundary-gradient-holder

Let the coefficients of $L$ on $B_R^+$ satisfy $[A]_{\alpha;B_R^+}\le K$, $\beta\le K$, and $\gamma\le K$. Let $f\in L^q(B_R^+)$, let $F$ be an $\alpha$-Hölder vector field on $B_R^+$, and let $u\in H^1(B_R^+)$ be a bounded weak solution of $Lu=f+\operatorname{div}F$ in $B_R^+$ that vanishes on the flat boundary. Then $u$ is continuously differentiable on $B_R^+$, and for $0<r<R$
$$
\sup_{B_r^+}|\nabla u|+[\nabla u]_{\alpha;B_r^+}\le C\,\bigl(\sup_{B_R^+}|u|+\|f\|_{L^q(B_R^+)}+[F]_{\alpha;B_R^+}\bigr)
$$
with a constant $C$ that depends only on $n$, $\alpha$, $q$, $\lambda$, $\Lambda$, $K$, $r$, and $R$. So $u$ and $\nabla u$ have continuous extensions to the points of $B_R$ with $x_n=0$, and $u=0$ there.
:::

:::{prf:proof}
By {prf:ref}`thm-interior-gradient-holder` $u$ is continuously differentiable on $B_R^+$. We may assume that $F(0)=0$ for the continuous extension of $F$. Let $M$ be the sum in brackets on the right-hand side, and let $s=\frac12(r+R)$. With a function $\zeta\in C_c^\infty(B_R)$ that is equal to $1$ on $B_s$ we have $\zeta^2u\in H^1_0(B_R^+)$, and as in the proof of {eq}`eq-gradient-energy-bound` we get
$$
\int_{B_s^+}|\nabla u|^2\,dx\le C\,M^2.
$$
Let $R_1=\min\bigl(\frac12,\frac12(s-r)\bigr)$. For $x\in B_r^+$ let $d=x_n$, let $z=(x',0)\in B_r$, and let $E_\varrho=B_\varrho(x)\cap B_s^+$. We claim that

$$
\min_{\xi\in\mathbb{R}^n}\int_{E_\varrho}|\nabla u-\xi|^2\,dy\le C\,M^2\,\varrho^{n+2\alpha}\qquad\text{for }0<\varrho\le R_1.
$$ (eq-gradient-decay-half-ball)

The set $D=B_{2R_1}^+(z)$ is contained in $B_s^+$, and $u$ vanishes on the flat boundary of $D$ by the argument for {prf:ref}`lem-tangential-difference-quotients`(1), which does not use that the half-balls have the same centre. So {prf:ref}`prop-gradient-decay` in the boundary case holds for $D$ with a number $P=CM$. Let $d\le\varrho\le R_1$. Then $E_\varrho\subseteq B_{2\varrho}^+(z)$, so the proposition gives {eq}`eq-gradient-decay-half-ball` and moreover $\int_{E_\varrho}|\nabla u|^2\,dy\le CM^2\varrho^n$. If $d\le R_1$, we have these inequalities for $\varrho=d$, where $E_d=B_d(x)$. So the proposition in the interior case applies to the ball $B_d(x)$ with a number $P=CM$, and since its constant does not depend on
the radius of the ball, {eq}`eq-gradient-decay-half-ball` holds for $\varrho<d$ too. If $d>R_1$, we apply the proposition to the ball $B_{R_1}(x)$, as in the proof of {prf:ref}`thm-interior-gradient-holder`.

For $x\in B_r^+$ and $\varrho\le R_1$ the set $E_\varrho$ contains the points $y\in B_\varrho(x)$ with $y_n>x_n$, so $|E_\varrho|\ge\frac12\omega_n\varrho^n$. By {eq}`eq-gradient-decay-half-ball` and the Cauchy–Schwarz inequality we can apply {prf:ref}`lem-campanato-means` to the components of $\nabla u$ on the set $B_s^+$ and to the points of $B_r^+$. As in the proof of {prf:ref}`thm-interior-gradient-holder` this gives the estimate. In particular $u$ and $\nabla u$ are uniformly continuous on $B_r^+$ for every $r<R$, and the last claim follows from
{prf:ref}`lem-flat-boundary-zero`(2).
:::

## The Dirichlet problem

:::{prf:definition} Boundary of class $C^{k,\alpha}$
:label: def-boundary-class-ck-alpha

Let $k\ge1$ and $0<\alpha\le1$. An open set $U\subseteq\mathbb{R}^n$ has a *boundary of class* $C^{k,\alpha}$ if for every $a\in\partial U$ there are $T$, $r$, $h$, and $\gamma$ as in {prf:ref}`def-boundary-class-ck` such that $\gamma$ belongs to $C^{k,\alpha}(\overline{\{|x'|<r\}})$.
:::

An open set with a boundary of class $C^{k+1}$ has a boundary of class $C^{k,\alpha}$ for every $\alpha\le1$, because we can make $r$ smaller. A set with a boundary of class $C^{k,\alpha}$ has a boundary of class $C^k$, and it is a Lipschitz domain.

:::{prf:lemma} Flattening a boundary of class $C^{k,\alpha}$
:label: lem-holder-boundary-flattening

Let $U\subseteq\mathbb{R}^n$ have a boundary of class $C^{k,\alpha}$, and let $a\in\partial U$. There are $R$, $N$, and $\Phi\colon B_R\to N$ as in {prf:ref}`lem-smooth-boundary-flattening` such that moreover the partial derivatives of orders $1,\dots,k$ of $\Phi$ on $B_R$ and of $\Phi^{-1}$ on $N$ are bounded and $\alpha$-Hölder, $\Phi$ and $\Phi^{-1}$ are Lipschitz, and $|\det D\Phi|=1$. In particular the components of $\Phi$ belong to $C^{k,\alpha}(\overline{B_R})$, and those of $\Phi^{-1}$ belong to $C^{k,\alpha}(\overline N)$.
:::

:::{prf:proof}
In the proof of {prf:ref}`lem-smooth-boundary-flattening` we have $\Phi(x)=T(x',x_n+\gamma(x'))$ with a rigid motion $T$, and the inverse is given by $T^{-1}$ and the function $(x',x_n-\gamma(x'))$. The derivative of the map $(x',x_n+\gamma(x'))$ is a triangular matrix with the diagonal entries $1$. The function $\gamma$ is defined on a ball. Its derivatives of orders at most $k$ are bounded, and those of order $k$ are $\alpha$-Hölder. So $\gamma$ and its derivatives of orders less than $k$ are Lipschitz, and all these derivatives are $\alpha$-Hölder.
:::

:::{prf:theorem} The Dirichlet problem in $C^{1,\alpha}(\overline\Omega)$
:label: thm-global-gradient-holder

Let $\Omega$ be bounded with a boundary of class $C^{1,\alpha}$. Let $[A]_{\alpha;\Omega}\le K$, $\beta\le K$, and $\gamma\le K$. Let $f\in L^q(\Omega)$, $F\in C^{0,\alpha}(\overline\Omega;\mathbb{R}^n)$, and $g\in C^{1,\alpha}(\overline\Omega)$.

1. Let $u$ be a bounded weak solution of $Lu=f+\operatorname{div}F$ in $\Omega$, $u=g$ on $\partial\Omega$. Then $u\in C^{1,\alpha}(\overline\Omega)$, the continuous extensions of $u$ and $g$ to $\overline\Omega$ are equal on $\partial\Omega$, and
   $$
   \|u\|_{C^{1,\alpha}(\overline\Omega)}\le C\,\bigl(\sup_\Omega|u|+\|f\|_{L^q(\Omega)}+\|F\|_{C^{0,\alpha}(\overline\Omega)}+\|g\|_{C^{1,\alpha}(\overline\Omega)}\bigr)
   $$
   with a constant $C$ that depends only on $\Omega$, $\alpha$, $q$, $\lambda$, $\Lambda$, and $K$.
1. If $c\ge0$, then the Dirichlet problem $Lu=f+\operatorname{div}F$ in $\Omega$, $u=g$ on $\partial\Omega$ has exactly one weak solution. It is bounded, so it belongs to $C^{1,\alpha}(\overline\Omega)$, and the inequality in (1) holds without the term $\sup_\Omega|u|$.

:::

:::{prf:proof}
(1) Let $M$ be the sum in brackets on the right-hand side. The function $u-g\in H^1_0(\Omega)$ is a bounded weak solution of
$$
L(u-g)=\bigl(f-b\cdot\nabla g-cg\bigr)+\operatorname{div}\bigl(F+A\nabla g\bigr)
$$
with the boundary values $0$. By {prf:ref}`prop-holder-space-basic`(3) the norm of $F+A\nabla g$ in $C^{0,\alpha}(\overline\Omega)$ is at most $CM$. So we may assume that $g=0$ and $u\in H^1_0(\Omega)$.

*Near the boundary.* Let $a\in\partial\Omega$, and let $\Phi\colon B_R\to N$ be the map of {prf:ref}`lem-holder-boundary-flattening`. The function $\tilde u=u\circ\Phi$ on $B_R^+$ vanishes on the flat boundary. For let $\eta\in C_c^\infty(B_R)$, and let $(\varphi_i)$ be a sequence of test functions on $\Omega$ that converges to $u$ in $H^1(\Omega)$. The functions $\eta\,(\varphi_i\circ\Phi)$ are continuously differentiable with compact support in $B_R^+$, and they converge to $\eta\tilde u$ in $H^1(B_R^+)$. By
{prf:ref}`lem-elliptic-change-of-variables` and the same calculation for the term with $F$ the function $\tilde u$ is a weak solution of
$$
-\operatorname{div}(\tilde A\nabla\tilde u)+\tilde b\cdot\nabla\tilde u+\tilde c\,\tilde u=f\circ\Phi+\operatorname{div}\tilde F,\qquad\tilde A=B\,(A\circ\Phi)\,B^{\mathsf T},\quad\tilde F=B\,(F\circ\Phi),
$$
in $B_R^+$, where $B=(D\Phi)^{-1}$. The entries of $B$ belong to $C^{0,\alpha}$, and $A\circ\Phi$ and $F\circ\Phi$ are $\alpha$-Hölder, because $\Phi$ is Lipschitz. So $\tilde A$ and $\tilde F$ are $\alpha$-Hölder, and $\tilde A$ is uniformly elliptic. By {prf:ref}`thm-flat-boundary-gradient-holder` the supremum and the seminorm $[\,\cdot\,]_\alpha$ of $\nabla\tilde u$ on $B_{R/2}^+$ are at most $CM$. The same holds for $\nabla u=(B^{\mathsf T}\nabla\tilde u)\circ\Phi^{-1}$ on $\Omega\cap N_a$, where $N_a=\Phi(B_{R/2})$. By
{prf:ref}`lem-flat-boundary-zero`(2) the function $u$ has the limit $0$ at the points of $\partial\Omega\cap N_a$.

*Conclusion.* The compact set $\overline\Omega$ is covered by $\Omega$ and finitely many of the sets $N_a$. So there is $\delta>0$ such that for every $x\in\Omega$ the ball $B_{2\delta}(x)$ is contained in $\Omega$ or in one of these sets $N_a$. In the first case we use {prf:ref}`thm-interior-gradient-holder` for this ball and the radius $\delta$. So for all $x,y\in\Omega$ with $|x-y|<\delta$ we have $|\nabla u(x)|\le CM$ and $|\nabla u(x)-\nabla u(y)|\le CM|x-y|^\alpha$. For $|x-y|\ge\delta$ the second inequality follows from the first one.

(2) Existence and uniqueness are {prf:ref}`thm-dirichlet-problem-nonnegative`. By {prf:ref}`thm-weak-supremum-bound`(2), with $2q$ in place of $q$, we have
$$
|u|\le\sup_\Omega|g|+C\bigl(\|f\|_{L^q(\Omega)}+\sup_\Omega|F|\bigr).
$$
So (1) applies.
:::

The next examples show that the exponent in the theorems is the best possible one, and that the Hölder condition on $F$ cannot be replaced by continuity.

## Examples

:::{prf:example} The exponent
:label: ex-gradient-exponent

Let $A(x)=(1+|x_1|^\alpha)I$ on $B_1$, where $I$ is the unit matrix. This matrix is uniformly elliptic with $\lambda=1$ and $\Lambda=2$, and $[A]_{\alpha;B_1}\le1$. The function
$$
u(x)=\int_0^{x_1}\frac{dt}{1+|t|^\alpha}
$$
is a weak solution of $-\operatorname{div}(A\nabla u)=0$ in $B_1$, because $A\nabla u=e_1$ is constant. We have $\partial_1u(x)=\frac1{1+|x_1|^\alpha}$, so $|\partial_1u(te_1)-\partial_1u(0)|\ge\frac12|t|^\alpha$ for $|t|<1$. Hence $\nabla u$ is $\alpha$-Hölder, but it is not Hölder with a larger exponent on any neighbourhood of $0$.
:::

:::{prf:example} Continuous data
:label: ex-gradient-continuous-data

Let $n\ge2$. For $x\in B_{1/2}$ with $x\ne0$ let $\ell(x)=\sqrt{-\log|x|}$ and
$$
u(x)=x_1\,\ell(x),\qquad F(x)=\frac1{2(n-1)\,\ell(x)}\Bigl(\frac{n\,x_1\,x}{|x|^2}-e_1\Bigr),\qquad u(0)=0,\quad F(0)=0.
$$
The vector field $F$ is continuous on $B_{1/2}$, because $\ell(x)\to\infty$ for $x\to0$. We claim that $u$ is a weak solution of $-\Delta u=\operatorname{div}F$ in $B_{1/2}$. For a function $h$ of $|x|$ let $\dot h=|x|\,h'(|x|)$. For $x\ne0$ one finds
$$
\Delta(x_1h)=\frac{x_1}{|x|^2}\bigl(\ddot h+n\,\dot h\bigr),\qquad\operatorname{div}(h\,e_1)=\frac{x_1}{|x|^2}\,\dot h,\qquad\operatorname{div}\Bigl(h\,\frac{x_1x}{|x|^2}\Bigr)=\frac{x_1}{|x|^2}\bigl(\dot h+(n-1)h\bigr).
$$
As $\dot\ell=-\frac1{2\ell}$, we have $F=-\frac{\dot\ell}{n-1}\bigl(\frac{n\,x_1x}{|x|^2}-e_1\bigr)$, and
$$
\operatorname{div}F=-\frac{x_1}{(n-1)\,|x|^2}\bigl(n\,\ddot\ell+n(n-1)\,\dot\ell-\ddot\ell\bigr)=-\frac{x_1}{|x|^2}\bigl(\ddot\ell+n\,\dot\ell\bigr)=-\Delta u\qquad\text{for }x\ne0.
$$
Let $\varphi$ be a test function on $B_{1/2}$. We integrate $(\nabla u+F)\cdot\nabla\varphi$ by parts over the set $|x|>\varepsilon$. The integral over the sphere $|x|=\varepsilon$ is at most a constant multiple of $\ell(\varepsilon e_1)\,\varepsilon^{n-1}$, which tends to $0$. So $\int(\nabla u+F)\cdot\nabla\varphi\,dx=0$. In the same way one sees that the gradient of $u$ for $x\ne0$ is the weak gradient. Its norm is at most $\ell+\frac1{2\ell}$, so $u\in H^1(B_{1/2})$, and this is the claim. But $\partial_1u(te_2)=\sqrt{-\log t}$ is not bounded for $t\downarrow0$. So the gradient of a weak solution need not be bounded if $F$ is only continuous.
:::

% history

The estimates of this page belong to a theory that began with the study of the potential of a
volume. In 1932 Hopf proved that the second derivatives of the solutions of an equation in
non-divergence form are Hölder continuous if the coefficients are {cite:p}`Hopf1932Character`. He
passes from constant to variable coefficients by a decomposition that he ascribes to Korn. In 1934
Schauder proved estimates for the second derivatives in Hölder spaces {cite:p}`Schauder1934`, and
he too compares the equation with equations that have constant coefficients.

For equations in divergence form the corresponding estimates concern the first derivatives. They
are given in the book of Gilbarg and Trudinger, who derive them from potential theory
{cite:p}`GilbargTrudinger2001`. In the notes of the same book it is remarked that an approach of
Campanato, which characterises Hölder spaces by integrals, leads to the estimates from the theory
of Hilbert spaces alone. This page follows that approach. The characterisation is a theorem of
Campanato of 1963 {cite:p}`Campanato1963`.

% formalisation-note

The results are formalised in Tau Ceti (by the Tau Ceti contributors), for operators without terms of lower order, in the folder `TauCeti/Analysis/PDE/Regularity`. The decay for constant coefficients is in `ConstantCoefficientDecay.lean` and in the file of the same name in `Boundary`. The estimates for Hölder coefficients are in the folder `DivergenceFormSchauder`, in `Basic.lean` for the interior, in `FlatBoundary.lean` for a flat boundary, and in `Global.lean` and `BoundaryData.lean` for bounded sets. The example on the exponent is in `CuspCoefficient.lean`.
